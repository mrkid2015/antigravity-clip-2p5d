#!/usr/bin/env python3
"""Extract cue points from voice chunks: one wav/mp3 per beat named B001.wav etc.
Outputs timeline.json with cumulative hit points (chunk start + 60% into chunk
as default keyword position; refine by hand or forced alignment)."""
import subprocess, json, sys, os, glob
def dur(p):
    out=subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",p])
    return float(out)
def main(voice_dir,out="timeline.json",fps=25):
    files=sorted(glob.glob(os.path.join(voice_dir,"B*.*")))
    t=0.0; cues=[]
    for f in files:
        d=dur(f); bid=os.path.splitext(os.path.basename(f))[0]
        cues.append({"beat_id":bid,"start_s":round(t,3),"hit_point_s":round(t+d*0.6,3),"duration_s":round(d,3)})
        t+=d
    json.dump({"fps":fps,"duration_s":round(t,3),"cue_points":cues},open(out,"w"),indent=1)
    print(f"{len(cues)} beats, total {t:.1f}s -> {out}")
if __name__=="__main__": main(sys.argv[1],sys.argv[2] if len(sys.argv)>2 else "timeline.json")
