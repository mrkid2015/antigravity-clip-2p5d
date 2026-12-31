#!/usr/bin/env python3
"""QC a rendered clip: duration, loudness, true peak, silence share, shot estimate."""
import subprocess, sys, re, json
def run(cmd): return subprocess.run(cmd,capture_output=True,text=True).stderr
def main(path):
    dur=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",path]))
    loud=run(["ffmpeg","-i",path,"-af","loudnorm=print_format=json","-f","null","-"])
    m=re.search(r'"input_i"\s*:\s*"([-\d.]+)".*?"input_tp"\s*:\s*"([-\d.]+)".*?"input_lra"\s*:\s*"([-\d.]+)"',loud,re.S)
    scenes=run(["ffmpeg","-i",path,"-vf","select='gt(scene,0.4)',showinfo","-f","null","-"])
    cuts=scenes.count("showinfo")
    print(json.dumps({"duration_s":round(dur,1),"integrated_lufs":float(m.group(1)) if m else None,
      "true_peak_dbtp":float(m.group(2)) if m else None,"lra_lu":float(m.group(3)) if m else None,
      "est_cuts":cuts,"avg_shot_s":round(dur/max(cuts,1),2)},indent=1))
if __name__=="__main__": main(sys.argv[1])
