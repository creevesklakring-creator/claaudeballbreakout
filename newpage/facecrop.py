"""Face-centered square crops for every face ball (Carter, Dec 26: "look how terribly centered this face is").

Why: library/pop PNGs were prepped by prep_png.py (face centered), but everything else (library/people, Downloads photos,
SBB player cutouts) used a plain center square or a silhouette guess. A tall photo (Netanyahu 979x1227, face at 34% height)
came out with the face high and a suit filling the ball; Gordon Ramsay's photo (face at 65% height) lost his forehead.

face_square(path, zoom) finds the face with OpenCV and returns a square RGBA crop where the face is centered horizontally,
its center sits at 47% of the height, and the face box is `zoom` of the crop width (0.62 = tight, like prep_png;
0.50 = whole head and a bit of jersey, like the SBB player balls). Returns None if no face is found (cartoons, masks,
logos), and the caller falls back to its old crop. Results are cached in library/face_boxes.json.
check(path) is used by tools/check_faces.py and the renderers to warn about any ball whose face is off-center.
"""
import os, json, numpy as np
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HAAR = os.path.join(ROOT, "newpage", "haar")
CACHE = os.path.join(ROOT, "library", "face_boxes.json")
_cache = None

def _load():
    global _cache
    if _cache is None:
        try: _cache = json.load(open(CACHE))
        except Exception: _cache = {}
    return _cache

def face_box(im):
    """largest frontal face in the upper 60% of the subject, as (x, y, w, h) in pixels, or None"""
    import cv2
    bg = Image.new("RGBA", im.size, (128, 128, 128, 255)); bg.alpha_composite(im)
    g = cv2.cvtColor(np.array(bg.convert("RGB")), cv2.COLOR_RGB2GRAY)
    al = np.array(im)[..., 3]; ys = np.where((al > 30).any(1))[0]
    top, bot = (ys[0], ys[-1]) if len(ys) else (0, im.height)
    lim = top + .6 * (bot - top) if al.min() < 200 else im.height   # cutouts: ignore 'faces' low on the body; solid photos: anywhere
    for casc in ("haarcascade_frontalface_default.xml", "haarcascade_frontalface_alt2.xml"):
        c = cv2.CascadeClassifier(os.path.join(HAAR, casc))
        cand = [r for r in c.detectMultiScale(g, 1.08, 7, minSize=(max(30, int(min(g.shape) * .25)),) * 2) if r[1] + r[3] / 2 < lim]
        if cand: return tuple(int(v) for v in max(cand, key=lambda r: r[2] * r[3]))
    return None

def box_for(path):
    c = _load(); k = os.path.relpath(os.path.abspath(path), ROOT); st = os.path.getmtime(path)
    if k in c and c[k].get("mtime") == st: return c[k].get("box")
    im = Image.open(path).convert("RGBA"); b = face_box(im)
    c[k] = {"mtime": st, "box": list(b) if b else None, "size": list(im.size)}
    try: json.dump(c, open(CACHE, "w"), indent=0)
    except Exception: pass
    return c[k]["box"]

def face_square(path, zoom=0.62, cy_at=0.47, out=600):
    """path: a PNG path (detection cached) or a PIL image (detected fresh, used to re-center a fallback crop)"""
    if os.environ.get("NO_FACECROP"): return None
    if isinstance(path, Image.Image): im = path.convert("RGBA"); b = face_box(im)
    else: b = box_for(path); im = None
    if not b: return None
    x, y, w, h = b; im = im or Image.open(path).convert("RGBA")
    side = w / zoom; cx, cy = x + w / 2, y + h / 2
    solid = np.array(im)[..., 3].min() > 200
    if solid:   # a photo: never go past its edges (that leaves a flat band); zoom in a little instead and slide the square inside
        side = min(side, im.width, im.height)
        left = min(max(cx - side / 2, 0), im.width - side); top = min(max(cy - side * cy_at, 0), im.height - side)
    else:       # a cutout: outside the subject is transparent anyway
        left, top = cx - side / 2, cy - side * cy_at
    sq = im.crop((int(round(left)), int(round(top)), int(round(left + side)), int(round(top + side))))
    return sq.resize((out, out), Image.LANCZOS)

def check(img):
    """for a finished square crop (PIL RGBA): returns None if the face is centered, else a short problem string"""
    b = face_box(img)
    if not b: return None
    x, y, w, h = b; W = img.width
    cx, cy, fw = (x + w / 2) / W, (y + h / 2) / W, w / W
    probs = []
    if abs(cx - .5) > .09: probs.append(f"face off-center sideways ({cx:.2f})")
    if not .36 <= cy <= .6: probs.append(f"face too {'high' if cy < .36 else 'low'} ({cy:.2f})")
    if fw < .38: probs.append(f"face too small ({fw:.2f})")
    if fw > .8: probs.append(f"face too big, cut off ({fw:.2f})")
    return ", ".join(probs) or None
