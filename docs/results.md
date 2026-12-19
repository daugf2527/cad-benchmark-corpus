# Benchmark Results (December 2025)

## 1. Batch open/conversion success — 312 files

| Tool | Success | Failure mode |
|---|---|---|
| maiyulao-cad | **312/312 (100%)** | — |
| QCAD Professional | 292/312 (94%) | 20 files: exit code 0 but zero output bytes |

Even among real drawings (>100 entities) QCAD silently dropped one (ACEB10.dwg,
124 entities).

## 2. Content completeness — the headline finding

Of QCAD's 271 successfully-written PDFs, **208 (77%) are effectively blank**:
vector data exists in the file, but auto-fit placed the geometry off-page or
scaled it to a few pixels. Re-running without auto-fit produced even emptier
output (1140-byte blank PDFs).

maiyulao-cad renders the same files complete: full construction geometry,
annotation, dimension chains.

Pairwise ink-coverage comparison on 33 real-drawing samples:
**maiyulao-cad drew more content in 27, less in 0, tie in 2.**

Conclusion: commercial batch pipelines are unreliable in unattended operation —
exactly the scenario a drawing platform or agent uses.

## 3. Speed

| File class | maiyulao-cad | QCAD |
|---|---|---|
| Large real drawings (>500KB) | 0.71 s mean | 18.0 s mean (~25× slower) |
| Full corpus mean | — | ~149× slower including trial startup delay |

## 4. Coordinate precision

ezdxf oracle comparison: maiyulao-cad bounding boxes bit-match the oracle on
xmin/ymax for sampled files; deviation cases trace to oracle-side conversion
artifacts (libredwg conversion produces degenerate entities), not precision loss.
Dimension text values match GstarCAD GUI display digit-for-digit (28/28 sampled).

## 5. GUI visual comparison (看图王/浩辰 vs maiyulao-cad)

- Geometry/axis grids/dimension chains: mutually consistent, no parse errors either side.
- Text readability: maiyulao-cad wins several categories — dark-red-on-black text
  is illegible in 看图王's dark canvas; mid-zoom annotation text sparse in GstarCAD GUI.
- CJK SHX stroke fonts: par after the bigfont record-prefix fix
  (maiyulao-cad#154); before the fix, CJK room labels silently vanished or overlapped.
- Line-weight philosophy differs: maiyulao-cad renders lineweights (print-like),
  看图王 renders hairlines on black.
- GstarCAD honest detail worth copying: it logs font substitutions explicitly
  ("substituting DejaVuSans for Arial") — same philosophy as maiyulao-cad's
  degraded-reporting.

## 6. Known maiyulao-cad gaps found by this corpus

- CJK TTF fonts absent on bare Linux → text in simhei/宋体 styles reports missing
  unless font packages are provided (by design, reported honestly; fixed by font-pack
  distribution, see maiyulao-cad#133)
- AEC proxy-entity semantics incomplete (2494 entities in one production drawing,
  maiyulao-cad#132)
- Tianzheng native objects need more real-drawing validation samples (#134)

Raw per-file data: `../results/*.jsonl`.
