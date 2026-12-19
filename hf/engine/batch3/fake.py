# test a scene without audio: python3 fake.py N nsent dur
import sys, os, re
n, ns, dur = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
d = f'/home/claude/hf{n}'; os.makedirs(d, exist_ok=True); os.chdir(d)
import shutil
for f in ('Anton-Regular.ttf', 'LuckiestGuy-Regular.ttf'): shutil.copy(f'/home/claude/hf112/{f}', f) if not os.path.exists(f) else None
for f in ('base4.py', 'fixcaps.py', 'parts.py'):
    if not os.path.exists(f): open(f, 'w').write(open(f'/home/claude/hf112/{f}').read().replace('hf112', f'hf{n}'))
exec(open('/home/claude/batch3/scripts.py').read()); ss = re.split(r'(?<=[.?!])\s+', S[n].strip())
step = dur / len(ss); out = [(round(i * step, 2), s) for i, s in enumerate(ss)]
body = "SENT = " + repr(out) + "\nSIL = []\n"
head, caps, foot = eval(open('parts.py').read())
head = head.replace("DUR = 79.96", f"DUR = {dur:.2f}"); caps = caps.replace("79.9", f"{dur - 0.06:.2f}")
open(f'render{n}.py', 'w').write(head + body + caps + open('fixcaps.py').read() + open('/home/claude/common.py').read() + open('/home/claude/batch3/lib3.py').read() + open(f'/home/claude/batch3/s{n}.py').read() + foot)
print(out[:2])
