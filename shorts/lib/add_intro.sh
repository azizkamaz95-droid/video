#!/bin/bash
# Ajoute le générique CaliBodi devant une vidéo finie.
# usage: add_intro.sh <video_master.mp4> <sortie.mp4> [--teaser SECONDES] [--continue]
set -e
V="$1"; O="$2"; shift 2
TEASER=0; CONT=0
while [ $# -gt 0 ]; do
  case "$1" in
    --teaser) TEASER="$2"; shift 2;;
    --continue) CONT=1; shift;;
    *) echo "option inconnue: $1"; exit 1;;
  esac
done
HERE="$(cd "$(dirname "$0")" && pwd)"; INTRO="$HERE/../intro/calix-intro.mp4"
N="setsar=1,fps=30,format=yuv420p"; A="aformat=sample_rates=48000:channel_layouts=stereo"
V1="scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,$N"
if [ "$TEASER" = "0" ]; then
  ffmpeg -v error -y -i "$INTRO" -i "$V" -filter_complex \
   "[0:v]$V1[i];[0:a]$A[ia];[1:v]$V1[v];[1:a]$A[va];[i][ia][v][va]concat=n=2:v=1:a=1[ov][oa]" \
   -map "[ov]" -map "[oa]" -c:v libx264 -preset medium -crf 17 -c:a aac -b:a 256k -movflags +faststart "$O"
else
  if [ "$CONT" = "1" ]; then
    FC="[1:v]trim=0:$TEASER,setpts=PTS-STARTPTS,$V1[t];[1:a]atrim=0:$TEASER,asetpts=PTS-STARTPTS,$A[ta];[0:v]$V1[i];[0:a]$A[ia];[1:v]trim=start=$TEASER,setpts=PTS-STARTPTS,$V1[v];[1:a]atrim=start=$TEASER,asetpts=PTS-STARTPTS,$A[va]"
  else
    FC="[1:v]trim=0:$TEASER,setpts=PTS-STARTPTS,$V1[t];[1:a]atrim=0:$TEASER,asetpts=PTS-STARTPTS,$A[ta];[0:v]$V1[i];[0:a]$A[ia];[1:v]$V1[v];[1:a]$A[va]"
  fi
  ffmpeg -v error -y -i "$INTRO" -i "$V" -filter_complex "$FC;[t][ta][i][ia][v][va]concat=n=3:v=1:a=1[ov][oa]" \
   -map "[ov]" -map "[oa]" -c:v libx264 -preset medium -crf 17 -c:a aac -b:a 256k -movflags +faststart "$O"
fi
echo "generique ajoute : $O ($(ffprobe -v error -show_entries format=duration -of csv=p=0 "$O") s)"
