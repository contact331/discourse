"""CLAUDE-HEAD-R002 — V2 of head iteration from CC0 MakeHuman base mesh (provenance G1: pulled CC0 base, reworked).
Adds: head/neck extraction, Catmull-Clark subdivision, explicit eye globes + procedural iris + separate cornea,
SSS skin with pore-scale micro relief, matched clay A/B against Dot's Vespera R011, GLB export.
Usage: python3 claude_head_r001.py OUTDIR MH_SRC_DIR R011_GLB
"""
import bpy, bmesh, math, os, sys, json, time
from mathutils import Vector, Matrix

OUT, SRC, R011 = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(OUT, exist_ok=True)
T = {"recipe": "CLAUDE-HEAD-R002", "provenance_class": "G1", "source": "MakeHuman base.obj + high-poly eye (CC0 1.0)"}
t0 = time.time()
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene

def objs_now(): return set(bpy.data.objects)

# ---------- import base mesh split by groups
before = objs_now()
bpy.ops.wm.obj_import(filepath=f"{SRC}/base.obj", use_split_groups=True, use_split_objects=True)
imported = list(objs_now() - before)
body = next(o for o in imported if o.name.split(".")[0].endswith("body") and o.type == "MESH")
def centroid(o): return sum((o.matrix_world @ v.co for v in o.data.vertices), Vector()) / len(o.data.vertices)
eyeJ = {o.name.split(".")[0]: o for o in imported if o.name.split(".")[0] in ("helper-l-eye", "helper-r-eye")}
eye_c = [centroid(eyeJ["helper-l-eye"]), centroid(eyeJ["helper-r-eye"])]
eye_r = max(eyeJ["helper-l-eye"].dimensions) / 2 * 0.1
for o in imported:
    if o is not body: bpy.data.objects.remove(o)
# apply transforms, scale decimetres -> metres
bpy.context.view_layer.objects.active = body; body.select_set(True)
bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
S = 0.1
body.data.transform(Matrix.Scale(S, 4)); eye_c = [c * S for c in eye_c]
body.name = "CLAUDE_HEAD_R002_skin"

# ---------- head + neck extraction
zs = [v.co.z for v in body.data.vertices]; ztop = max(zs)
eye_mid = (eye_c[0] + eye_c[1]) / 2
cut_z = eye_mid.z - 0.135                        # clean planar bust cut through the neck
bm = bmesh.new(); bm.from_mesh(body.data)
bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, cut_z), plane_no=(0, 0, 1), clear_inner=True)
bm.to_mesh(body.data); bm.free()
head_c = centroid(body)
facing = Vector((0, 1 if eye_mid.y > head_c.y else -1, 0))   # which way the face points
T["facing_y"] = facing.y; T["eye_mid"] = [round(x, 4) for x in eye_mid]
T["base_head_quads"] = len(body.data.polygons)

sub = body.modifiers.new("subd", "SUBSURF"); sub.levels = 2; sub.render_levels = 2
bpy.ops.object.modifier_apply(modifier="subd")
for p in body.data.polygons: p.use_smooth = True
T["head_tris"] = sum(len(p.vertices) - 2 for p in body.data.polygons)

# ---------- eyes: CC0 high-poly eye, separated into globes, explicit cornea shells
before = objs_now()
bpy.ops.wm.obj_import(filepath=f"{SRC}/eye.obj")
eyes = [o for o in objs_now() - before if o.type == "MESH"]
bpy.ops.object.select_all(action="DESELECT")
for o in eyes:
    o.select_set(True); bpy.context.view_layer.objects.active = o
bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
for o in eyes: o.data.transform(Matrix.Scale(S, 4))
if len(eyes) > 1: bpy.ops.object.join()
eye = bpy.context.view_layer.objects.active
bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.mesh.separate(type="LOOSE"); bpy.ops.object.mode_set(mode="OBJECT")
parts = [o for o in bpy.context.selected_objects]
T["eye_parts"] = len(parts)
globes = []
for o in parts:
    bpy.context.view_layer.objects.active = o
    bpy.ops.object.select_all(action="DESELECT"); o.select_set(True)
    bpy.ops.object.origin_set(type="ORIGIN_GEOMETRY", center="BOUNDS")
    r = max(o.dimensions) / 2
    globes.append((r, o))
