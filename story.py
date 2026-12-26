"""How a fair seeded game is allowed to unfold (Dec 26, 2026, from TikTok comments on Titans @ Raiders:
"the team that scores first loses", "why is it always 14-7").
Every seed-picking renderer used to require a comeback (the loser leads mid-game), so viewers learned that the
early leader always loses. Now each video gets one story, picked from its config so it is repeatable:
  "comeback": the eventual winner trails at some point (the old rule)
  "front":    the eventual winner scores first / leads at the half, and holds on
  "free":     no requirement, whatever the fair run does
Set "story" in a config to force one. Choke videos ignore this (they are their own story).
Physics is never touched: this only decides which seed is accepted.
"""
import random, zlib

def story_mode(cfg):
    s = cfg.get("story")
    if s in ("comeback", "front", "free"): return s
    key = f'{cfg.get("title", "")}|{cfg.get("seed", 0)}'
    r = random.Random(zlib.crc32(key.encode())).random()
    return "comeback" if r < .35 else "front" if r < .70 else "free"

# Football push final scores (in touchdowns, winner first). 2-1 (14-7) only as one option among many.
# Reachable with 20-yard pushes (Dec 26). 2-1 (14-7) is one option among many, never the default.
PUSH_SCORES = [(3, 1), (2, 0), (3, 2), (4, 1), (3, 0), (4, 2), (2, 1), (5, 2)]

def push_target(cfg, mode=None):
    """(winner_tds, loser_tds) for a football push video, unless the config sets "final_tds": [w, l].
    A comeback needs the loser to score at least once (Dec 26: a 3-0 comeback is impossible and the seed search ran forever)."""
    if cfg.get("final_tds"): return tuple(cfg["final_tds"])
    key = f'{cfg.get("title", "")}|{cfg.get("seed", 0)}|score'
    opts = [s for s in PUSH_SCORES if not (mode == "comeback" and s[1] == 0)]
    return random.Random(zlib.crc32(key.encode())).choice(opts)
