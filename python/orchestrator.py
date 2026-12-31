#!/usr/bin/env python3
"""Pipeline gate runner: checks project files gate by gate, stops at first gap."""
import os,sys,json,subprocess
GATES=[("script lock",["script.md","beat-table.json"]),
       ("voice lock",["voice","timeline.json"]),
       ("asset lock",["assets"]),
       ("animatic",["animatic.mp4"]),
       ("render",["frames"]),
       ("mix",["mix.wav"]),
       ("final",["final.mp4"])]
def main(proj):
    for name,files in GATES:
        missing=[f for f in files if not os.path.exists(os.path.join(proj,f))]
        print(("OK  " if not missing else "GAP ")+name+("" if not missing else f"  missing {missing}"))
        if missing: return 1
    print("ALL GATES PASS"); return 0
if __name__=="__main__": sys.exit(main(sys.argv[1]))
