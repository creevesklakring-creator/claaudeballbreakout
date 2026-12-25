"""HOT POTATO 3D (Blender test, Dec 24). Same physics as newpage/hot_potato.py (same seed = same game), drawn in Blender Cycles:
tilted camera over a glossy arena, face pucks, glowing holder, a real bomb with a lit fuse, explosions with light flash and debris.
Usage (repo root): python3 newpage/blender/hp3d.py config.json out.mp4 [W H samples]   then HUD is drawn over each frame with cairo."""
import sys, os, math, json, subprocess, numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.join(ROOT, "newpage")); os.chdir(ROOT)
import bpy, bmesh, cairo
import hot_potato as HP, kit, ppc
from PIL import Image
cfg = json.load(open(sys.argv[1])); OUT = sys.argv[2]
RW, RH, SAMP = (int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (720, 1280, 16)
FPS = 30; W, H = 1080, 1920
# ---------- physics (identical to the 2D version)
for s in range(cfg.get("seed", 1), cfg.get("seed", 1) + 400):
    F, ev, win, FU = HP.sim(cfg, s)
    if 68 <= len(F) / FPS <= 84 and sum(1 for e in ev if e[1] == "pass") >= 5 * len(cfg["players"]): break
pl = cfg["players"]; N = len(pl); R = F[0][5]; K = 0.01   # 1 px = 1 cm
w2 = lambda x, y: ((x - HP.CX) * K, -(y - HP.CY) * K)
LIMIT = int(os.environ.get("LIMIT", 10 ** 9)); STEP = int(os.environ.get("STEP", 2)); OUTRO = 4 * FPS
print("seed", s, "winner", pl[win]["name"], "frames", len(F), flush=True)
# ---------- scene
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = SAMP; sc.cycles.use_denoising = True
try: sc.cycles.denoiser = "OPENIMAGEDENOISE"
except Exception: pass
sc.cycles.max_bounces = 2; sc.render.use_persistent_data = True; sc.render.resolution_x, sc.render.resolution_y = RW, RH; sc.render.image_settings.file_format = "PNG"
sc.render.film_transparent = False; sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Punchy" if "AgX - Punchy" in [i.name for i in bpy.types.ColorManagedViewSettings.bl_rna.properties["look"].enum_items] else "None"
wd = bpy.data.worlds.new("w"); sc.world = wd; wd.use_nodes = True; wd.node_tree.nodes["Background"].inputs[0].default_value = (0.012, 0.006, 0.03, 1); wd.node_tree.nodes["Background"].inputs[1].default_value = 1
def mat(name, col, rough=.35, metal=0., emit=None, es=0.):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*col, 1); b.inputs["Roughness"].default_value = rough; b.inputs["Metallic"].default_value = metal
    if emit: b.inputs["Emission Color"].default_value = (*emit, 1); b.inputs["Emission Strength"].default_value = es
    return m
def lin(h): return tuple((int(h.lstrip('#')[i:i + 2], 16) / 255) ** 2.2 for i in (0, 2, 4))
def obj(name, me, m=None):
    o = bpy.data.objects.new(name, me); sc.collection.objects.link(o)
    if m: o.data.materials.append(m)
    return o
def disc(name, r, z, img=None, col=(1, 1, 1), seg=96):
    me = bpy.data.meshes.new(name); bm = bmesh.new(); uv = bm.loops.layers.uv.new()
    vs = [bm.verts.new((r * math.cos(2 * math.pi * i / seg), r * math.sin(2 * math.pi * i / seg), z)) for i in range(seg)]; f = bm.faces.new(vs)
    for l in f.loops: l[uv].uv = (l.vert.co.x / r * .5 + .5, l.vert.co.y / r * .5 + .5)
    bm.to_mesh(me); bm.free()
    m = bpy.data.materials.new(name + "m"); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value = .45
    if img:
        t = nt.nodes.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(img); nt.links.new(t.outputs[0], b.inputs["Base Color"])
    else: b.inputs["Base Color"].default_value = (*col, 1)
    return obj(name, me, m)
# arena
RA = HP.RA * K
bpy.ops.mesh.primitive_cylinder_add(vertices=160, radius=RA, depth=.3, location=(0, 0, -.15)); fl = bpy.context.object; fl.data.materials.append(mat("floor", (.05, .025, .11), .22, .2))
bpy.ops.mesh.primitive_torus_add(major_radius=RA + .12, minor_radius=.09, major_segments=160, location=(0, 0, .05)); rim = bpy.context.object; rim.data.materials.append(mat("rim", (.1, .8, 1), .2, 0, (.24, .91, 1), 6))
for k in range(1, 4):
    bpy.ops.mesh.primitive_torus_add(major_radius=RA * k / 4, minor_radius=.012, major_segments=128, location=(0, 0, .005)); bpy.context.object.data.materials.append(mat(f"ring{k}", (.3, .1, .5), .5, 0, (.55, .2, 1), .6))
bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 0, -.31)); bpy.context.object.data.materials.append(mat("ground", (.01, .005, .02), .8))
# lights
bpy.ops.object.light_add(type="AREA", location=(0, -3, 9)); L = bpy.context.object; L.data.energy = 900; L.data.size = 6; L.rotation_euler = (math.radians(18), 0, 0)
bpy.ops.object.light_add(type="AREA", location=(0, 7, 3)); L2 = bpy.context.object; L2.data.energy = 250; L2.data.size = 8; L2.rotation_euler = (math.radians(-70), 0, 0); L2.data.color = (.7, .4, 1)
# camera: tilted, arena fills the middle of the 9:16 frame
bpy.ops.object.camera_add(location=(0, -10.6, 12.2)); cam = bpy.context.object; cam.rotation_euler = (math.radians(40.5), 0, 0); cam.data.lens = 42; sc.camera = cam
cam.location = (0, -10.6, 12.2)
# pucks
PH = R * K * .38
pucks = []
os.makedirs("out/hp3d", exist_ok=True)
for i, q in enumerate(pl):
    face = f"out/hp3d/face{i}.png"; ppc.make_ball(q, 300).save(face)
    bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=R * K * .99, depth=PH, location=(0, 0, PH / 2)); body = bpy.context.object
    body.data.materials.append(mat(f"side{i}", lin(q["color"]), .25, .6))
    top = disc(f"top{i}", R * K, PH + .002, face); top.parent = body; top.location = (0, 0, PH / 2 + .002)
    pucks.append(body)
# holder light + bomb
bpy.ops.object.light_add(type="POINT", location=(0, 0, 1.2)); HL = bpy.context.object; HL.data.color = (1, .45, .1); HL.data.shadow_soft_size = .4
bpy.ops.mesh.primitive_uv_sphere_add(radius=.34, segments=48, ring_count=24); bomb = bpy.context.object; bomb.data.materials.append(mat("bomb", (.02, .02, .025), .15, .7)); bpy.ops.object.shade_smooth()
bpy.ops.mesh.primitive_cylinder_add(radius=.07, depth=.12); cap = bpy.context.object; cap.data.materials.append(mat("cap", (.5, .5, .55), .3, 1)); cap.parent = bomb; cap.location = (0, 0, .37)
bpy.ops.mesh.primitive_uv_sphere_add(radius=.07); spark = bpy.context.object; spark.data.materials.append(mat("spark", (1, .8, .3), .5, 0, (1, .7, .2), 40)); spark.parent = bomb; spark.location = (.06, 0, .5)
bpy.ops.object.light_add(type="POINT"); SL = bpy.context.object; SL.parent = bomb; SL.location = (.06, 0, .55); SL.data.color = (1, .7, .3); SL.data.energy = 25; SL.data.shadow_soft_size = .05
# explosion pieces
bpy.ops.mesh.primitive_uv_sphere_add(radius=1, segments=32, ring_count=16); fire = bpy.context.object; fm = mat("fire", (1, .5, .1), .5, 0, (1, .45, .08), 30); fire.data.materials.append(fm); fire.hide_render = True
bpy.ops.object.light_add(type="POINT"); BL = bpy.context.object; BL.data.color = (1, .6, .25); BL.data.energy = 0; BL.data.shadow_soft_size = 1
NDEB = 36; debris = []
for j in range(NDEB):
    bpy.ops.mesh.primitive_cube_add(size=.12); d = bpy.context.object; d.hide_render = True; debris.append(d)
dmats = [mat(f"deb{i}", lin(q["color"]), .3, .3, lin(q["color"]), 3) for i, q in enumerate(pl)]
booms = [e for e in ev if e[1] == "boom"]; rng = np.random.default_rng(3)
dstate = {}
for b in booms:
    x, y = w2(*b[3]); dv = rng.normal(size=(NDEB, 3)); dv[:, 2] = np.abs(dv[:, 2]) * 1.4 + .6; dv *= .17
    dstate[b[0]] = (np.array([x, y, PH]), dv, b[2], rng.uniform(0, 6, (NDEB, 3)))
# ---------- render loop
tmp = "out/hp3d/f.png"; snd = []
for e in ev:
    tt = e[0] / FPS
    if e[1] == "wall": snd.append((tt, "tock", .12))
    if e[1] == "hit": snd.append((tt, "pop", .25))
    if e[1] in ("pass", "grab"): snd.append((tt, "fwip", .8))
    if e[1] == "boom": snd += [(tt, "crack", 1.3), (tt, "boom", 1.1), (tt + .08, "wil", .55)]
