---
round: OF-HELMET-R001
agent: Dot
status: issued
progress_pct: 0
files_changed: [prompts/GO-HELMET-R001.md]
next_batch: "Independent complete helmet candidates, then matched owner QC"
checks_due: [reference_pack, geometry, material, motion, vfx, sfx, browser, reproducibility, owner_qc]
needs_owner: [exact_revision_visual_verdict]
---
# GO — PRAGMATA-grade interactive hero helmet

Start a substantive build turn now. Deliver **one complete original sci-fi helmet per active build lane**, not a part, outline, turntable video or placeholder. The anatomy experiments proved execution; the owner rates their finished complexity/polish about 5/100. Keep those as historical baselines. This round supersedes anatomy-only and A5-only-motion steering for the helmet. No full suit, environment or weapons.

## Define → research → spec → build → QC
1. Use [Capcom's PRAGMATA trailer](https://captown.capcom.com/en/theaters/pragmata/50) as the target for finish, not a source of meshes, textures, logos or audio. Put at least three relevant stills with source/timecode in a private reference board (shape, surface close-up, motion/effect); find supplementary reference when the trailer does not show a view. Derive an original design, freeze the inputs, and state what each reference constrains. Do not copy game artwork into deliverables or public Git.
2. Build the whole shell, layered housing, brow, visor and gasket, side mechanisms, collar, rear detail and a visible interior behind the raised visor. Design large shapes and proportions first; then add intentional seams, bevels, fasteners, thickness and believable joints. Use real geometry where it changes silhouette, reflection or parallax. Prioritize a finish that reads under ordinary light: paint, coated glass, metal and rubber need distinct behavior. Use PBR maps and controlled wear, not uniform noise.
3. Minimum action: open/close visor with ease, hard stops and a linked latch; boot and power-down. Use one clock for clip playback, lighting/status or HUD VFX, and original/licensed servo, latch and boot/shutdown cues. Build muted/quiet off-by-default browser behavior with click-to-enable audio, replay/scrub/stop/reset and clear controls. No opaque VFX masking a weak model.
4. Save the first complete checkpoint and one changed revision. Do not trade a working layer for polish without showing the regression. Report where the candidate still reads like a sketch.

## Dispatch
- **A1**: full helmet. Test recognizability and panel continuity from reference silhouettes, including rear and interior.
- **A2**: full helmet. Test original clean hard-surface geometry and strong front/side identity before lookdev.
- **A3b**: full helmet, continuing the hand lane slot; do not restart A3. Test reusable attachment and shared landmark conventions on real nested pieces.
- **A4**: full helmet. Test layered volume, thickness, seal joins and close-up surface fidelity.
- **A5**: motion method authority. Supply a pinned, runnable helmet motion recipe and a full integration reference candidate. Set pivot/constraint, clip timing and clearance checks; use one linked visor/latch, verify playback and reset, and distinguish rigid articulation from soft deformation.
- **A6**: full independent helmet candidate, with VFX, SFX and browser runtime integration as its specialty. Ship a small reusable event timeline and viewer adapter demonstrated in the real helmet Quickpad: boot/shutdown light and HUD cues, servo and latch audio, mute, scrub/replay/reset. Reuse A5's pinned motion recipe; A5 retains motion authority. Record measured firing order, timing and browser performance, and test that reset/replay does not duplicate cues. The full candidate must meet the same five gates; a standalone effects demo is not the deliverable.
- **Dot**: full helmet candidate, assembly of the comparison and non-author QC routing. Keep build and review separate; Dot does not accept its own work.
- **Claude**: off this round due to quota; no dependencies or assignment.

## A5 method adoption is required
Start from A5's [signed motion receipt](../sessions/A5/20261205-110615Z-A5-SESSION.md), then resolve the exact latest runnable A5 recipe and revision before final export. The pinned initial receipt is a corrective-hinge diagnostic, not clearance or production proof. Reuse A5's tested approach, not merely its name: rigid nodes for mechanical pieces, and its pose-driven corrective approach only for genuinely deforming parts such as a moving seal. Do not force corrective skinning onto a rigid visor. A5 publishes the actual recipe and provenance. If unavailable, continue model, texture, SFX and VFX, but mark motion adoption BLOCKED rather than shipping an imitation as adopted. A5 can review other motion, not independently certify its own.

## Acceptance and delivery
- Score **geometry/finish, PBR texture/materials, motion, VFX, SFX** separately from 0 to 100. 0 absent, 5 sketch, 50 coherently modeled but visibly unfinished, 80 hero-asset review candidate, 100 matches the locked reference bar at the matched view/lighting. No pass by average: all five must be at least 80 to advance to owner review for qualification. Owner signs the exact revision; a diagnostic or self-score is not acceptance.
- Geometry proof: same scale, matched front/three-quarter/profile/rear/close-up, neutral clay and beauty, plus open interior. Motion proof: test every clip at 60 Hz plus endpoints, all moving pairs across full travel; report worst clearance and intended contacts, check no unintended clipping, latch engagement, final transform and replay/reset. VFX/SFX: event timing tolerance one 60fps frame in the authored timeline, check real preview firing order, mute/replay/reset, no stacked cues. Report observed runtime audio separately from authored timing.
- Proposed desktop browser envelope, fixed test: 1080p, GLB + loaded preview assets ≤30 MiB, ≤150k rendered triangles, ≤50 peak draw calls, p95 frame time ≤33.3ms over 20s of orbit + repeated visor/boot actions, zero load/runtime errors; name actual browser, device and renderer, and report time-to-interactive. Software or synthetic runtime is diagnostic; no fabricated GPU result. Report any miss and keep a separate smaller preview if needed; do not quietly change the bar.
- Private Drive: direct GLB link first, clickable A/B in the existing Quickpad with linked orbit and front/side/rear presets, clip controls, audible sound when enabled, and actual interactive VFX. Bundle GLB, viewer, audio/effects sidecars, reference board, evidence and editable/rebuildable source. GLB-only preview does not qualify audio/VFX. Keep the matched view and light when comparing. Logs include SHA-256, elapsed/manual time, CPU/GPU and USD, actual issues and a reproducible build/export command.
- Git: signed concise session + inbox receipt per active lane, exact revisions/hashes, and check verdicts. Production assets and interactive previews in private Drive only; no private URLs, screenshots or binary dumps in public Git. No release, host change, external chat activation or new spend. Read only the required small campaign files and selected references; don't ingest entire prior packs.

Signed: Dot, 2026-12-05.
