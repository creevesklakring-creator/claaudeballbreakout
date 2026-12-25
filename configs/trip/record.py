"""record.py page day id1 id2 ... : save Buffer post ids (slot order) into state/trip_posts.json, then git rm the uploaded queue files."""
import json, sys, os, subprocess
page, day, ids = sys.argv[1], sys.argv[2], sys.argv[3:]
plan = json.load(open("configs/trip/sbb_plan.json" if page == "sbb" else "ppc/configs/trip/ppc_plan.json" if page == "ppc" else page))
rows = [e for e in plan if e["day"] == day]; assert len(rows) == len(ids), (len(rows), len(ids))
st = json.load(open("state/trip_posts.json")) if os.path.exists("state/trip_posts.json") else {}
st.setdefault(page, {})[day] = [dict(slot=e["slot"], file=e["file"], caption=e["caption"], winner=e["winner"], buffer_id=i) for e, i in zip(rows, ids)]
json.dump(st, open("state/trip_posts.json", "w"), indent=1)
subprocess.run(["git", "rm", "-q", "--cached"] + [e["file"] for e in rows]); [os.remove(e["file"]) for e in rows if os.path.exists(e["file"])]
print("recorded", page, day, len(ids))