cl = sorted(parts, key=lambda o: o.location.x)
half = len(cl) // 2
Lp = sum((o.location for o in cl[half:]), Vector()) / (len(cl) - half); Rp = sum((o.location for o in cl[:half]), Vector()) / half
Lt, Rt = (eye_c[0], eye_c[1]) if eye_c[0].x > eye_c[1].x else (eye_c[1], eye_c[0])
k = (Lt - Rt).length / max((Lp - Rp).length, 1e-6); mid_s = (Lp + Rp) / 2; mid_t = (Lt + Rt) / 2
for o in parts:
    o.location = mid_t + (o.location - mid_s) * k; o.scale = (k, k, k)
bpy.ops.object.select_all(action="DESELECT")
for o in parts: o.select_set(True)
bpy.context.view_layer.objects.active = parts[0]
bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
globes = [(max(o.dimensions) / 2, o) for o in parts]
T["eye_fit_scale"] = round(k, 4)
globes.sort(key=lambda x: -x[0])
# keep the two largest shells (left/right globes); smaller shells kept as-is (lens/cornea bits if any)
for i, (r, o) in enumerate(globes):
    o.name = f"CLAUDE_HEAD_R002_eye_{i}"
    for p in o.data.polygons: p.use_smooth = True
T["eye_radius_m"] = round(globes[0][0], 4)

