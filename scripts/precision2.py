import os
import subprocess,json,os,sys
sys.path.insert(0,'/home/ubuntu/repos/maiyulao-cad/.venv/lib/python3.12/site-packages')
import ezdxf
from ezdxf import bbox as ezbb
BIN='/home/ubuntu/repos/maiyulao-cad/rust/cadpeek_rs/target/debug/maiyulao-cad'
recs=[json.loads(l) for l in open(os.environ.get('BENCH_ROOT','')+'/precision_results.jsonl')]
out=open(os.environ.get('BENCH_ROOT','')+'/precision2_results.jsonl','w')
for r in recs:
    f=r['file']
    base=os.path.basename(f)[:-4][:25].replace(' ','_')
    dxf=fos.environ.get('BENCH_ROOT','')+'/prec/{base}.dxf'
    rec={'file':f}
    if os.path.exists(dxf):
        try:
            doc=ezdxf.readfile(dxf)
            msp=doc.modelspace()
            ext=ezbb.extents(msp)
            if ext.has_data:
                rec['ez_bbox']=[round(ext.extmin.x,3),round(ext.extmin.y,3),round(ext.extmax.x,3),round(ext.extmax.y,3)]
                rec['ez_count']=sum(1 for _ in msp)
        except Exception as e:
            rec['ez_err']=str(e)[:60]
    else:
        rec['ez_err']='no-dxf'
    try:
        p=subprocess.run([BIN,'inspect',f,'--json'],capture_output=True,timeout=120)
        d=json.loads(p.stdout)
        insp=d.get('inspect',d)
        bb=insp.get('bbox')
        rec['bbtype']=type(bb).__name__
        if isinstance(bb,dict):
            rec['our_bbox']=[round(bb.get('min_x',0),3),round(bb.get('min_y',0),3),round(bb.get('max_x',0),3),round(bb.get('max_y',0),3)]
        elif isinstance(bb,list):
            rec['our_bbox']=[round(x,3) for x in bb[:4]]
        rec['our_keys']=[k for k in insp.keys() if 'bbox' in k.lower()][:3]
    except Exception as e:
        rec['our_err']=str(e)[:60]
    out.write(json.dumps(rec)+'\n');out.flush()
print('p2-done')
