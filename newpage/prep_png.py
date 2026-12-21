"""Prep Carter's pop culture PNGs for Physics Pop Clash balls (Carter, Dec 21: "make the background transparent and zoom in on the face").
python3 newpage/prep_png.py SRC NAME [--logo]   ->  library/pop/NAME.png (square, transparent)
- Removes any background (white, black, or a fake checkerboard baked into a JPG) with rembg (pip install rembg onnxruntime opencv-python-headless).
- People/characters: finds the face (OpenCV) and crops square, zoomed on the face with a little hair and neck.
- --logo (crests, logos): no face crop, just trims and pads to a square.
Always LOOK at the result (python3 newpage/prep_png.py --sheet) before using it; if the face crop is wrong, pass --box x,y,size (pixels in the source).
"""
import sys, os, numpy as np
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT = os.path.join(ROOT, "library", "pop")

def cutout(src):
    from rembg import remove, new_session
    im = Image.open(src).convert("RGBA")
    if max(im.size) > 1600: im.thumbnail((1600, 1600), Image.LANCZOS)
    return remove(im, session=new_session("isnet-general-use" if os.environ.get("ISNET") else "u2net"), post_process_mask=True)

def face_box(im):
    """largest face found in the top half of the subject (so a fist or a shirt print is never picked)"""
    import cv2
    g = cv2.cvtColor(np.array(im.convert("RGB")), cv2.COLOR_RGB2GRAY); al = np.array(im)[..., 3]
    ys = np.where((al > 30).any(1))[0]; top, bot = ys[0], ys[-1]; lim = top + .55 * (bot - top)
    cand = []
    for casc in ("haarcascade_frontalface_default.xml", "haarcascade_frontalface_alt2.xml", "haarcascade_profileface.xml"):
        for r in cv2.CascadeClassifier(os.path.join(os.path.dirname(os.path.abspath(__file__)), "haar", casc)).detectMultiScale(g, 1.08, 6, minSize=(max(24, min(g.shape) // 12),) * 2):
            if r[1] + r[3] / 2 < lim: cand.append(r)
        if cand: break
    return max(cand, key=lambda r: r[2] * r[3]) if cand else None

def prep(src, name, logo=False, box=None):
    im = cutout(src); a = np.array(im)[..., 3]
    ys, xs = np.where(a > 30)
    if logo or (box is None and face_box(im) is None):
        im = im.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)); s = int(max(im.size) * 1.04)
        sq = Image.new("RGBA", (s, s), (0, 0, 0, 0)); sq.paste(im, ((s - im.width) // 2, (s - im.height) // 2)); kind = "logo"
    else:
        if box: cx, cy, s = box
        else:
            x, y, w, h = face_box(im); cx, cy, s = x + w / 2, y + h * .55, w * 1.6   # tight on the face (Carter, Dec 21)
        sq = Image.new("RGBA", (int(s), int(s)), (0, 0, 0, 0))
        sq.paste(im, (int(s / 2 - cx), int(s / 2 - cy))); kind = "face"
    os.makedirs(OUT, exist_ok=True); sq.resize((600, 600), Image.LANCZOS).save(f"{OUT}/{name}.png")
    print(name, kind)

def sheet(out="/tmp/pop_sheet.png"):
    fs = sorted(f for f in os.listdir(OUT) if f.endswith(".png")); n = len(fs); w = Image.new("RGBA", (220 * min(n, 8), 240 * ((n + 7) // 8)), (24, 14, 44, 255))
    for i, f in enumerate(fs): w.alpha_composite(Image.open(f"{OUT}/{f}").resize((200, 200)), (220 * (i % 8) + 10, 240 * (i // 8) + 10))
    w.save(out); print(out)

if __name__ == "__main__":
    if sys.argv[1] == "--sheet": sheet(*sys.argv[2:3])
    else:
        bx = next((tuple(map(float, a.split("=")[1].split(","))) for a in sys.argv if a.startswith("--box=")), None)
        prep(sys.argv[1], sys.argv[2], "--logo" in sys.argv, bx)
