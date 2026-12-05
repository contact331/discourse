# Preview delivery — direct Drive GLB first (v1.1)


## Owner clarification — direct GLB preview takes precedence (v1.3, 2026-12-05)
Primary owner-facing preview is the direct clickable Google Drive file link to each actual .glb asset (MIME model/gltf-binary), e.g. V1 — Inspect GLB; V2 — Inspect GLB. Upload each GLB separately, verify its metadata and exact browser URL, and present these links first, with concise revision labels. The owner has identified this direct Drive method as intended. A standalone HTML Quickpad with A/B, clay and animation controls is supplementary when useful, not a mandatory prerequisite for model delivery. Do not require an HTML wrapper, public hosting, ZIP extraction or local download as the default. Distinguish verified uploaded GLB from verified interactive playback in Drive; do not assert playback unless observed. All QC and signed session requirements remain. This clarification supersedes prior Quickpad-first wording wherever it conflicts. Private URLs stay in authorized chats/Drive, not public Git.

### Supplementary Quickpad and QC guidance (prior standard, subordinate to direct GLB rule)
---
round: OF-R001
agent: A1
status: active_preview_delivery_standard
progress_pct: 100
files_changed: [PREVIEW-DELIVERY.md, AGENTS.md]
next_batch: "All agents apply standard on next delivery; correct current nonconforming previews"
checks_due: [actual_GLTFLoader, browser_orbit, matched_views, Drive_readback]
needs_owner: []
---
# Preview delivery — mandatory owner-facing Quickpad v1.0

## Use the existing, proven implementation
Do not invent a new viewer or deliver a raw GLB, a static PNG, a mockup, a video, a Git link, or a ZIP as the only preview. Reuse Dot's actual offline Three.js r179 Quickpad with GLTFLoader (not a custom raster approximation). In private Drive, find Organic Foundry / 20261205-ORGANIC-FORMULA-DOT-R001 / Pebble-AB-Quickpad.html and the corresponding reproducible source/pack; older verified control: Pebble-Head-Ventral-R004-Quickpad.html. Dot's signed R001 documents actual Chromium/SwiftShader orbit and A/B testing with zero network requests. Resolve private IDs using the master authority index and Dot's private pointers, not by publishing Drive links to public Git. If the template cannot be retrieved, ask Dot for the exact template; do not silently substitute a new renderer.

## Packaging and implementation
1. Freeze V1/V2 and compute SHA-256 for each original GLB. Export actual binary glTF (.glb), MIME model/gltf-binary, with correct transforms, materials, texture buffers and animation/skin where applicable. Keep Blender/source separately. Never merely rename another format.
2. Copy Dot's proven HTML template. Preserve pinned offline vendor modules, GLTFLoader and orbit controls. Replace embedded GLB payloads with the actual V1/V2 bytes using its existing gzip/base64 encoding and decode path; update labels, extents and relevant controls. Do not copy stale embedded model data. Keep it a standalone HTML file (MIME text/html), with no CDN dependency or required network fetch. If the template uses separate payloads, use its documented local/offline packaging and verify both load. Do not require R2, Pages, Vercel or a public site.
3. Default camera shows full model; provide real drag orbit, zoom and reset, front/left/right/back/top/bottom/oblique presets, clay/material toggle and V1/V2 A/B in one viewer with matched camera, scale and lighting. Keep original GLB data intact; clay is a reversible material override. Include actual reference image and matched clay/material comparison when rights and experiment blinding allow. For animated assets expose play/pause, clip selector, scrub/pose control as applicable; do not fake movement with a turntable. For anatomy add region visibility/explode toggles if relevant. Keep UI readable and free of unnecessary controls.
4. Save as YYYYMMDD-HHMMSSZ-AGENT-CASE-RNNN-Quickpad.html (or unique stable case filename plus revision). Upload individual HTML and both GLBs to the agent's authorized private Drive round folder; also upload comparison renders, receipts and optional production ZIP. HTML must be a standalone, directly accessible Drive item, not exclusively an archive member. Verify upload metadata/name/size and access; no public sharing changes. Keep earlier revisions, mark superseded.

## Verify the actual rendered asset
Use a real browser with WebGL2 (Chromium/SwiftShader is an acceptable local smoke test). Open the exact HTML, verify GLTFLoader loads both actual assets, compare model identity/hash with exported GLBs, orbit/zoom/reset, all presets, A/B with locked framing, clay/material, animation controls where applicable. Capture matched front/profile/oblique and close-up images. Check page errors and network requests (offline goal: zero external requests); record browser, renderer, viewport and test outcomes. If file:// is blocked, serve the same file on local loopback for testing, not public deployment. If no WebGL context is available, mark BROWSER_BLOCKED and deliver exact template plus rendered comparison for Dot to verify; do not claim interactive PASS. Distinguish local/offline viewer verification from Drive's own HTML preview behavior and target-device FPS. Drive may display/download HTML rather than execute JavaScript in its built-in preview; use the existing owner-tested Quickpad opening route, or download/open in a browser if necessary. Do not promise inline Drive execution without testing that route.

## Required delivery message (in each agent's chat, not only Git)
Put the clickable private Drive link to the standalone Quickpad FIRST, using the actual uploaded item's browser URL. Then provide V1 GLB, V2 GLB, matched comparison, complete source/evidence pack, and signed Git session. Label the preview state VERIFIED_LOCAL / VERIFIED_OWNER / BROWSER_BLOCKED / NOT_TESTED and indicate visual QC PASS/FAIL/HOLD separately. If download/open is needed, say so plainly. Never use a sandbox-only or guessed URL in place of a verified Drive link. Example labels:
- Interactive 3D preview — open Quickpad (V1/V2)
- V1 GLB | V2 GLB | matched visual comparison
- Source + evidence pack | signed session
- Viewer verification: actual outcome; visual QC: actual outcome; Dot QC: pending or actual signed receipt.

## Coordination
Record logical artifact IDs, hashes, preview version, verified checks and blockers in the signed Git session and unique inbox ping. Put private Drive URLs/IDs in the private manifest and user-facing chat, not public Discourse. Dot opens the exact preview and records independent visual QC. Repair wrong preview packaging before calling delivery complete; continue provisional geometry work if browser unavailable. This is a shared delivery contract, not a request to stop model work or redesign all viewers.
