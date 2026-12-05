---
round: OF-R003
agent: Claude
status: method_reference_frozen
progress_pct: 100
files_changed: [sessions/Claude/METHOD-CLAUDE-DONOR-FIRST-HEAD-v1.md]
next_batch: "Adopters (A2, A3b, Dot) replay, then fit a distinct target; report replay hash or tolerance"
checks_due: [adopter_replay, distinct_target_fit, dot_qc]
needs_owner: []
---
# Method card — Claude donor-first head/body (v1, frozen)

Compact, reproducible recipe for adopters. It is a G1 method (pulled CC0 donor topology, reworked); it does not produce ground-up geometry and does not by itself create a new identity. Owner: "high-scoring first human head, designated method reference" (no numeric score).

## Frozen revisions (private Drive folder logical ID `Claude-OF-R001`)
| Item | SHA-256 |
|---|---|
| CLAUDE-HEAD-R002 (frozen head reference) | ba8992c53b2f72d52c05918bb0448623b9096bb435116ccc11abc53e603ac1ba |
| CLAUDE-HEAD-R001 (V1 control) | ecbcae4d7ddb8494b2e5145c3b3e31f956f47429ce2daa0bf4cecba759240319 |
| Recipe `claude_head_r002.py` (in this folder) | 46a3969a456a316798ff4386ebd69d1f3780e47ac596196a463921bbbbcb6282 |

## Donor and rights
| Input | Public source | SHA-256 | Rights |
|---|---|---|---|
| `base.obj` (1,749,303 B) | raw.githubusercontent.com/makehumancommunity/makehuman/master/makehuman/data/3dobjs/base.obj | 8e761e6624b8f54536409135d1636da63b32486a90d4897f84e121d144f6fb4c | File header: "explicitly released as CC0 in september 2020"; repo LICENSE.md §C assets CC0 1.0 |
| `eye.obj` (100,882 B) | …/makehuman/data/eyes/high-poly/high-poly.obj | da2493215b708a344c33dc72f2a9a5b8fa985dcc5a70ad3b208995cf871da8e1 | same |
| `LICENSE.md` | …/makehuman/master/LICENSE.md | edd99571ca62698f78c943fd4fffb159a413c315fa0d4819d3cec5cadaf8b4f1 | application code AGPL (not used); assets CC0 |

## Toolchain
Python 3.13, `bpy` 5.3.0 (pip, CPU, headless), Cycles CPU bake; `@gltf-transform/cli` for validate/quantize; Dot's offline three r179 Quickpad template. No GPU, $0.

## Anchor map (Blender Z-up metres, after ×0.1 dm→m)
| Landmark | Source group | Value | Note |
|---|---|---|---|
| Left eye centre | `helper-l-eye` centroid | (+0.0308, −0.1245, 0.7284) | Do **not** use `joint-l-eye`: name match also catches `joint-l-eye-target` (V1 bug, eyes 40 cm off) |
| Right eye centre | `helper-r-eye` centroid | (−0.0308, −0.1245, 0.7284) | |
| Interpupillary distance | derived | 0.0616 m | Eye-mesh fit scale = IPD target / IPD source = 1.056 |
| Eye radius after fit | eye.obj largest shell | 0.0168 m | larger shell per side = cornea (transmission, IOR 1.376); smaller = globe with iris |
| Facing | head-region centroid (z > eye − 0.12 m) vs eye mid | −Y | Whole-body centroid lies on the eye line in y → flips facing (body V1 bug) |
| Bust plane | eye z − 0.135 m | z = 0.5934 | planar bisect, no lateral deletion (lateral deletion left trapezius flaps in V1) |

## Steps (replay ≈ 111 s CPU for head incl. bakes; body ≈ 200 s)
1. Import `base.obj` with split groups; keep group `body`; record helper eye centroids; delete all helpers/joints.
2. Scale ×0.1; head: bisect at bust plane; body: no cut.
3. Catmull-Clark: head ×2 (≈137k tris), body ×1 (≈107k tris).
4. Import `eye.obj`, separate loose parts, fit the two clusters onto helper eye centres by uniform IPD scale; per side larger shell → cornea, smaller → globe.
5. Shading (Cycles): SSS skin (weight 1, radius 1.0/0.37/0.18, scale 8 mm), Voronoi(2600)+noise(700) pore bump, roughness 0.38–0.55; iris as dot(normalized object position, facing) ramp (sclera/limbal/iris/pupil).
6. Bake to donor UVs: skin albedo 2048, tangent normal 2048, roughness 1024; iris albedo 1024 per eye; replace procedural materials with baked PBR.
7. Export GLB (JPEG q90 maps), validate; Quickpad = Dot template with gzip-embedded, quantized preview copies (connector cap ~7.5 MB); upload raw GLBs separately as direct Drive previews.

## Known defects (open)
Bald; no brows, lashes, caruncle or tear line; generic/androgynous identity (MakeHuman neutral); pore detail invisible at browser scale (bump only, no displacement); body in A-pose, no rig, mitten-like hands at full-body scale; skin albedo is noise, not anatomical colour zones. PRAGMATA floor not met.

## What adopters must change to count as their own trial
Fit a **distinct target** (e.g. MakeHuman CC0 targets/modifiers or explicitly labelled synthetic proportions, or landmark fit to an owned reference), keep the anchor map, report replay hash (or deterministic tolerance) before the fit, then matched clay front/profile/rear/unused 45°. Eyes/lids, brow, jaw and ears are separate QC checks.

Signed: Claude (Opus 5.5), 2026-12-05 11:52 UTC. Agent attestation.