snd += [(len(F) / FPS, "good", 1), (len(F) / FPS, "big", .9)]
mini = [HP.surf(ppc.make_ball(q, 36)) for q in pl]
v = kit.Vid(OUT); TOT = min(len(F) + OUTRO, LIMIT)
import time; t0 = time.time()
for f in range(TOT):
    P, al, hold, tl, bp, _ = F[min(f, len(F) - 1)]; done = f >= len(F)
    for i, pk in enumerate(pucks):
        x, y = w2(*P[i]); vis = bool(al[i]) and not done
        if done and i == win:
            u = min(1, (f - len(F)) / 20); vis = True; x, y = w2(HP.CX, HP.CY); s_ = 1 + 1.6 * u
            pk.location = (x, y, PH / 2 + 1.2 * u); pk.scale = (s_, s_, s_); pk.rotation_euler = (math.radians(35) * u, 0, 0)
        else: pk.location = (x, y, PH / 2); pk.scale = (1, 1, 1); pk.rotation_euler = (0, 0, 0)
        pk.hide_render = not vis
        for c in pk.children: c.hide_render = not vis
    danger = hold >= 0 and tl < 3 and not done
    if hold >= 0 and not done:
        x, y = w2(*P[hold]); bomb.location = (x + R * K * .55, y + R * K * .55, PH + .36); HL.location = (x, y, 1.3)
        HL.data.energy = 220 + (260 * (.5 + .5 * math.sin(f * .9)) if danger else 80 * math.sin(f * .3))
    elif not done:
        x, y = w2(*bp); bomb.location = (x, y, .34); HL.data.energy = 0
    bomb.hide_render = done
    for c in bomb.children: c.hide_render = done
    spark.scale = [1 + .4 * math.sin(f * 1.7)] * 3
    # explosions
    fire.hide_render = True; BL.data.energy = 0
    for d in debris: d.hide_render = True
    for fb, (c0, dv, who, rot) in dstate.items():
        k = f - fb
        if 0 <= k < 14:
            u = k / 14; fire.hide_render = False; fire.location = c0; fire.scale = [.3 + 2.6 * u] * 3
            fm.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 40 * (1 - u) ** 2 + .5
            BL.location = c0 + (0, 0, 1); BL.data.energy = 4000 * (1 - u) ** 2
        if 0 <= k < 40:
            pos = c0 + dv * k + np.array([0, 0, -.0045]) * k * k
            for j, d in enumerate(debris):
                d.hide_render = False; d.location = (pos[j][0], pos[j][1], max(.06, pos[j][2])); d.rotation_euler = rot[j] + k * .3
                if d.data.materials: d.data.materials[0] = dmats[who]
                else: d.data.materials.append(dmats[who])
    if f % STEP == 0 or f == 0:
        sc.render.filepath = tmp; bpy.ops.render.render(write_still=True)
        base = Image.open(tmp).convert("RGBA").resize((W, H), Image.BICUBIC)
    im = base
    a = np.array(im).astype(np.uint16); al_ = a[..., 3:]; buf = np.concatenate([a[..., 2::-1] * al_ // 255, al_], 2).astype(np.uint8).copy(order="C")
    sf = cairo.ImageSurface.create_for_data(buf, cairo.FORMAT_ARGB32, W, H); c = cairo.Context(sf)
    g = cairo.LinearGradient(0, 0, 0, 560); g.add_color_stop_rgba(0, .03, .015, .07, .96); g.add_color_stop_rgba(1, .03, .015, .07, 0); c.set_source(g); c.rectangle(0, 0, W, 560); c.fill()
    kit.text(c, W / 2, 215, cfg["title"], 66, (1, .31, .85), maxw=900, font="Anton", stroke=5)
    kit.text(c, W / 2, 285, "TOUCH SOMEONE = THE BOMB JUMPS TO THEM  |  HOLD IT AT 0 = OUT", 30, (.92, .92, 1), maxw=900, font="Anton")
    gap = min(116, 920 / N)
    for i in range(N):
        x = W / 2 + (i - (N - 1) / 2) * gap; c.set_source_surface(mini[i], x - 36, 330); c.paint_with_alpha(1 if al[i] else .22)
        if not al[i]: c.set_source_rgb(1, .25, .3); c.set_line_width(7); c.move_to(x - 26, 340); c.line_to(x + 26, 392); c.stroke(); c.move_to(x + 26, 340); c.line_to(x - 26, 392); c.stroke()
    if done: kit.text(c, W / 2, 470, pl[win]["win_text"], 92, (1, .31, .85), maxw=920, font="Anton", stroke=8); kit.text(c, W / 2, 1700, cfg.get("end_line", "WHO SHOULD BE NEXT? COMMENT IT"), 46, (.24, .91, 1), maxw=900, font="Anton", stroke=5)
    elif hold >= 0: kit.text(c, W / 2, 470, f"{tl:0.1f}", 96, (1, .25, .3) if danger else (1, 1, 1), font="Anton", stroke=7)
    else: kit.text(c, W / 2, 470, "NEW BOMB!", 74, (1, .7, .2), font="Anton", stroke=7)
    v.add(sf)
    if f % 30 == 0: print(f, TOT, round((time.time() - t0) / (f + 1), 2), "s/frame", flush=True)
v.close(snd)
