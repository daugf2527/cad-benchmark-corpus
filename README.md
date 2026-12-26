# CAD Benchmark Corpus

A public test corpus and reproducible benchmark harness for CAD viewer/converter
software (DWG/DXF), assembled during a comparative audit of
[maiyulao-cad](https://github.com/daugf2527/maiyulao-cad) against commercial tools
(QCAD Professional, GstarCAD / 浩辰CAD, CAD看图王).

## Contents

- **`corpus/permissive/`** — 126 initial DWG files (plus 420 verified permissive DWGs/DXFs added in 2026-12) redistributable under permissive licenses
  (MIT / Apache-2.0 / CC0 / vendor-official samples), organized by source.
  See `corpus/permissive/ATTRIBUTION.md`.
- **`corpus/client-production/`** — real production drawings contributed by the
  repository owner (confirmed redistribution rights). These carry the features
  synthetic corpora lack: SHX bigfont CJK text, dense dimension chains, nested
  title blocks, municipal-scale coordinates.
- **`manifests/restricted-corpus-files.txt`** — 168 additional benchmark files that
  are NOT redistributed here for license reasons (GPL project test data, or upstream
  repos with no license grant).
- **`manifests/extra-restricted-2026-12.jsonl`** — metadata-only index (581 entries,
  no binaries) of additional GPL, no-license, or unverified-provenance external sets
  excluded from direct redistribution (`qcad`, `libredwg`, `nextgis/dwg_samples`,
  `electronics_dxf`, `gis_china`, `bench_mixed`).

### 2026-12 expansion (+420 verified permissive files, +118.3 MiB)

Added deduplicated (SHA-256) permissive/public-domain files under `corpus/permissive/`:
`wsdot_road_bridge_elec/` (244), `ezdxf_samples/` (104), `acadsharp_extra/` (39),
`maiyulao_synthetic/` (20), `gis_estonia_maaruum/` (7), `autodesk_xref_office/` (3),
`mlightcad_extra/` (2), and `autodesk_fixtures_extra/` (1). See
`corpus/permissive/ATTRIBUTION.md` for per-source licenses and attribution terms.
- **`scripts/fetch_restricted_corpus.sh`** — materializes those 168 files by cloning
  each upstream repo at the exact pinned commit used in the benchmark.
- **`scripts/`** — the benchmark harness: batch runners, QCAD comparison worker,
  ink-coverage analysis, coordinate-precision oracle comparison.
- **`results/`** — raw JSONL outputs of the December 2025 benchmark runs.
- **`docs/methodology.md`** — exactly how the comparison was executed, so it can be
  reproduced or challenged.
- **`docs/results.md`** — the headline numbers and per-category analysis.

## Quick start

```bash
# 1. fetch the restricted corpus portion (optional; permissive+client files are already here)
scripts/fetch_restricted_corpus.sh

# 2. run the batch benchmark with any CLI CAD tool
python3 scripts/ours_batch.py /path/to/cad-tool corpus/permissive results/

# 3. analyze
python3 scripts/analyze.py
```

## Corpus composition (312 files total)

| Source | Files | License/ redistribution |
|---|---|---|
| libredwg test data | 144 | fetch script (GPL project) |
| go-cad | 43 | Apache-2.0, included (upstream `lw_*` LibreDWG copies excluded) |
| public manifest (acadsharp/autodesk/mlightcad) | 20 | MIT/official samples, included |
| batchplot-plugin | 24 | MIT, included |
| DwgIO | 19 | MIT, included |
| aem-autocad-design | 10 | no license grant, fetch script |
| autocad-library | 8 | CC0, included |
| misc small sources | 26 | mixed, see manifests |

Plus 3 client-production drawings (in `corpus/client-production/`).

## License

Benchmark scripts, docs and results in this repository: MIT.
Corpus files retain their upstream licenses — see `corpus/permissive/ATTRIBUTION.md`.
Client-production drawings are contributed by the repository owner.
