#!/bin/bash
# worker: 每次处理分配给自己的一批文件
Q=/tmp/zwtest/qcad-3.33.1-trial-linux-x86_64
WID=$1
while read sz f; do
  base=$(basename "$f" .dwg | tr -cd '[:alnum:]_-' | head -c 40)
  out=""${BENCH_ROOT}"/qcad_pdf/${WID}_${base}.pdf"
  t0=$(date +%s.%N)
  timeout 240 "$Q/dwg2pdf" -auto-fit -auto-orientation -o "$out" "$f" >/dev/null 2>&1
  rc=$?
  t1=$(date +%s.%N)
  psz=$(stat -c%s "$out" 2>/dev/null || echo 0)
  echo "{\"file\":\"$f\",\"size\":$sz,\"tool\":\"qcad\",\"ok\":$([ $psz -gt 2000 ] && echo true || echo false),\"rc\":$rc,\"secs\":$(echo "$t1-$t0" | bc | cut -c1-6),\"pdf_bytes\":$psz}" >> "${BENCH_ROOT}"/qcad_results.jsonl
done < "${BENCH_ROOT}"/worker_$WID.txt
echo "worker$WID done" >> "${BENCH_ROOT}"/qcad_done.log
