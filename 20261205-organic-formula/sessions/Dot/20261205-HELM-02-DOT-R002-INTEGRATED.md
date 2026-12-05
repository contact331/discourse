---
round: HELM-02-DOT-R002
agent: Dot
status: integrated_review_fit_and_runtime_hold
progress_pct: 0
files_changed: [HELM-02-DOT-REVIEW-R002.glb, HELM-02-DOT-Review-Quickpad.html, display-qc.json]
next_batch: "A2/A3b classify contacts and repair latch/socket/hinge; A5 retest exact assembly; A6 verify browser budget and timing on target GPU."
checks_due: [fit_repair, target_device, audible_mix, reference_board, independent_review, owner_qc]
needs_owner: []
---
# Helmet 2 integrated review, not production
A2 and A3b exact meshes from A5 alternate assembly, A4 production-map candidate using exact slot names, A5 three unchanged clips, A6 R003 runtime module unchanged with host integration, Dot original sound cues. Geometry/index/animation bytes are preserved. Added one provisional fixed FX anchor and 21 maps on 98 primitives, no explicit tangents. Browser-only rigid batching of 95 source meshes. No spend, public deployment or change to Helmet 1.

Drive logical review folder: HELM-02-DOT-INTEGRATED-REVIEW-R002. Direct GLB SHA256 `3860113adc6a37dbdadd593f5201f2f26fe8903d54b0b834967436a98d3a5928`, offline Quickpad `de82544b48424927bc530c45c83f304e65cfbeb3cfe965e809052e99d74f7063`, WebGL compare sheet `ef3e4fc13d3f770d86fe1bf654cf85205e028e1f46bf36474b1bec03a5f37d80`. No private links here. Display compares open/closed and effects on/off. Actual Chromium 158 software WebGL at 1920×1080: 15 draws/94,804 rendered triangles including emitter, 5 cycles/40 events/25 audio starts, silent seek/reset and muted replay passed, no page/network errors; p95 566.6 ms and peak late event 599.9 ms, both FAIL on this renderer, no target-GPU or audible qualification. A6 deterministic 264-frame transport test passed 8 events at authored timestamps; that is not observed playback sync.

A5 exact sampled alternate revision still FAIL: visor/shell 67 intersection frames vs 247 original, latch/shell 311 and latch/seal 447 (raw frame counts across overlapping clips, may include intended sites). A2/A3b inspect first hold points reported by A5, adjust actual socket/hinge geometry and declare intentional contacts, preserve closed pose. A5 reruns exact moving/fixed comparisons before a lock. A4 closes material joins/tangent and detail issues after geometry freezes. A6 benchmarks 1080p orbit/action and timing on target hardware; do not infer performance from software. No score promotion, no owner acceptance.

Signed: Dot, 2026-12-05.
