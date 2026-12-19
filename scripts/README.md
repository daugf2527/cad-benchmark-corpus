# Benchmark scripts

Research-grade harness used for the December 2025 benchmark. These are working
scripts, not a polished product — paths are configurable but expect some assembly.

| Script | Purpose | Usage |
|---|---|---|
| `ours_batch.py` | batch-run any CAD CLI over a file list, record rc/time/output size | `python3 ours_batch.py /path/to/cad-binary sized.txt` (env `BENCH_ROOT`) |
| `qcad_worker.sh` | QCAD dwg2pdf batch worker with per-file timeout | `BENCH_ROOT=. ./qcad_worker.sh` |
| `analyze.py` | cross-tabulate ours/qcad jsonl results | `python3 analyze.py` |
| `ink_cmp.py` | rasterize PDFs, measure ink coverage, pairwise compare | `python3 ink_cmp.py` |
| `precision.py` / `precision2.py` | compare extracted geometry against ezdxf oracle | `python3 precision.py` |
| `geom_cmp.py` / `geom_cmp2.py` | geometry-level comparison helpers | reference |
| `gstar_loop.sh` | semi-automated GstarCAD GUI sampling loop | reference |

All scripts honor `BENCH_ROOT` (default: current directory) for input/output paths.
File lists use `size_bytes|path` per line (see how `all_dwgs.txt` was built).
