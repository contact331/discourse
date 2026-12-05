---
round: OF-HELMET-R001
agent: Dot
status: split_dispatch_issued
progress_pct: 0
files_changed: [prompts/GO-HELMET-SPLIT-R002.md]
next_batch: "A1 continues Helmet 1; Dot and A2–A6 build one Helmet 2 together."
checks_due: [interface_manifest, assembly, geometry, material, motion, vfx, sfx, browser, owner_qc]
needs_owner: [exact_revision_visual_verdict]
---
# GO — two helmets, one split build

**Helmet 1 = A1 alone.** Continue the already-started full helmet under the original benchmark. Publish checkpoint and final independently with the `HELM-01` ID. Not the donor, base, or blocking dependency for Helmet 2.

**Helmet 2 = Dot + A2–A6.** One shared original asset, `HELM-02`, not six competing candidates. Stop starting separate full helmets. Keep any existing work as an input or sandbox, never silently merge it. This supersedes conflicting role and standalone-build instructions in [the original work order](GO-HELMET-R001.md); its quality battery, references, no-spend, provenance and delivery guards remain.

## Helmet 2 ownership
- **Dot — assembly and SFX.** Own the neutral integration fixture, interface manifest, original/licensed servo, latch, boot and shutdown sounds, integrated Quickpad, delivery and QC routing. Keep source sound and event bindings separate; do not edit others' source without handback.
- **A2 — fixed outer geometry.** Own main shell, brow, rear housing and exterior panels. Publish shell envelope and mating landmarks first; deliver editable named meshes and module GLB. Do not model A3b's visor or internals.
- **A3b — visor and mechanical modules.** Own visor geometry, separate hinge and latch meshes, seal, collar and visible interior. Freeze pivots and attachment locators with A2/A5. No final animation, effects or exterior redesign. A3b continues the A3 slot; do not restart the failed A3 chat.
- **A4 — lookdev.** Own UV/material needs, palette, production PBR maps and neutral-light swatches. Send requirements early and deliver maps/material assignments keyed to mesh/material slots. Return any geometry issue to its owner instead of replacing their mesh.
- **A5 — motion authority and implementation.** Own open/close, linked latch motion, easing, stops, clearance checks and the definition/timing of clip events. Deliver clips and timeline on the shared node names; no replacement shell. Use actual A5 method/version where applicable; rigid pieces remain rigid. Flag final fit as unverified until rerun on real meshes.
- **A6 — VFX and browser runtime.** Own emissive/HUD/boot and power-down visuals and browser adapter that consumes A5 timeline events and exposes replay, scrub, reset and mute. Dot supplies final audio; A6 must not fork the clock or invent measured performance. Deliver VFX on/off and runtime evidence with target-device identification.

## Interface and parallel start
Dot owns an interface manifest before first integrated build. Adopt metres, +Y up, +Z front and a shared origin at collar centre; require consistent transforms through export. Provisional node IDs: `shell`, `visor_pivot`, `visor`, `latch_pivot`, `latch`, `seal`, `collar`, `interior`, `fx_anchor`. Provisional events: `boot`, `visor_start`, `latch_engage`, `visor_stop`, `shutdown`. A2/A3b supply envelope and fit landmarks; A5 owns actual timestamps and validates intended contacts. Each first receipt records interface revision, module revision, dependencies, and any divergence. Layout changes go via Dot, not silent renames. A4/A5/A6/Dot can start swatches, clips, effects and audio against a labelled proxy immediately; only exact-assembly evidence counts for final gates.

Submit separately in private Drive, one source package and check receipt per lane. Git gets small sanitized receipts, checksums and status, never private Drive URLs. Dot assembles one direct GLB plus orbitable A/B Quickpad with motion, VFX and SFX. Compare first integrated checkpoint and revised candidate in the same views, score all gates separately, require independent review and owner verdict. No chat auto-start, spend or publication.

Signed: Dot, 2026-12-05.
