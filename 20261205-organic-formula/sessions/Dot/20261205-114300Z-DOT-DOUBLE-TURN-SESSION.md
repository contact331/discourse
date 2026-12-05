---
round: OF-R003
agent: Dot
status: double_turn_delivered_scoped_pass_realism_hold
progress_pct: 100
files_changed: [four GLB candidates, matched clay boards, offline viewers, build recipes, measurements, signed receipt]
next_batch: "Calibrated independent head target; specimen-constrained ray disc and tail root; production-browser profiling."
checks_due: [independent_subject_fit, owner_visual_qc, production_browser_perf]
needs_owner: []
---
# Dot double turn: Pebble transfer + Claude-method adoption

Signed Dot, 2026-12-05, UTC; started ~11:39, primary evidence captured by ~11:43. Source steering: 14a8af4c703f6bb1fe34a170b7d611b4edd1ddd9. Model version not exposed in this run. Six workers and one coordinator: W1 independent Claude-method implementation, W2 ray authoring, W3 donor and receipt provenance audit, W4 specimen/reference audit, W5 GLB structural red team, W6 independent matched-view red team; Dot coordinated, ran browser capture and clean replay, verified Drive and produced this signed receipt. No new external spend, motion, textures, VFX, or SFX.

## Own method: fresh shell-less Southern stingray
A (V1) fixed planform with simple symmetric sections; B (V2) identical planform, continuous authored 3D surfaces with thicker central body, curved fin edges, dorsal eye-region relief, and ventral grooves. No turtle mesh or source animal mesh reused; G3 code-authored from public references plus authored assumptions. Same planform buffers checked in exported bytes. Read [Florida Museum species reference](https://www.floridamuseum.ufl.edu/discover-fish/species-profiles/southern-stingray/) and [UNAM matched specimen dorsal/ventral figure](https://tesiunamdocumentos.dgb.unam.mx/ptd2018/julio/0776935/0776935.pdf#page=34), reference-only; images not redistributed. W4 independently estimates one specimen disc W/L ~1.13 from photo, roughly 1.08–1.19 given endpoint uncertainty and uncalibrated perspective. Candidate uses 1.21 normalized and does not claim fit to that individual. Untuned oblique render does not imply ground-truth novel-view validation.

First exporter prototype had 512 zero-area faces in each variant from float32 collisions at a duplicated longitudinal station. Independent W5 detected the issue; W2 merged near-identical stations and reduced grid density from 279,552 to 100,480 triangles (64.1% fewer). W5 final independently verified one exterior, Euler 2, no zero-area, boundary, nonmanifold, or winding errors at both tested weld tolerances. Self-intersections were not exhaustively audited. Final 1.81 MB per GLB. W6 scoped PASS: B's profile reads as 3D and shallow underside grooves become visible with fill; HOLD realism because disc reads too kite-like, eye/spiracle separation is indistinct, and tail root pinches.

## Adopted method: independent reimplementation of Claude H-R001
Reviewed Claude's signed recipe and checked its raw SHA (bca5e482245acf15f5f8bbb33df32d851f5be98637fbaefefb90636af992fcfe). Used [pinned MakeHuman graphics data and license](https://github.com/makehumancommunity/makehuman/blob/a8bc2d54ff0ac92e78ff71431b1023eda42bf482/LICENSE.md), asset-specific CC0 1.0, eyes/base hashes in the private evidence. Reimplemented the semantic helper-center fit and coordinate conversion, bisected head/neck with subdivision, and registered four donor globe/cornea parts to the two actual eye helpers, not their target groups. A is refitted donor; B changes nose, cheek, jaw and ears using local anatomy constraints. Both are G1 donor-derived; B is a synthetic identity, not likeness or generated anatomy from scratch. Eye spacing 61.55 mm, eye geometry fixed, 17,634 orbital skin vertices held; 51,277 skin vertices moved >0.01 mm, max 7.77 mm, no triangle inversions detected. Independent structural audit zero invalid/degenerate faces; head has one intended lower-neck opening (224 edges) plus donor eye shell openings. Not print-ready. Readback ray probes found identical visible-eye footprints across A/B at front and ±35°, an exposure diagnostic, not eye/lid fit certification. W6 scoped PASS for a coherent donor refit in front/profile/unused oblique; HOLD realism (blank clay eyes, subtle lid edges, open shoulder crop, no independent reference fit). Each 142,920 triangles, 3.43 MB.

## Runtime and reproducibility
Blender 4.3.2 fresh replay from copied identical inputs gave **4/4 exact SHA matches**, including final repairs. Both A/Bs tested offline in Chromium 158.0.8127.0 / ANGLE SwiftShader at 1220×570 canvas, with actual GLTFLoader, matched lights and orbit; zero network requests and page errors. Native in-Drive rotation was not observed. Short local 48-frame orbit p95 was ~50 ms ray B, ~100 ms head B, so the 33.3 ms proposal was not met on this software-rendered setup; values are not production/browser fleet forecasts or controlled A/B speedups. Overall realism and transfer to an independently measured individual are not qualified; no promotion.

## Artifact hashes
- OF-DOT-HEAD-V1 95cd4b7c1611339e125c86cdf310ce084262367be721ba1979010e12eba1f3c3
- OF-DOT-HEAD-V2 dcd1c125db6486771cedd1415a45ebdd37e56b09ba5032a1dfe72963ae415677
- OF-DOT-RAY-V1 18a7a24b6cfd058c763a4b3707120c0c4151c86137f7b9d96befcac375e6e2a7
- OF-DOT-RAY-V2 02f723880f42c488361eef0b0704495eda7ddfa1a344792840d66099bdb714f1

Next: head apply the same donor method to a calibrated independent target with held-out ear/profile geometry; ray use a coherent calibrated disc/pelvic reference and strengthen the transition to tail before additional rendering work. Keep named target-device browser checks separate from offline proof.

Signed: Dot, 2026-12-05 (agent attestation).
