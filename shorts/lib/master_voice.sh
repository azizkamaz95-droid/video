#!/bin/bash
# Master « voix seule » (format encre, sans musique) : voix + bruitages discrets, -12 LUFS.
# usage: master_voice.sh <episode_dir> <video_in> <video_out> [video_kbps]
set -e
EP=$1; IN=$2; OUT=$3; KB=${4:-1300}; T=$(mktemp -d)
ffmpeg -v error -y -i $EP/assets/voice/voice.wav -i $EP/assets/audio/sfx.wav -filter_complex "
[0:a]aformat=channel_layouts=stereo,highpass=f=80,equalizer=f=3200:t=q:w=1.2:g=3,equalizer=f=200:t=q:w=1:g=-2,acompressor=threshold=-22dB:ratio=3:attack=5:release=90:makeup=2[v];
[v][1:a]amix=inputs=2:normalize=0[mix]" -map "[mix]" -ar 48000 $T/raw.wav
I=$(ffmpeg -i $T/raw.wav -af ebur128 -f null - 2>&1 | grep -E '^\s+I:' | tail -1 | awk '{print $2}')
G=$(python3 -c "print(round(-12-($I),2))")
ffmpeg -v error -y -i $T/raw.wav -af "volume=${G}dB,alimiter=limit=0.8:attack=2:release=60:level=false" $T/mix.wav
ffmpeg -v error -y -i $IN -i $T/mix.wav -map 0:v -map 1:a -c:v libx264 -b:v ${KB}k -preset slow -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart $OUT
rm -rf $T
ffmpeg -i $OUT -vn -af ebur128=peak=true -f null - 2>&1 | grep -E '^\s+(I|Peak):' | tail -2
