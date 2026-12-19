import os
import json,subprocess,os,sys
sys.path.insert(0,'/home/ubuntu/repos/maiyulao-cad/.venv/lib/python3.12/site-packages')
import fitz
from PIL import Image
BIN='/home/ubuntu/repos/maiyulao-cad/rust/cadpeek_rs/target/debug/maiyulao-cad'
os.makedirs(os.environ.get('BENCH_ROOT','')+'/ink',exist_ok=True)
def ink_of_png(p):
    im=Image.open(p).convert('L')
    px=list(im.getdata())
    return sum(1 for v in px if v<200)/len(px)
def ink_of_pdf(p):
    d=fitz.open(p)
    pg=d[0]
    pm=pg.get_pixmap(dpi=50)
    tot=pm.width*pm.height
    dk=sum(1 for i in range(0,len(pm.samples),3) if pm.samples[i]<200)
    return dk/tot
res=open(os.environ.get('BENCH_ROOT','')+'/ink_results.jsonl','w')
qf=open(os.environ.get('BENCH_ROOT','')+'/qcad_results.jsonl').read().splitlines()
qmap={json.loads(l)['file']:json.loads(l) for l in qf}
import glob
for line in open(os.environ.get('BENCH_ROOT','')+'/ink_sample.txt'):
    f=line.strip()
    base=os.path.basename(f)[:-4][:30]
    # ours render
    opng=fos.environ.get('BENCH_ROOT','')+'/ink/{base}_ours.png'
    try:
        subprocess.run([BIN,'render',f,'-o',opng,'--format','png'],capture_output=True,timeout=90)
    except Exception: pass
    # qcad pdf path
    # 找对应pdf
    qpdf=None
    for g in glob.glob(os.environ.get('BENCH_ROOT','')+'/qcad_pdf/*.pdf'):
        if base.replace('_','')[:15].lower() in os.path.basename(g).replace('_','').lower():
            qpdf=g;break
    rec={'file':f}
    try:
        if os.path.exists(opng) and os.path.getsize(opng)>500:
            rec['ours_ink']=round(ink_of_png(opng),4)
    except Exception as e: rec['ours_err']=str(e)[:50]
    try:
        if qpdf and os.path.getsize(qpdf)>2000:
            rec['qcad_ink']=round(ink_of_pdf(qpdf),4)
            rec['qpdf']=os.path.basename(qpdf)
    except Exception as e: rec['qcad_err']=str(e)[:50]
    res.write(json.dumps(rec)+'\n');res.flush()
print('ink-done')
