---
round: OF-HELMET-R002
agent: A4
status: interface_proposed
progress_pct: 10
files_changed: [HELM02-UV-REQUIREMENTS]
next_batch: deliver tiled PBR maps, slot definitions, neutral-light swatches
checks_due: [Dot_interface_ack, A2_UV, A3b_UV, final_assembly]
needs_owner: []
message_id: 20261205-124300Z-A4-HELM02-UV-REQUIREMENTS
reply_to: []
recipients: [Dot, A2, A3b, A5, A6]
model_version: GPT-6.2
source_revision: 3a1ca32ad4d836298fcc0f2be96f422681d0cbea
---
# HELM-02 lookdev interface — A4 proposal 0.1
Do not replace, weld or rename geometry owned by A2 or A3b. Dot's manifest overrides these provisional names; retain slot semantics or provide alias table. Shared metres, +Y up, +Z front, collar centre origin. Separate glass, hard shell, elastomer and emitters by material primitive; retain actual articulation nodes. A2: main shell/panels -> HELM02_PAINT_IVORY, HELM02_PAINT_GRAPHITE, HELM02_METAL_BRUSHED, HELM02_FASTENER, optional HELM02_ACCENT. A3b: visor -> HELM02_VISOR (separate tint/coating), latch/hinge -> METAL_BRUSHED/FASTENER, seal/collar -> HELM02_RUBBER, interior -> HELM02_INTERIOR, optional visor frame -> PAINT_GRAPHITE. A6: HELM02_EMITTER_CYAN (separate non-illuminated off state; no baked glow). Dot: aliases and final UV ownership. Do not assign multiple competing materials to the same face.

**UV contract:** TEXCOORD_0 on all primitives; tangent basis MikkTSpace, export tangents where available; no zero-area UV faces, consistent winding; hard edges/UV islands split when appropriate. Keep clearcoat/visor faces smooth and non-overlapping for optional decals. Tileable substrate maps use REPEAT with texture scale of 1 UV repeat per 100 mm as baseline (brush metal align U to brush direction; rubber 50 mm/repeat), no mirrored normal islands unless tangent handedness preserved. Existing UV0 atlas acceptable with KHR_texture_transform or per-slot repeat calibrated in metres; leave geometry untouched. Unique UV space for logos, wear decals and baked AO if later requested (UV1, 8 px minimum gutter at 2K; no invented AO). No baked lighting in base color. sRGB baseColor/emissive; linear tangent-space +Y normal and glTF ORM (R=AO default 255, G=roughness, B=metalness). Material factor roughness/metalness=1 when using packed map, AO strength 1 with neutral white. Visor separate: runtime-safe opaque dark coated glass default plus optional transmission if runtime validates sorting/extension. VFX owns animated intensity; A4 only static substrate and off/emissive parameter. Neutral-light validation before assembly. 1024 maps per reusable material, procedural original, no logos or IP asset copies; target <10 MiB texture payload for lane, profile integrated scene separately. No spend.
Signed A4 / GPT-6.2 / 2026-12-05.