def eye_material(f):
    m = bpy.data.materials.new("M_eye"); m.use_nodes = True; nt = m.node_tree; N, L = nt.nodes, nt.links
    b = N["Principled BSDF"]
    tc = N.new("ShaderNodeTexCoord"); nrm = N.new("ShaderNodeVectorMath"); nrm.operation = "NORMALIZE"
    L.new(tc.outputs["Object"], nrm.inputs[0])
    dot = N.new("ShaderNodeVectorMath"); dot.operation = "DOT_PRODUCT"; dot.inputs[1].default_value = tuple(f)
    L.new(nrm.outputs["Vector"], dot.inputs[0])
    ramp = N.new("ShaderNodeValToRGB"); L.new(dot.outputs["Value"], ramp.inputs["Fac"])
    e = ramp.color_ramp.elements
    e[0].position, e[0].color = 0.905, (0.78, 0.72, 0.68, 1)        # sclera
    e[1].position, e[1].color = 0.993, (0.004, 0.003, 0.003, 1)     # pupil
    a = e.new(0.925); a.color = (0.10, 0.065, 0.035, 1)            # limbal ring
    b2 = e.new(0.935); b2.color = (0.30, 0.20, 0.09, 1)             # iris outer
    c = e.new(0.982); c.color = (0.42, 0.33, 0.16, 1)               # iris inner
    d = e.new(0.989); d.color = (0.012, 0.010, 0.008, 1)            # pupil edge
    ramp.color_ramp.interpolation = "EASE"
    nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 900; L.new(tc.outputs["Object"], nz.inputs["Vector"])
    mix = N.new("ShaderNodeVectorMath"); mix.operation = "MULTIPLY"
    rng = N.new("ShaderNodeMapRange"); rng.inputs["To Min"].default_value = 0.75; L.new(nz.outputs["Fac"], rng.inputs["Value"])
    L.new(ramp.outputs["Color"], mix.inputs[0]); L.new(rng.outputs["Result"], mix.inputs[1])
    L.new(mix.outputs["Vector"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = 0.35
    return m

def cornea_material():
    m = bpy.data.materials.new("M_cornea"); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (1, 1, 1, 1); b.inputs["Roughness"].default_value = 0.0
    b.inputs["Transmission Weight"].default_value = 1.0; b.inputs["IOR"].default_value = 1.376
    return m

em, cm = eye_material(facing), cornea_material()
corneas = []
per_side = len(globes) >= 4
for r, o in (globes[2:4] if per_side else globes[:2]):
    o.data.materials.clear(); o.data.materials.append(em)
for r, o in (globes[:2] if per_side else []):
    o.data.materials.clear(); o.data.materials.append(cm); corneas.append(o)
for r, o in ([] if per_side else globes[:2]):
    cor = o.copy(); cor.data = o.data.copy(); cor.name = o.name + "_cornea"; sc.collection.objects.link(cor)
    cor.scale = (1.035, 1.035, 1.035); cor.data.materials.clear(); cor.data.materials.append(cm)
    corneas.append(cor)

# ---------- skin: SSS + pore-scale micro relief + mid-frequency colour variation
def skin_material():
    m = bpy.data.materials.new("M_skin"); m.use_nodes = True; nt = m.node_tree; N, L = nt.nodes, nt.links
    b = N["Principled BSDF"]; tc = N.new("ShaderNodeTexCoord")
    col = N.new("ShaderNodeTexNoise"); col.inputs["Scale"].default_value = 18; col.inputs["Detail"].default_value = 4
    L.new(tc.outputs["Object"], col.inputs["Vector"])
    ramp = N.new("ShaderNodeValToRGB"); L.new(col.outputs["Fac"], ramp.inputs["Fac"])
    ramp.color_ramp.elements[0].color = (0.46, 0.25, 0.18, 1); ramp.color_ramp.elements[1].color = (0.56, 0.34, 0.25, 1)
    ramp.color_ramp.elements[0].position, ramp.color_ramp.elements[1].position = 0.35, 0.7
    L.new(ramp.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Subsurface Weight"].default_value = 1.0
    b.inputs["Subsurface Radius"].default_value = (1.0, 0.37, 0.18)
    b.inputs["Subsurface Scale"].default_value = 0.008
    pores = N.new("ShaderNodeTexVoronoi"); pores.inputs["Scale"].default_value = 2600; L.new(tc.outputs["Object"], pores.inputs["Vector"])
    fine = N.new("ShaderNodeTexNoise"); fine.inputs["Scale"].default_value = 700; fine.inputs["Detail"].default_value = 6
    L.new(tc.outputs["Object"], fine.inputs["Vector"])
    add = N.new("ShaderNodeMath"); add.operation = "ADD"
    L.new(pores.outputs["Distance"], add.inputs[0]); L.new(fine.outputs["Fac"], add.inputs[1])
    bump = N.new("ShaderNodeBump"); bump.inputs["Strength"].default_value = 0.22; bump.inputs["Distance"].default_value = 0.00025
    L.new(add.outputs["Value"], bump.inputs["Height"]); L.new(bump.outputs["Normal"], b.inputs["Normal"])
    rough = N.new("ShaderNodeMapRange"); rough.inputs["To Min"].default_value = 0.38; rough.inputs["To Max"].default_value = 0.55
    L.new(fine.outputs["Fac"], rough.inputs["Value"]); L.new(rough.outputs["Result"], b.inputs["Roughness"])
    b.inputs["Specular IOR Level"].default_value = 0.45
    return m

def clay(name, rgb):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = (*rgb, 1); b.inputs["Roughness"].default_value = 0.7
    return m
skin = skin_material(); CLAY = clay("M_clay", (0.24, 0.21, 0.15))
body.data.materials.clear(); body.data.materials.append(skin)

# ---------- V2: bake procedural skin + iris into browser-native PBR textures
sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"
T["skin_uv_layers"] = len(body.data.uv_layers)
def bake_to(obj, mat, typ, name, size, cs, samples=4, pf=None):
    nt = mat.node_tree; img = bpy.data.images.new(name, size, size); img.colorspace_settings.name = cs
    node = nt.nodes.new("ShaderNodeTexImage"); node.image = img; nt.nodes.active = node
    bpy.ops.object.select_all(action="DESELECT"); obj.select_set(True); bpy.context.view_layer.objects.active = obj
    sc.cycles.samples = samples; kw = dict(type=typ, margin=8)
    if pf: kw["pass_filter"] = pf
    t = time.time(); bpy.ops.object.bake(**kw); T[f"bake_{name}_s"] = round(time.time() - t, 1)
    nt.nodes.remove(node); img.filepath_raw = f"{OUT}/{name}.png"; img.file_format = "PNG"; img.save(); return img
sk_col = bake_to(body, skin, "DIFFUSE", "skin_basecolor", 2048, "sRGB", pf={"COLOR"})
sk_nrm = bake_to(body, skin, "NORMAL", "skin_normal", 2048, "Non-Color", samples=8)
sk_rgh = bake_to(body, skin, "ROUGHNESS", "skin_roughness", 1024, "Non-Color")
def pbr(name, col, nrm=None, rgh=None, rough_val=0.4):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; N, L = nt.nodes, nt.links; b = N["Principled BSDF"]
    t1 = N.new("ShaderNodeTexImage"); t1.image = col; L.new(t1.outputs["Color"], b.inputs["Base Color"])
    if rgh:
        t2 = N.new("ShaderNodeTexImage"); t2.image = rgh; L.new(t2.outputs["Color"], b.inputs["Roughness"])
    else: b.inputs["Roughness"].default_value = rough_val
    if nrm:
        t3 = N.new("ShaderNodeTexImage"); t3.image = nrm; nm = N.new("ShaderNodeNormalMap"); L.new(t3.outputs["Color"], nm.inputs["Color"]); L.new(nm.outputs["Normal"], b.inputs["Normal"])
    b.inputs["Metallic"].default_value = 0.0
    return m
skin_b = pbr("M_skin_baked", sk_col, sk_nrm, sk_rgh)
eye_objs = [g for _, g in globes if g not in corneas]
for o in eye_objs:
    if not o.data.uv_layers:
        bpy.ops.object.select_all(action="DESELECT"); o.select_set(True); bpy.context.view_layer.objects.active = o
        bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.uv.smart_project(island_margin=0.01); bpy.ops.object.mode_set(mode="OBJECT")
T["eye_uv_layers"] = [len(o.data.uv_layers) for o in eye_objs]
eye_imgs = [bake_to(o, em, "DIFFUSE", f"eye{i}_basecolor", 1024, "sRGB", pf={"COLOR"}) for i, o in enumerate(eye_objs)]
for i, o in enumerate(eye_objs):
    o.data.materials.clear(); o.data.materials.append(pbr(f"M_eye_baked_{i}", eye_imgs[i], rough_val=0.3))
body.data.materials.clear(); body.data.materials.append(skin_b)

# ---------- export GLB (baked PBR travels with the GLB)
bpy.ops.object.select_all(action="DESELECT")
for o in [body] + [g for _, g in globes] + [c for c in corneas if c.name not in [g.name for _, g in globes]]: o.select_set(True)
glb = f"{OUT}/CLAUDE-HEAD-R002.glb"
bpy.ops.export_scene.gltf(filepath=glb, export_format="GLB", use_selection=True, export_yup=True, export_image_format="JPEG", export_jpeg_quality=90)
T["glb_bytes"] = os.path.getsize(glb)

# ---------- render rig (Dot-matched clay layout: light background, front / 45 / profile)
sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"
try: sc.cycles.use_denoising = True
except Exception: pass
w = bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True
bg = w.node_tree.nodes["Background"]; bg.inputs["Color"].default_value = (0.60, 0.66, 0.64, 1); bg.inputs["Strength"].default_value = 0.35
try: sc.view_settings.view_transform = "AgX"
except Exception: pass
tgt = bpy.data.objects.new("tgt", None); sc.collection.objects.link(tgt)
rig = []
def frame_on(objs):
    pts = [o.matrix_world @ Vector(c) for o in objs for c in o.bound_box]
    lo = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)))
    hi = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
    return (lo + hi) / 2, max(hi - lo)
