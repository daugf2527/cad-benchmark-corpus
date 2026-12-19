import os
import json,statistics
ours={json.loads(l)['file']:json.loads(l) for l in open(os.environ.get('BENCH_ROOT','')+'/ours_results.jsonl')}
qcad={json.loads(l)['file']:json.loads(l) for l in open(os.environ.get('BENCH_ROOT','')+'/qcad_results.jsonl')}
files=sorted(set(ours)|set(qcad))
both=len(files)
o_ok=sum(1 for f in files if ours.get(f,{}).get('ok'))
q_ok=sum(1 for f in files if qcad.get(f,{}).get('ok'))
o_t=[ours[f]['secs'] for f in files if ours.get(f,{}).get('ok')]
q_t=[qcad[f]['secs'] for f in files if qcad.get(f,{}).get('ok')]
print(f"files={both} ours_ok={o_ok} qcad_ok={q_ok}")
print(f"ours secs: mean={statistics.mean(o_t):.2f} max={max(o_t):.1f}")
if q_t: print(f"qcad secs: mean={statistics.mean(q_t):.2f} max={max(q_t):.1f}")
# qcad失败列表
qf=[f for f in files if not qcad.get(f,{}).get('ok')]
print(f"qcad_fail={len(qf)}")
for f in qf[:8]: print(' QFAIL',qcad.get(f,{}).get('rc'),f.split('/')[-1])
of=[f for f in files if not ours.get(f,{}).get('ok')]
print(f"ours_fail={len(of)}")
for f in of[:8]: print(' OFAIL',ours.get(f,{}).get('error','')[:60],f.split('/')[-1])
# 都成功的集合里速度对比
common=[f for f in files if ours.get(f,{}).get('ok') and qcad.get(f,{}).get('ok')]
if common:
    sp=statistics.mean(qcad[f]['secs'] for f in common)/statistics.mean(ours[f]['secs'] for f in common)
    print(f"common={len(common)} speedup ours vs qcad = {sp:.1f}x")
# 缺失字体统计
ms=sum(1 for f in files if ours.get(f,{}).get('missing_shx'))
print(f"ours files with missing_shx_fonts: {ms}")
