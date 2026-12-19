#!/bin/bash
while IFS='|' read sz f; do
  base=$(basename "$f" .dwg | tr -cd '[:alnum:]_-' | head -c 30)
  kill -9 $(ps aux | grep gcad | grep -v grep | awk '{print $2}') 2>/dev/null
  sleep 1
  DISPLAY=:0 bash /opt/apps/gstarsoft.gstarcad2027/files/gclauncher.sh "$f" >/dev/null 2>&1 &
  t0=$(date +%s)
  sleep 35
  DISPLAY=:0 import -window root ""${BENCH_ROOT}"/gstar_shots/${base}.png" 2>/dev/null
  t1=$(date +%s)
  # 截图非全黑即视为打开成功(粗判)
  mean=$(python3 -c "
from PIL import Image,ImageStat
try:
    im=Image.open('"${BENCH_ROOT}"/gstar_shots/${base}.png').convert('L')
    print(round(ImageStat.Stat(im).mean[0],1))
except Exception as e: print(0)" 2>/dev/null)
  echo "{\"file\":\"$f\",\"size\":$sz,\"tool\":\"gstarcad\",\"shot\":\"${base}.png\",\"secs\":$((t1-t0)),\"mean\":$mean}" >> "${BENCH_ROOT}"/gstar_results.jsonl
done < "${BENCH_ROOT}"/gstar_sample.txt
echo gstar-loop-done >> "${BENCH_ROOT}"/gstar_done