def shot(path, objs, yaw_deg, res, samples, size_hint=None):
    for o in rig: bpy.data.objects.remove(o)
    rig.clear()
    c, s = frame_on(objs); s = size_hint or s; tgt.location = c
    a = math.radians(yaw_deg); d = Vector((math.sin(a), facing.y * math.cos(a), 0.08)).normalized()
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); cam.data.lens = 85
    cam.location = c + d * s * 3.6
    k = cam.constraints.new("TRACK_TO"); k.target = tgt; k.track_axis = "TRACK_NEGATIVE_Z"; k.up_axis = "UP_Y"
    sc.camera = cam; rig.append(cam)
    side = d.cross(Vector((0, 0, 1))).normalized()
    for nm, off, pw, sz, col in (("key", d * 0.6 - side * 0.8 + Vector((0, 0, 0.7)), 55, 1.2, (1, 0.95, 0.9)),
                                 ("fill", d * 0.8 + side * 0.7, 14, 2.0, (0.9, 0.95, 1)),
                                 ("rim", -d + side * 0.3 + Vector((0, 0, 0.5)), 40, 0.8, (1, 1, 1))):
        Lt = bpy.data.lights.new(nm, "AREA"); Lt.energy = pw * (s / 0.3) ** 2; Lt.size = sz * s; Lt.color = col
        lo = bpy.data.objects.new(nm, Lt); sc.collection.objects.link(lo); lo.location = c + off.normalized() * s * 3
        kk = lo.constraints.new("TRACK_TO"); kk.target = tgt; kk.track_axis = "TRACK_NEGATIVE_Z"; kk.up_axis = "UP_Y"; rig.append(lo)
    sc.cycles.samples = samples; sc.render.resolution_x = sc.render.resolution_y = res
    sc.render.filepath = path; t = time.time(); bpy.ops.render.render(write_still=True); return round(time.time() - t, 1)

