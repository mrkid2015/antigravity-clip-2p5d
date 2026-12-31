#!/usr/bin/env python3
"""Check character asset completeness against character.schema.json expectations."""
import json,sys,os
REQ_PARTS=["head","torso","upper_arm_l","forearm_l","upper_arm_r","forearm_r","thigh_l","shin_l","thigh_r","shin_r"]
REQ_POSES=["fist","open","point","hold"]
def main(path):
    d=json.load(open(path)); err=[]
    for p in REQ_PARTS:
        if p not in d.get("parts",{}): err.append(f"missing part {p}")
    for p in REQ_POSES:
        if p not in d.get("hand_poses",[]): err.append(f"missing hand pose {p}")
    if not d.get("anchor_color"): err.append("missing anchor_color")
    print("\n".join(err) if err else "PASS character assets complete")
    return 1 if err else 0
if __name__=="__main__": sys.exit(main(sys.argv[1]))
