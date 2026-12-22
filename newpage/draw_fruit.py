"""Original cartoon fruit balls drawn in code (Carter, Dec 21: "you can design some too"). Writes library/pop/fruit-NAME.png.
Only generic, original designs here: never a known character, mascot or logo."""
import cairo, math, os
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "library", "pop"); S = 600
def rgb(h): return tuple(int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))
def blob(c, pts, col, lw=16):
    n = len(pts); c.move_to(*[(pts[0][k] + pts[-1][k]) / 2 for k in (0, 1)])
    for i in range(n):
        p, q = pts[i], pts[(i + 1) % n]; m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2); x, y = c.get_current_point()
        c.curve_to(x + (p[0] - x) * .66, y + (p[1] - y) * .66, m[0] + (p[0] - m[0]) * .66, m[1] + (p[1] - m[1]) * .66, *m)
    c.close_path(); c.set_source_rgb(*rgb(col)); c.fill_preserve(); c.set_source_rgb(.08, .05, .1); c.set_line_width(lw); c.stroke()
def ell(c, x, y, a, b, col, lw=16, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(a, b); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgb(*rgb(col)); c.fill_preserve()
    if lw: c.set_source_rgb(.08, .05, .1); c.set_line_width(lw); c.stroke()
    c.new_path()
def shine(c, x, y, a, b): c.save(); c.translate(x, y); c.rotate(-.6); c.scale(a, b); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgba(1, 1, 1, .45); c.fill()
def face(c, x, y, s=1, mood="happy"):
    for d in (-1, 1):
        ell(c, x + d * 55 * s, y, 30 * s, 36 * s, "#FFFFFF", 8); ell(c, x + d * 55 * s + 6 * s, y + 6 * s, 15 * s, 18 * s, "#1A1020", 0); ell(c, x + d * 55 * s + 11 * s, y - 2 * s, 5 * s, 5 * s, "#FFFFFF", 0)
        c.move_to(x + d * 30 * s, y - 52 * s); c.line_to(x + d * 85 * s, y - (42 if mood == "happy" else 62) * s); c.set_source_rgb(.08, .05, .1); c.set_line_width(11 * s); c.set_line_cap(1); c.stroke()
    if mood == "happy":
        c.move_to(x - 42 * s, y + 55 * s); c.curve_to(x - 20 * s, y + 100 * s, x + 20 * s, y + 100 * s, x + 42 * s, y + 55 * s); c.close_path(); c.set_source_rgb(.45, .05, .12); c.fill_preserve(); c.set_source_rgb(.08, .05, .1); c.set_line_width(9 * s); c.stroke()
    else:
        c.move_to(x - 35 * s, y + 75 * s); c.curve_to(x - 10 * s, y + 62 * s, x + 10 * s, y + 62 * s, x + 35 * s, y + 75 * s); c.set_source_rgb(.08, .05, .1); c.set_line_width(10 * s); c.stroke()
    for d in (-1, 1): ell(c, x + d * 95 * s, y + 50 * s, 22 * s, 12 * s, "#FF8FA3", 0)
def leaf(c, x, y, rot, col="#3FAE3A", L=90):
    c.save(); c.translate(x, y); c.rotate(rot); c.move_to(0, 0); c.curve_to(L * .3, -L * .45, L * .8, -L * .4, L, 0); c.curve_to(L * .8, L * .35, L * .3, L * .4, 0, 0)
    c.set_source_rgb(*rgb(col)); c.fill_preserve(); c.set_source_rgb(.08, .05, .1); c.set_line_width(12); c.stroke(); c.restore()
def make(name, draw):
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, S, S); c = cairo.Context(sf); c.set_line_join(1); draw(c); sf.write_to_png(f"{OUT}/fruit-{name}.png")
def apple(c):
    c.move_to(300, 150); c.curve_to(290, 110, 300, 80, 320, 60); c.set_line_width(18); c.set_source_rgb(.35, .2, .1); c.stroke(); leaf(c, 312, 100, -.5)
    blob(c, [(300, 160), (420, 120), (520, 260), (470, 470), (300, 540), (130, 470), (80, 260), (180, 120)], "#E8323C"); shine(c, 190, 230, 45, 22); face(c, 300, 340, .95)
