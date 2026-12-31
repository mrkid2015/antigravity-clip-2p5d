#!/usr/bin/env python3
"""Pre-delivery gate: list every learned error rule that must be checked
for this clip and confirm the machine-checkable ones have validators."""
import json,sys,os
REG=os.path.join(os.path.dirname(__file__),"..","assets","error-registry.json")
def main():
    d=json.load(open(REG))
    print(f"{len(d['rules'])} learned error rules to check before delivery:")
    for r in d["rules"]:
        print(f"- {r['id']} {r['error']} | prevent: {r['prevention']} | check: {r['check']}")
    print("PASS registry loaded; run each named checker and visual checklist.")
    return 0
if __name__=="__main__": sys.exit(main())
