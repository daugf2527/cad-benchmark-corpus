import os
import subprocess,json,os,sys
sys.path.insert(0,'/home/ubuntu/repos/maiyulao-cad/.venv/lib/python3.12/site-packages')
import ezdxf
from ezdxf import bbox as ezbb
BIN='/home/ubuntu/repos/maiyulao-cad/rust/cadpeek_rs/target/debug/maiyulao-cad'
DWG2DXF='/tmp/libredwg-0.13.4/programs/dwg2dxf'
os.makedirs(os.environ.get('BENCH_ROOT','')+'/prec',exist_ok=True)
# 选真实图纸(实体>300, 大小>100KB)
ours={json.loads(l)['file']:json.loads(l) for l in open(os.environ.get('BENCH_ROOT','')+'/ours_results.jsonl')}
cand=[f for f,r in ours.items() if (r.get('entities') or 0)>300 and r['size']>100000]
# 去重(按size+basename)
seen=set();sel=[]
for f in sorted(cand):
    k=(ours[f]['size'],os.path.basename(f))
    if k in seen: continue
    seen.add(k);sel.append(f)
sel=sel[:24]
print(f"precision sample: {len(sel)} files")
out=open(os.environ.get('BENCH_ROOT','')+'/precision_results.jsonl','w')
for f in sel:
    base=os.path.basename(f)[:-4][:25].replace(' ','_')
    dxf=fos.environ.get('BENCH_ROOT','')+'/prec/{base}.dxf'
    rec={'file':f}
    try:
        subprocess.run([DWG2DXF,'-o',dxf,f],capture_output=True,timeout=120,cwd=os.environ.get('BENCH_ROOT','')+'/prec')
        if not os.path.exists(dxf) or os.path.getsize(dxf)<100:
            # dwg2dxf输出命名可能不同
            alt=dxf.replace('.dxf','.dxf')
        doc=ezdxf.readfile(dxf)
        msp=doc.modelspace()
        # 修复layer off (libredwg伪影)
        for layer in doc.layers:
            if layer.is_off():
                try: layer.on()
                except Exception: pass
        ext=ezbb.extents(msp.flatten())  # flatten展开block
        rec['ez_bbox']=[round(ext.extmin.x,2),round(ext.extmin.y,2),round(ext.extmax.x,2),round(ext.extmax.y,2)]
        rec['ez_count']=sum(1 for _ in msp)
    except Exception as e:
        rec['ez_err']=str(e)[:100]
    try:
        p=subprocess.run([BIN,'inspect',f,'--json'],capture_output=True,timeout=120)
        d=json.loads(p.stdout)
        insp=d.get('inspect',d)
        bb=insp.get('bbox') or insp.get('bbox_world') or {}
        if isinstance(bb,dict):
            rec['our_bbox']=[round(bb.get('min_x',0),2),round(bb.get('min_y',0),2),round(bb.get('max_x',0),2),round(bb.get('max_y',0),2)]
        elif isinstance(bb,list):
            rec['our_bbox']=[round(x,2) for x in bb[:4]]
        else:
            rec['our_bbox_raw']=str(bb)[:100]
    except Exception as e:
        rec['our_err']=str(e)[:100]
    out.write(json.dumps(rec)+'\n');out.flush()
print('precision-done')
