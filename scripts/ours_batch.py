import os
import subprocess,json,time,os,sys
BIN=sys.argv[1] if len(sys.argv)>1 else os.environ.get('CAD_BIN','maiyulao-cad')
out=open(os.environ.get('BENCH_ROOT','')+'/ours_results.jsonl','w')
listfile=sys.argv[2] if len(sys.argv)>2 else os.environ.get('BENCH_ROOT','.')+'/sized.txt'
lines=open(listfile).read().strip().split('\n')
for line in lines:
    sz,f=line.split('|',1)
    t0=time.time()
    try:
        p=subprocess.run([BIN,'inspect',f,'--json'],capture_output=True,timeout=120)
        d=json.loads(p.stdout)
        insp=d.get('inspect',{})
        et=insp.get('entity_types') or {}
        rec={'file':f,'size':int(sz),'tool':'ours','ok':True,'secs':round(time.time()-t0,2),
             'entities':sum(et.values()),'errors':insp.get('parse_errors') or insp.get('errors'),
             'missing_shx':len(insp.get('missing_shx_fonts') or [])}
    except Exception as e:
        rec={'file':f,'size':int(sz),'tool':'ours','ok':False,'secs':round(time.time()-t0,2),'error':str(e)[:120]}
    out.write(json.dumps(rec)+'\n'); out.flush()
print('ours-done')
