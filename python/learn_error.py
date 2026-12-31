#!/usr/bin/env python3
"""Learn a user-reported fixed error as a permanent rule.
Usage: learn_error.py "error" "prevention rule" "how to check" [clip]"""
import json,sys,os,datetime
REG=os.path.join(os.path.dirname(__file__),"..","assets","error-registry.json")
def main():
    d=json.load(open(REG))
    n=len(d["rules"])+1
    rule={"id":f"E{n:03d}","error":sys.argv[1],"prevention":sys.argv[2],
          "check":sys.argv[3],"first_seen":sys.argv[4] if len(sys.argv)>4 else "user report",
          "date":datetime.date.today().isoformat()}
    d["rules"].append(rule)
    json.dump(d,open(REG,"w"),ensure_ascii=False,indent=1)
    print(f"Learned {rule['id']}: {rule['error']}")
    print("From now on every similar clip is checked against this rule.")
if __name__=="__main__": main()
