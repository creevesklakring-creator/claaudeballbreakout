"""The Ball League standings and weekly schedule.
  python3 physics/league.py plan YYYY-MM-DD      -> prints today's 2 planned videos as JSON (does not change state)
  python3 physics/league.py result WINNER LOSER  -> records a 1v1 league game (turf or duel)
  python3 physics/league.py title WINNER KIND    -> records a race/royale win (KIND = race | royale)
  python3 physics/league.py crown WINNER         -> Sunday championship winner becomes champion (wears the crown)
  python3 physics/league.py table                -> prints standings
Weekly format (2 videos a day):
  Mon-Sat slot 1: league game, 1v1 (alternate TURF and SWORD DUEL). Counts in W-L.
  Mon-Sat slot 2 and slot 3: OPEN slots, rotating subject (flags, companies, artists, roster) and format (escape, race, turf).
  Sunday slot 1: CHAMPIONSHIP, sword duel between the top 2 records ("FOR THE CROWN"). Winner wears the crown all next week.
  Sunday slot 2: ROYALE, all 8, last ball standing.
Matchups: no repeat pairing within the same week; prefer close records; everyone plays about the same number of games.
"""
import json, os, sys, datetime, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from chars import NAMES  # noqa: E402

PATH = os.path.join(HERE, "league.json")


def load():
    if os.path.exists(PATH):
        return json.load(open(PATH))
    return {"season": 1, "week": 1, "champion": None, "records": {n: {"w": 0, "l": 0, "titles": 0} for n in NAMES},
            "games": [], "crown_history": []}


def save(lg):
    json.dump(lg, open(PATH, "w"), indent=1)


def table(lg):
    return sorted(NAMES, key=lambda n: (-lg["records"][n]["w"], lg["records"][n]["l"], -lg["records"][n]["titles"], n))


def week_start(day):
    return day - datetime.timedelta(days=day.weekday())


def pick_pair(lg, day, rng):
    ws = week_start(day).isoformat()
    played = {tuple(sorted(g["pair"])) for g in lg["games"] if g.get("week_start") == ws}
    gp = {n: lg["records"][n]["w"] + lg["records"][n]["l"] for n in NAMES}
    best = None
    for a in NAMES:
        for b in NAMES:
            if a >= b or (a, b) in played or tuple(sorted((a, b))) in played:
                continue
            ra, rb = lg["records"][a], lg["records"][b]
            score = abs((ra["w"] - ra["l"]) - (rb["w"] - rb["l"])) * 2 + gp[a] + gp[b] + rng.random()
            if best is None or score < best[0]:
                best = (score, [a, b])
    return best[1] if best else rng.sample(NAMES, 2)


def plan(day):
    lg = load(); rng = random.Random(day.toordinal())
    wd = day.weekday()  # Mon=0
    if wd == 6:
        top = table(lg)[:2]
        return [{"slot": 1, "format": "duel", "balls": top, "title": "CHAMPIONSHIP: FOR THE CROWN", "league": "championship"},
                {"slot": 2, "format": "royale", "balls": NAMES, "title": "SUNDAY ROYALE: WHO SURVIVES?", "league": "title"},
                {"slot": 3, "format": "escape", "subject": "flags", "balls": None, "league": "open"}]
    first = "turf" if wd % 2 == 0 else "duel"
    p1 = pick_pair(lg, day, rng)
    out = [{"slot": 1, "format": first, "balls": p1, "title": "WHO WINS?", "league": "game"}]
    # slot 2 is the OPEN slot: a rotating subject and format (see RUNBOOK "Content mix"). The run picks the actual balls
    # from what's relevant right now and adjusts this rotation using state/performance.json -> league insights.
    subjects = ["flags", "companies", "flags", "artists", "league", "flags"]
    fmts = ["escape", "race", "turf", "escape", "race", "turf"]
    out.append({"slot": 2, "format": fmts[wd], "subject": subjects[wd], "balls": None, "league": "open"})
    # slot 3 (Carter, Dec 7: 3 a day from Dec 8): a second open slot, rotated so it never repeats slot 2's subject or format
    subjects3 = ["companies", "flags", "artists", "flags", "companies", "artists"]
    fmts3 = ["race", "turf", "escape", "race", "escape", "race"]
    out.append({"slot": 3, "format": fmts3[wd], "subject": subjects3[wd], "balls": None, "league": "open"})
    return out


def main(a):
    lg = load()
    if a[0] == "plan":
        print(json.dumps(plan(datetime.date.fromisoformat(a[1])), indent=1)); return
    if a[0] == "result":
        w, l = a[1], a[2]
        lg["records"][w]["w"] += 1; lg["records"][l]["l"] += 1
        d = datetime.date.today()
        lg["games"].append({"pair": [w, l], "winner": w, "date": d.isoformat(), "week_start": week_start(d).isoformat()})
    elif a[0] == "title":
        lg["records"][a[1]]["titles"] += 1
        lg["games"].append({"title": a[2], "winner": a[1], "date": datetime.date.today().isoformat()})
    elif a[0] == "crown":
        lg["champion"] = a[1]; lg["records"][a[1]]["titles"] += 1
        lg["crown_history"].append({"week": lg["week"], "champion": a[1], "date": datetime.date.today().isoformat()})
        lg["week"] += 1
    elif a[0] != "table":
        print(__doc__); return
    save(lg)
    for i, n in enumerate(table(lg), 1):
        r = lg["records"][n]
        print(f"{i}. {n:7s} {r['w']}-{r['l']}  titles {r['titles']}{'  (CHAMP)' if lg['champion'] == n else ''}")


if __name__ == "__main__":
    main(sys.argv[1:] or ["table"])
