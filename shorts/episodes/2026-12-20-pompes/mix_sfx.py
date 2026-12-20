#!/usr/bin/env python3
import json, os, subprocess
EP = os.path.dirname(os.path.abspath(__file__)); SF = os.path.join(EP, "../../sfx")
plan = json.load(open(os.path.join(EP, "source/sfx-plan.json")))
D = plan["duration"]; ins, fl, labels = [], [], []
files = {f.rsplit(".", 1)[0]: f for f in os.listdir(SF) if f.endswith((".mp3", ".wav"))}
k = 0
for name, t, db in plan["sfx"]:
    if name not in files: print("absent", name); continue
    ins += ["-i", os.path.join(SF, files[name])]
    fl.append(f"[{k}:a]aformat=sample_rates=48000:channel_layouts=mono,volume={db}dB,adelay={int(max(t,0)*1000)}:all=1[a{k}]"); labels.append(f"[a{k}]"); k += 1
os.makedirs(os.path.join(EP, "assets/audio"), exist_ok=True)
fc = ";".join(fl) + ";" + "".join(labels) + f"amix=inputs={k}:normalize=0:dropout_transition=0,apad,atrim=0:{D}[o]"
subprocess.run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", fc, "-map", "[o]", "-ar", "48000", "-ac", "1", os.path.join(EP, "assets/audio/sfx.wav")], check=True)
print(k, "bruitages mixés")
