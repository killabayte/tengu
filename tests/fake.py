#!/usr/bin/env python3
import os,sys,json
from pathlib import Path
args=sys.argv[1:]
if args==["debug","models"]:
    print(json.dumps({"models":[{"slug":"future","supported_reasoning_levels":[{"effort":os.getenv("LEVEL","max")}]}]}))
elif Path(sys.argv[0]).name=="claude":
    print(os.environ["TENGU_PAIR"])
    assert args[:4]==["--model","future2","--effort","max"]
else:
    assert 'model_reasoning_effort="max"' in args and "future" in args
    data=json.loads(sys.stdin.read().splitlines()[-1])
    choice=os.getenv("DECISION","keep")
    out={"coverage":"Fixture", "decisions":[dict(key=k,decision=choice,reason="fixture") for k in data["excerpts"]]}
    Path(args[args.index("-o")+1]).write_text(json.dumps(out))