def banana(c):
    c.move_to(140, 140); c.curve_to(110, 330, 230, 520, 470, 500); c.curve_to(520, 480, 520, 440, 480, 430); c.curve_to(300, 430, 230, 300, 240, 130); c.close_path()
    c.set_source_rgb(*rgb("#FFD93B")); c.fill_preserve(); c.set_source_rgb(.08, .05, .1); c.set_line_width(16); c.stroke()
    c.rectangle(150, 100, 70, 45); c.set_source_rgb(.45, .32, .15); c.fill_preserve(); c.set_source_rgb(.08, .05, .1); c.stroke(); face(c, 280, 380, .7)
def strawberry(c):
    blob(c, [(300, 140), (440, 150), (500, 270), (420, 440), (300, 540), (180, 440), (100, 270), (160, 150)], "#F0384B")
    for x, y in [(190, 230), (400, 230), (230, 470), (370, 470), (300, 500), (150, 330), (450, 330)]: ell(c, x, y, 8, 12, "#FFE8A3", 0)
    for r in range(5): leaf(c, 300, 150, -math.pi / 2 + (r - 2) * .55, "#2E9E3E", 110)
    face(c, 300, 320, .85)
def orange(c):
    ell(c, 300, 320, 225, 225, "#FF9A1F"); shine(c, 200, 210, 50, 24)
    for x, y in [(170, 420), (420, 410), (440, 260), (180, 300)]: ell(c, x, y, 5, 5, "#E07A10", 0)
    leaf(c, 300, 100, -.4); face(c, 300, 320)
def grape(c):
    for x, y in [(210, 200), (300, 190), (390, 200), (170, 300), (260, 290), (350, 290), (430, 300), (220, 390), (310, 390), (400, 390), (260, 480), (350, 480)]:
        ell(c, x, y, 62, 62, "#8A3FD1", 12); ell(c, x - 18, y - 22, 12, 8, "#C9A4F2", 0)
    leaf(c, 300, 130, -1.2); face(c, 300, 330, .9, "angry")
def watermelon(c):
    c.move_to(60, 230); c.arc_negative(300, 230, 240, math.pi, 0); c.close_path(); c.set_source_rgb(*rgb("#2E9E3E")); c.fill()
    c.move_to(85, 230); c.arc_negative(300, 230, 215, math.pi, 0); c.close_path(); c.set_source_rgb(*rgb("#F2F5E0")); c.fill()
    c.move_to(105, 230); c.arc_negative(300, 230, 195, math.pi, 0); c.close_path(); c.set_source_rgb(*rgb("#F2445A")); c.fill()
    c.move_to(60, 230); c.arc_negative(300, 230, 240, math.pi, 0); c.close_path(); c.set_source_rgb(.08, .05, .1); c.set_line_width(16); c.stroke()
    for x, y in [(170, 290), (260, 360), (340, 370), (430, 290), (300, 290)]: ell(c, x, y + 60, 8, 14, "#1A1020", 0)
    c.save(); c.translate(0, -20); face(c, 300, 300, .75); c.restore()
def pineapple(c):
    for r in range(5): leaf(c, 300, 170, -math.pi / 2 + (r - 2) * .4, "#3FAE3A", 160)
    ell(c, 300, 370, 170, 200, "#F4B82E")
    c.save(); c.arc(300, 370, 165, 0, 7); c.clip()
    for k in range(-6, 7): c.move_to(300 + k * 55 - 200, 170); c.line_to(300 + k * 55 + 200, 570); c.move_to(300 + k * 55 + 200, 170); c.line_to(300 + k * 55 - 200, 570)
    c.set_source_rgba(.6, .35, .05, .6); c.set_line_width(6); c.stroke(); c.restore(); face(c, 300, 370, .85, "angry")
def cherry(c):
    c.move_to(190, 380); c.curve_to(230, 250, 300, 150, 340, 90); c.move_to(400, 390); c.curve_to(390, 260, 360, 150, 340, 90); c.set_source_rgb(.3, .5, .15); c.set_line_width(14); c.stroke(); leaf(c, 340, 95, -.3)
    ell(c, 190, 420, 125, 120, "#C8102E"); ell(c, 410, 430, 120, 115, "#D81B3A"); shine(c, 140, 380, 30, 14); shine(c, 360, 390, 30, 14)
    face(c, 190, 410, .55); face(c, 410, 420, .55, "angry")
for n, d in [("apple", apple), ("banana", banana), ("strawberry", strawberry), ("orange", orange), ("grape", grape), ("watermelon", watermelon), ("pineapple", pineapple), ("cherry", cherry)]: make(n, d)
print("ok")
