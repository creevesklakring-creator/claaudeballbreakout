import sys, re
sys.path.insert(0, '/home/claude/batch3')
from scripts import sents
def syl(s):
    n = 0
    for w in re.findall(r"[a-zA-Z']+|\d+", s):
        if w.isdigit(): n += 2; continue
        n += max(1, len(re.findall(r'[aeiouy]+', w.lower())) - (1 if w.lower().endswith('e') and len(w) > 3 else 0))
    return n
def align(n):
    d = f'/home/claude/hf{n}'
    dur = float(open(f'{d}/dur.txt').read())
    st, en = [], []
    for line in open(f'{d}/sil.txt'):
        k, v = line.split(': '); (st if 'start' in k else en).append(float(v))
    sil = list(zip(st, en + [dur] * (len(st) - len(en))))
    ss = sents(n)
    tot_sil = sum(b - a for a, b in sil)
    first = sil[0][1] if sil and sil[0][0] < 0.05 else 0.0
    rate = (dur - tot_sil - first * 0) / sum(syl(s) for s in ss)
    ends = [b for a, b in sil]
    asr = []
    for tok in open(f'{d}/asr.txt').read().strip().split(' | '):
        try: tt, w = tok.split(' ', 1); asr.append((float(tt), re.sub(r'\(\d\)', '', w).lower()))
        except ValueError: pass
    out = []; t = first
    for i, s in enumerate(ss):
        if i > 0:
            fw = re.findall(r"[a-zA-Z']+", s.lower())
            hit = None
            if fw:
                for k in range(len(asr) - 1):
                    tt, w = asr[k]
                    if tt <= out[-1][0] + 0.3 or abs(tt - t) > 2.2: continue
                    if w == fw[0] and (len(fw) < 2 or len(asr) <= k + 1 or asr[k + 1][1] == fw[1] or len(fw[0]) > 3):
                        hit = tt; break
            if hit is not None: t = hit
        out.append((round(t, 2), s))
        est = t + syl(s) * rate
        cands = [e for e in ends if e > t + 0.35 and abs(e - est) < 1.6]
        t = min(cands, key=lambda e: abs(e - est)) if cands else est + 0.3
    import json, os
    fx = json.load(open('/home/claude/batch3/fix.json')).get(str(n), {}) if os.path.exists('/home/claude/batch3/fix.json') else {}
    out = [(float(fx.get(str(i), t)), s) for i, (t, s) in enumerate(out)]
    return dur, out, [round(a, 3) for a, b in sil if a > 0.1] + [round(dur - 0.05, 2)]
if __name__ == '__main__':
    n = int(sys.argv[1]); dur, out, sl = align(n)
    for t, s in out: print(t, s)
