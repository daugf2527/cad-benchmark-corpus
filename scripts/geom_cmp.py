import csv,json,subprocess,sys,os
BIN='/home/ubuntu/repos/maiyulao-cad/rust/cadpeek_rs/target/debug/maiyulao-cad'
def qcad_geom(csvpath):
    rows=list(csv.reader(open(csvpath,errors='replace')))
    hdr=None
    for i,r in enumerate(rows):
        if r and r[0]=='Type': hdr=r;start=i+1;break
    if not hdr: return None
    ix={n:hdr.index(n) for n in hdr}
    def col(r,n):
        try: return r[ix[n]]
        except Exception: return ''
    circ=[];lines=[]
    for r in rows[start:]:
        if not r: continue
        t=r[0]
        try:
            if t=='Circle':
                circ.append((float(col(r,'Center:X')),float(col(r,'Center:Y')),float(col(r,'Radius'))))
            elif t=='Line':
                lines.append((float(col(r,'Start Point:X')),float(col(r,'Start Point:Y')),float(col(r,'End Point:X')),float(col(r,'End Point:Y'))))
        except Exception: pass
    return circ,lines
def ours_geom(f):
    out={}
    for t in ('CIRCLE','LINE'):
        p=subprocess.run([BIN,'query',f,'--type',t,'--limit','100000','--json'],capture_output=True,timeout=180)
        d=json.loads(p.stdout)
        out[t]=d.get('entities',[])
    return out
f=sys.argv[1];csvpath=sys.argv[2]
g=qcad_geom(csvpath)
if not g: print(json.dumps({'err':'csv parse'}));sys.exit()
qcirc,qlines=g
og=ours_geom(f)
ocirc=[]
for e in og['CIRCLE']:
    bb=e['bbox']
    cx=(bb[0]+bb[2])/2;cy=(bb[1]+bb[3])/2;r=(bb[2]-bb[0])/2
    ocirc.append((cx,cy,r))
# 圆心匹配精度: 对每个qcad圆找最近ours圆
import math
def match(qset,oset,tol=0.01):
    if not qset or not oset: return None
    used=set();devs=[];unmatched=0
    osorted=sorted(oset)
    for q in qset:
        best=None;bd=1e18;bi=-1
        for i,o in enumerate(osorted):
            if i in used: continue
            d=math.hypot(q[0]-o[0],q[1]-o[1])
            if d<bd: bd=d;best=o;bi=i
        if bd<1.0:
            used.add(bi)
            devs.append((bd,abs(q[2]-best[2]) if len(q)>2 else 0))
        else: unmatched+=1
    if not devs: return {'unmatched_all':True}
    return {
        'matched':len(devs),'unmatched':unmatched,
        'max_center_dev':round(max(d[0] for d in devs),6),
        'max_radius_dev':round(max(d[1] for d in devs),6),
        'mean_center_dev':round(sum(d[0] for d in devs)/len(devs),6),
    }
res={
 'file':os.path.basename(f),
 'qcad_circles':len(qcirc),'ours_circles':len(ocirc),
 'qcad_lines':len(qlines),'ours_lines':len(og['LINE']),
 'circle_match':match(qcirc,ocirc),
}
print(json.dumps(res))
