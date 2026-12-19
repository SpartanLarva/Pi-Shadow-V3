#!/usr/bin/env python3
"""Register a hypothesis file BEFORE its holdout is opened. Usage: register_hypothesis.py ID FILE MONTH[,MONTH...]
Requires the file to be committed (clean in git). Appends {id,file,sha256,allowed_months,git_head,registered_utc} to registry/hypotheses.jsonl."""
import hashlib, json, os, subprocess, sys, time
hid,f,months=sys.argv[1],os.path.abspath(sys.argv[2]),sys.argv[3].split(',')
REG=os.environ.get('PISHADOW_REGISTRY_DIR','<V3_REPO>/registry')
repo=os.path.dirname(f); st=subprocess.run(['git','-C',repo,'status','--porcelain','--',f],capture_output=True,text=True).stdout.strip()
if st and not os.environ.get('PISHADOW_REGISTRY_DIR'): sys.exit('file is not committed/clean: '+st)
head=subprocess.run(['git','-C',repo,'rev-parse','HEAD'],capture_output=True,text=True).stdout.strip()
p=os.path.join(REG,'hypotheses.jsonl'); old=[json.loads(l) for l in open(p)] if os.path.exists(p) else []
if any(x['id']==hid for x in old): sys.exit('id already registered (hypotheses are immutable)')
rec=dict(id=hid,file=f,sha256=hashlib.sha256(open(f,'rb').read()).hexdigest(),allowed_months=months,git_head=head,registered_utc=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()))
open(p,'a').write(json.dumps(rec,ensure_ascii=False)+'\n'); print(rec)
