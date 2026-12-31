#!/usr/bin/env python3
"""Every beat emotion must resolve to a registered expression.
Usage: check_expressions.py beat-table.json registry.json"""
import json,sys
def main(beats_path,reg_path):
    beats=json.load(open(beats_path))["beats"]
    reg=json.load(open(reg_path))
    have={e["emotion"] for e in reg["expressions"]} | {e["name"] for e in reg["expressions"]}
    missing=sorted({b["emotion"] for b in beats if b["emotion"] not in have})
    if missing:
        print("MISSING expressions to generate+register:",", ".join(missing)); return 1
    print(f"PASS all {len(beats)} beat emotions registered"); return 0
if __name__=="__main__": sys.exit(main(sys.argv[1],sys.argv[2]))
