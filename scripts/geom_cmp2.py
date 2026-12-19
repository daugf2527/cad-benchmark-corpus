import csv,json,subprocess,sys,os,math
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
        try:
            if r[0]=='Circle':
                circ.append((float(col(r,'Center:X')),float(col(r,'Center:Y')),float(col(r,'Radius'))))
            elif r[0]=='Line':
                lines.append((float(col(r,'Start Point:X')),float(col(r,'Start Point:Y')),float(col(r,'End Point:X')),float(col(r,'End Point:Y'))))
        except Exception: pass
    return circ,lines
def ours_geom(f):
    out={}
    for t in ('CIRCLE','LINE'):
        p=subprocess.run([BIN,'query',f,'--type',t,'--limit','200000','--json'],capture_output=True,timeout=180)
        d=json.loads(p.stdout)
        # 顶层: block_path为空
        out[t]=[e for e in d.get('entities',[]) if not e.get('block_path')]
    return out
f=sys.argv[1];csvpath=sys.argv[2]
g=qcad_geom(csvpath)
if not g: print(json.dumps({'err':'csv parse'}));sys.exit()
qcirc,qlines=g
og=ours_geom(f)
ocirc=[]
for e in og['CIRCLE']:
    bb=e['bbox']
    ocirc.append(((bb[0]+bb[2])/2,(bb[1]+bb[3])/2,(bb[2]-bb[0])/2))
def match(qset,oset):
    if not qset or not oset: return None
    used=set();devs=[];rdevs=[];unmatched=0
    for q in qset:
        best=None;bd=1e18;bi=-1
        for i,o in enumerate(oset):
            if i in used: continue
            d=math.hypot(q[0]-o[0],q[1]-o[1])
            if d<bd: bd=d;best=o;bi=i
        if bd<1.0:
            used.add(bi);devs.append(bd);rdevs.append(abs(q[2]-best[2]))
        else: unmatched+=1
    if not devs: return {'unmatched_all':True,'note':'no pairs within 1unit'}
    return {'matched':len(devs),'unmatched':unmatched,
        'max_center_dev':round(max(devs),6),'mean_center_dev':round(sum(devs)/len(devs),8),
        'max_radius_dev':round(max(rdevs),6)}
print(json.dumps({
 'file':os.path.basename(f),
 'qcad_circles':len(qcirc),'ours_circles_toplevel':len(ocirc),
 'qcad_lines':len(qlines),'ours_lines_toplevel':len(og['LINE']),
 'circle_match':match(qcirc,ocirc)},indent=1))
