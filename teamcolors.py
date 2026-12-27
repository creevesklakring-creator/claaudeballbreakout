"""Official team colors (Carter, Dec 23: "color match it to the actual colors the team uses").
Every renderer loads its config through load(): any player/logo ball whose img or logo_bg points at an NFL or NBA
team gets that team's official primary color (secondary only when the primary is near-black and would vanish on the
dark background). render_duel.lighten() leaves these colors alone, so the screen shows the real team color.
Set "keep_color": true on a spec to keep a hand-picked color."""
import json, re
from teams import NFL
NBA = {  # official primary, secondary
    "atl": ("#E03A3E", "#C1D32F"), "bkn": ("#000000", "#FFFFFF"), "bos": ("#007A33", "#BA9653"), "cha": ("#1D1160", "#00788C"),
    "chi": ("#CE1141", "#000000"), "cle": ("#860038", "#FDBB30"), "dal": ("#00538C", "#B8C4CA"), "den": ("#0E2240", "#FEC524"),
    "det": ("#C8102E", "#1D42BA"), "gsw": ("#1D428A", "#FFC72C"), "hou": ("#CE1141", "#000000"), "ind": ("#002D62", "#FDBB30"),
    "lac": ("#C8102E", "#1D428A"), "lal": ("#552583", "#FDB927"), "mem": ("#5D76A9", "#12173F"), "mia": ("#98002E", "#F9A01B"),
    "mil": ("#00471B", "#EEE1C6"), "min": ("#0C2340", "#78BE20"), "nop": ("#0C2340", "#C8102E"), "nyk": ("#006BB6", "#F58426"),
    "okc": ("#007AC1", "#EF3B24"), "orl": ("#0077C0", "#C4CED4"), "phi": ("#006BB6", "#ED174C"), "phx": ("#1D1160", "#E56020"),
    "por": ("#E03A3E", "#000000"), "sac": ("#5A2D81", "#63727A"), "sas": ("#000000", "#C4CED4"), "tor": ("#CE1141", "#000000"),
    "was": ("#002B5C", "#E31837"),
}
TABLE = {"nfl": {k: (v[1], v[2]) for k, v in NFL.items()}, "nba": NBA}
def _rgb(h): h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
def lum(h):
    c = [x / 255 for x in _rgb(h)]; c = [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c]
    return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]
def pick(league, team):
    p, s = TABLE[league][team]
    # too dark to read on the dark background (navy like Seahawks/Patriots, black like Raiders/Nets) -> the official secondary.
    # Packers green (lum .033) stays green on purpose (Carter, Dec 23).
    return s if lum(p) < .03 and lum(s) > lum(p) else p
OFFICIAL = {_rgb(c) for l in TABLE for t in TABLE[l] for c in TABLE[l][t] if lum(c) >= .03}
PAT = re.compile(r"library/(nfl|nba)/(?:logos|players)/([a-z]+)(?:_|\.png)")
def _dist(a, b): return sum((x - y) ** 2 for x, y in zip(_rgb(a), _rgb(b))) ** .5
def fix(o, seen=None):
    top = seen is None; seen = [] if top else seen
    if isinstance(o, dict):
        if "color" in o and not o.get("keep_color"):
            for src in (o.get("logo_bg"), o.get("img")):
                m = PAT.search(src or "")
                if m and m.group(2) in TABLE[m.group(1)]:
                    lg, tm = m.group(1), m.group(2); c = pick(lg, tm)
                    if any(_dist(c, x) < 120 for x in seen):   # two teams too alike (Cowboys vs Giants; 49ers vs Chiefs reds were 83 apart, Dec 27): use the official secondary
                        p, s2 = TABLE[lg][tm]; alt = s2 if c == p else p
                        if lum(alt) >= .03: c = alt
                    o["color"] = c; seen.append(c); break
        for v in o.values(): fix(v, seen)
    elif isinstance(o, list):
        for v in o: fix(v, seen)
    return o
def load(path): return fix(json.load(open(path)))
