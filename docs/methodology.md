# Benchmark Methodology

How the December 2025 comparison was executed. Every step is reproducible with the
scripts in `scripts/`.

## Contenders

| Tool | Mode | Notes |
|---|---|---|
| maiyulao-cad | CLI batch, no GUI | the audited engine |
| QCAD Professional | `dwg2pdf` batch CLI | commercial license, trial-mode 15s startup delay per invocation included in timings |
| GstarCAD 2027 (浩辰) | GUI, manual sampling | Linux version; GUI automation impossible because missing-xref dialogs block randomly |
| CAD看图王 9.2.0 | GUI, manual sampling | deepin-wine packaged Windows build on Linux |

## Test 1 — batch open/conversion success (312 files)

Every file in the corpus was opened by both CLI tools:

- maiyulao-cad: `inspect --json` (full parse + scene build)
- QCAD: `dwg2pdf` headless conversion

A "success" requires a zero exit code AND a non-empty output artifact. QCAD emits
exit code 0 even when it writes nothing — those count as failures here.

Raw outputs: `results/ours_results.jsonl`, `results/qcad_results.jsonl`.

## Test 2 — content completeness (ink coverage)

Success-output PDFs/PNGs were rasterized and compared by ink coverage: count of
non-background pixels per unit area. 33 real-drawing samples were compared pairwise
against QCAD output. This catches the failure mode where a converter writes a
technically valid page with the geometry scaled off-canvas — see Test 1 results.

Raw outputs: `results/ink_results.jsonl`, `results/qcad_inkscan.json`.

## Test 3 — coordinate precision vs independent oracle

ezdxf (independent Python implementation) computes per-entity bounding boxes as
oracle; both tools' extracted geometry is compared against it entity-by-entity:
line endpoints, circle centers/radii, arc angles.

Raw outputs: `results/precision_results.jsonl`, `results/precision2_results.jsonl`.

## Test 4 — GUI visual comparison (看图王 / 浩辰)

Same-file same-region crops at multiple zoom levels (overview / mid / detail /
text-level), screenshot pairs archived. GUI tools cannot be batch-automated —
this is itself a finding for batch-use scenarios. The 看图王 deepin-wine package
was installed from the deepin community wine repository.

## Caveats and honest limitations

- GPL libredwg test data is mostly synthetic ancient-version files; the
  permissive corpus skews non-Chinese. Chinese production coverage comes from
  the 4 client-production drawings.
- QCAD's trial-version startup delay inflates its per-file time by a constant
  ~15s; the speedup ratios are reported both with and without this constant.
- GUI comparisons are necessarily small-sample (12 files for GstarCAD).
