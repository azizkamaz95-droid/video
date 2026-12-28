#!/bin/bash
# conversion des clips Flow (640x360) en 1080x608, 30 fps
set -e
cd "$(dirname "$0")"
S="scale=1080:608:flags=lanczos,unsharp=5:5:0.6,fps=30,format=yuv420p"
enc="-an -c:v libx264 -crf 15 -g 3"
# ex1 : gel de 1.5 s au début
ffmpeg -v error -y -i assets/clips-src/ex1.mp4 -vf "$S,tpad=start_duration=1.5:start_mode=clone" $enc assets/clips/ex1.mp4
ffmpeg -v error -y -i assets/clips-src/ex2.mp4 -vf "$S,tpad=start_duration=1.15:start_mode=clone" $enc assets/clips/ex2.mp4
ffmpeg -v error -y -i assets/clips-src/ex4.mp4 -vf "$S" $enc assets/clips/ex4.mp4
ffmpeg -v error -y -i assets/clips-src/ex5.mp4 -vf "$S" $enc assets/clips/ex5.mp4
# ex3 : composite gauche, gauche, droite (miroir)
ffmpeg -v error -y -i assets/clips-src/ex3.mp4 -filter_complex "
[0:v]split=4[a][b][c][d];
[a]trim=0.1:0.7,setpts=PTS-STARTPTS,loop=loop=-1:size=1:start=0,trim=duration=0.6,setpts=PTS-STARTPTS[still];
[b]trim=0.2:2.0,setpts=(PTS-STARTPTS)/1.15[l1];
[c]trim=5.7:7.7,setpts=(PTS-STARTPTS)/1.43[l2];
[d]trim=0.2:2.0,setpts=(PTS-STARTPTS)/1.29,hflip[r1];
[still][l1][l2][r1]concat=n=4:v=1:a=0,$S[o]" -map "[o]" $enc assets/clips/ex3.mp4
for f in assets/clips/*.mp4; do echo $f $(ffprobe -v error -show_entries format=duration -of csv=p=0 $f); done
