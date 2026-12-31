#!/usr/bin/env python3
"""Spatial QC per beat from scene-state JSON list: floating, sinking,
missing contact shadow, effect without source, effect covering face,
scale claim unreadable. Input: file with {"scenes":[...]}."""
import json,sys
def main(path):
    d=json.load(open(path)); err=[]; warn=[]
    for s in d["scenes"]:
        bid=s["beat_id"]; gy=s["ground_y"]
        for c in s["characters"]:
            gap=c["feet_y"]-gy  # y-up: positive = above ground
            if gap>0.02 and not c.get("airborne"):
                err.append(f"{bid} {c['name']}: FLOATING feet {gap:.2f} above ground")
            if gap<-0.02:
                err.append(f"{bid} {c['name']}: SINKING feet {-gap:.2f} below ground")
            if abs(gap)<=0.02 and not c.get("contact_shadow",True):
                warn.append(f"{bid} {c['name']}: no contact shadow, will look floating")
        for e in s.get("effects",[]):
            if not e.get("source"):
                err.append(f"{bid} effect {e['name']}: no source (into empty air)")
            if e.get("covers_face"):
                err.append(f"{bid} effect {e['name']}: covers face")
        claim=s.get("scale_claim")
        if claim:
            ch={c["name"]:c for c in s["characters"]}
            ref={p["name"]:p for p in s.get("props",[])}
            if claim["subject"] in ch and claim["reference"] in ref:
                if ch[claim["subject"]]["height"]<=ref[claim["reference"]]["height"]:
                    err.append(f"{bid}: scale claim '{claim['subject']} taller than {claim['reference']}' not readable")
    for w in warn: print("WARN",w)
    for e in err: print("ERROR",e)
    print("FAIL" if err else "PASS spatial QC")
    return 1 if err else 0
if __name__=="__main__": sys.exit(main(sys.argv[1]))
