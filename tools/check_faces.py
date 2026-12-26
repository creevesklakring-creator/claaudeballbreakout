"""Face check for every ball before rendering (Carter, Dec 26: off-center Netanyahu and Gordon Ramsay faces).
python3 tools/check_faces.py                 -> checks every face/player PNG in library/ the way the renderers crop it
python3 tools/check_faces.py cfg1.json ...   -> checks only the balls in these configs (run this before every render)
Writes /tmp/claude-0/faces/check_sheet.png (look at it) and exits 1 if any face is off-center, too small or cut off.
"""
import sys, os, json, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT)
sys.path.insert(0, ROOT); sys.path.insert(0, os.path.join(ROOT, "newpage")); sys.argv = sys.argv[:1] + [a for a in sys.argv[1:]]
import facecrop as fc, render_duel as rd
from PIL import Image, ImageDraw

def crop_like_renderer(spec):
    if spec.get("kind") == "player": return rd.head_crop(spec["img"])
    sq = fc.face_square(spec["img"])
    if sq is not None: return sq
    im = Image.open(spec["img"]).convert("RGBA")
    if "/pop/" in spec["img"]: return im
    if im.getchannel("A").getextrema()[0] > 200:
        s = min(im.size); return im.crop(((im.width - s) // 2, (im.height - s) // 2, (im.width + s) // 2, (im.height + s) // 2))
    return rd.head_crop(spec["img"])

def specs_from(paths):
    out = []
    for p in paths:
        c = json.load(open(p))
        for k in ("left", "right"):
            if k in c: out.append(c[k])
        for k in ("players", "teams"): out += c.get(k, [])
    return [s for s in out if s.get("kind") in ("face", "player") and s.get("img")]

if __name__ == "__main__":
    args = sys.argv[1:]
    if args: specs = specs_from(args)
    else:
        specs = [{"kind": "face", "img": f} for f in sorted(glob.glob("library/pop/*.png") + glob.glob("library/people/*.png"))]
        specs += [{"kind": "player", "img": f} for f in sorted(glob.glob("library/*/players/*.png"))]
    bad, tiles = [], []
    for s in specs:
        try: im = crop_like_renderer(s)
        except Exception as e: bad.append((s["img"], f"crop failed: {e}")); continue
        p = fc.check(im)
        if p: bad.append((s["img"], p))
        t = Image.new("RGB", (130, 150), (40, 20, 70)); m = Image.new("L", (120, 120), 0); ImageDraw.Draw(m).ellipse((0, 0, 119, 119), fill=255)
        t.paste(im.convert("RGB").resize((120, 120)), (5, 5), m); ImageDraw.Draw(t).text((3, 132), os.path.basename(s["img"])[:20], fill=(255, 90, 90) if p else (255, 255, 255)); tiles.append(t)
    os.makedirs("/tmp/claude-0/faces", exist_ok=True)
    if tiles:
        cols = 12; S = Image.new("RGB", (cols * 130, ((len(tiles) + cols - 1) // cols) * 150))
        for i, t in enumerate(tiles): S.paste(t, ((i % cols) * 130, (i // cols) * 150))
        S.save("/tmp/claude-0/faces/check_sheet.png")
    for b in bad: print("FACE PROBLEM:", b[0], "->", b[1])
    print(f"checked {len(specs)} balls, {len(bad)} problems; sheet: /tmp/claude-0/faces/check_sheet.png")
    sys.exit(1 if bad else 0)
