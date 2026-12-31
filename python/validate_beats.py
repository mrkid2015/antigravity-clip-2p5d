#!/usr/bin/env python3
"""Validate beat-table.json structure and directing rules (stdlib only)."""
import json, sys, re
SHOTS={"aerial","extreme_wide","wide","medium","medium_close_up","close_up","extreme_close_up_insert","two_shot","over_the_shoulder","top_down","phone_pov","reaction","cutaway"}
MOVES={"static","push_in","pull_back","punch_in","pan","tilt","tracking","arc","crane","rack_focus","handheld"}
def main(path):
    d=json.load(open(path)); errors=[]; warnings=[]
    if not d.get("premise"): errors.append("missing premise")
    beats=d.get("beats",[])
    if not beats: errors.append("no beats")
    setups=set(); open_loops=0; prev_shot=None; repeat=0
    for b in beats:
        bid=b.get("id","?")
        if not re.match(r"^B[0-9]{3}$",bid): errors.append(f"{bid}: id must be B001 format")
        for k in ["line","keyword","subject","visual_verb","shot_size","camera_movement","emotion"]:
            if not b.get(k): errors.append(f"{bid}: missing {k}")
        if b.get("shot_size") not in SHOTS: errors.append(f"{bid}: bad shot_size {b.get('shot_size')}")
        if b.get("camera_movement") not in MOVES: errors.append(f"{bid}: bad camera_movement {b.get('camera_movement')}")
        if b.get("keyword") and b["keyword"].lower() not in b.get("line","").lower():
            warnings.append(f"{bid}: keyword not found in line")
        if any(ch.isdigit() for ch in b.get("line","")) and not b.get("insert"):
            warnings.append(f"{bid}: line has a number but no graphic insert")
        if b.get("setup_id"): setups.add(b["setup_id"])
        if b.get("payoff_of") and b["payoff_of"] not in setups:
            errors.append(f"{bid}: payoff_of {b['payoff_of']} has no earlier setup")
        if b.get("open_loop"): open_loops+=1
        if b.get("shot_size")==prev_shot: repeat+=1
        else: repeat=0
        if repeat>=3: warnings.append(f"{bid}: same shot size 3+ beats in a row")
        prev_shot=b.get("shot_size")
    print(f"beats={len(beats)} setups={len(setups)} open_loops={open_loops}")
    for w in warnings: print("WARN",w)
    for e in errors: print("ERROR",e)
    print("FAIL" if errors else "PASS")
    return 1 if errors else 0
if __name__=="__main__": sys.exit(main(sys.argv[1]))
