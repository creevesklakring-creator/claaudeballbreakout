_new = []
for c in CHUNKS:
    cur = []
    for w in c:
        if cur and len(" ".join(x[2] for x in cur + [w])) > 20:
            _new.append(cur); cur = []
        cur.append(w)
    if cur: _new.append(cur)
CHUNKS = _new
CH_T = []
for i, c in enumerate(CHUNKS):
    st = c[0][0]; en = CHUNKS[i + 1][0][0] if i + 1 < len(CHUNKS) else DUR
    CH_T.append((st, min(en, c[-1][1] + 0.7), c))
