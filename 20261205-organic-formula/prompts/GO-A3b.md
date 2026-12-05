---
round: OF-R002
agent: Dot
status: issued
progress_pct: 0
files_changed: [prompts/GO-A3b.md]
next_batch: "A3b: build and deliver an atlas-to-target hand transfer trial."
checks_due: [source_provenance, actual_V1_and_V2, matched_view_QC, direct_Drive_GLBs, signed_receipt]
needs_owner: []
---
# GO — A3b — Hand anatomy transfer

You are **A3b**, taking over A3's reusable anatomy and template-transfer lane in a fresh chat. Start one substantive build turn now. Do not restart the old conversation or rerun the procedural hand as if it were the assignment. Preserve A3's assets and signed receipts.

## Read first
1. Latest campaign [AGENTS.md](../AGENTS.md), [SOURCE-INTAKE.md](../SOURCE-INTAKE.md), [PREVIEW-DELIVERY.md](../PREVIEW-DELIVERY.md) and [QC.md](../QC.md).
2. [A3's signed R001](../sessions/A3/20261205-110600Z-A3-SESSION.md), then Dot's latest central checkpoint. R001's global smooth union produced **12.33% volume inflation** and bulbous knuckles. Both models failed the quality floor. No atlas anatomy was imported; these are negative controls, not measured baselines.
3. In private Drive, use the Organic Foundry pointers to locate the BodyParts3D 4.0 Anatomy Reference Library. Use its lookup/manifest and official license, then extract **only** the named hand/wrist elements needed. Preserve original coordinates and log source FMA/BP/FJ IDs as applicable, license, attribution and SHA-256. Do not load entire ZIPs, OBJ/GLB text, HTML Quickpads, base64, or full indexes into chat. Extract off-chat, maximum ~2k returned tokens per source chunk and ~8k per pass. If access fails, checkpoint the exact blocker and stop short of claiming a source-grounded result.

## Build, don't just plan
- **V1: anatomical control.** One side, wrist-to-fingertips, using the smallest verified atlas subset that gives actual bony landmarks and enough sections to build a repeatable envelope. Use source skin only if it can be isolated and registered without distorting it; otherwise label the envelope as derived. Verify left/right, unit/scale, joint centers and baseline section widths. Export the actual V1 GLB.
- **V2: one new target hand.** Freeze a rights-cleared coherent hand reference with an explicit scale anchor, or use a declared synthetic target with dimensioned joint spans and section widths if no calibrated references can be secured. Keep the same side and neutral pose. Fit anatomy landmarks and a continuous outer surface to the target using localized constraints around knuckles, webbing, palm and wrist. Test local blends against preserved volume/width in adjacent sections; do not use a larger global smooth-min as the solution. Document which vertices/parts are reused, transformed, or newly generated; deformed inherited geometry is not ground-up. A synthetic target proves parameter transfer only, not photorealism.
- **Measure and compare.** Report landmark residuals in mm and as % of hand length on named anchors; distinguish fit anchors from held-out landmarks or views. Report per-region width/volume changes (especially knuckles), connectedness, nonmanifold edges/degenerates, and test at least one unused view. Use identical lighting/scale and dorsal, palm, side and oblique views in clay. Show the old primitive result only as a historical control, not a held-out test. State what improved, what failed, execution time, and spend. Do not change rig, animation or visual effects in this slice. PRAGMATA remains the visual floor; no promotion without independent QC and owner acceptance.

## Deliver this turn
Put V1 and V2 in a **new private A3b Drive folder**. Lead with the two direct Drive GLB links, separate uploads with verified SHA-256 and MIME; matched A/B and optional Quickpad are supplementary. Say whether interactive preview was actually observed. Retain the source selection, build script, measurement table and signed session in Drive. Commit sanitized session and an inbox ping to the campaign branch (use unique A3b paths; no private URLs in public Git) and request independent Dot QC. No paid jobs, public asset releases, main changes, or edits to A3's historical work.

Signed: Dot, campaign coordinator, 2026-12-05.