mine = [body] + [g for _, g in globes if g not in corneas]
views = (("front", 0), ("angle", 45), ("profile", 90))
# H-R001 material
for nm, yaw in views:
    T[f"mat_{nm}_s"] = shot(f"{OUT}/H002_mat_{nm}.png", [body], yaw, 560, 64)
# H-R001 clay (corneas hidden, eyes clay)
for o in corneas: o.hide_render = True
saved = {o: list(o.data.materials) for o in mine}
for o in mine: o.data.materials.clear(); o.data.materials.append(CLAY)
for nm, yaw in views:
    T[f"clay_{nm}_s"] = shot(f"{OUT}/H002_clay_{nm}.png", [body], yaw, 440, 24)
for o in mine: o.hide_render = True
# R011 clay, same rig
before = objs_now(); bpy.ops.import_scene.gltf(filepath=R011)
r11 = [o for o in objs_now() - before if o.type == "MESH"]
for o in r11:
    o.data.materials.clear(); o.data.materials.append(CLAY)
facing_saved = facing.copy()
c11 = sum((centroid(o) for o in r11), Vector()) / len(r11)
# R011 faces -Y or +Y: detect by nose extreme
ys = [ (o.matrix_world @ v.co).y for o in r11 for v in o.data.vertices ]
facing = Vector((0, -1 if abs(min(ys) - c11.y) > abs(max(ys) - c11.y) else 1, 0))
T["r011_facing_y"] = facing.y
for nm, yaw in views:
    T[f"r011_{nm}_s"] = shot(f"{OUT}/R011_clay_{nm}.png", r11, yaw, 440, 24)
T["total_s"] = round(time.time() - t0, 1)
json.dump(T, open(f"{OUT}/CLAUDE-HEAD-R002-run.json", "w"), indent=1)
print("H002", json.dumps(T))
