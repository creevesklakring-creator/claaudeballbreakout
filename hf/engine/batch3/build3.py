import sys, os
sys.path.insert(0, '/home/claude/batch3')
from align import align
n = int(sys.argv[1]); d = f'/home/claude/hf{n}'; os.chdir(d)
dur, out, sl = align(n)
body = "SENT = " + repr(out) + "\nSIL = " + repr(sl) + "\n"
open(f'body{n}.py', 'w').write(body)
head, caps, foot = eval(open('parts.py').read())
head = head.replace("DUR = 79.96", f"DUR = {dur:.2f}"); caps = caps.replace("79.9", f"{dur - 0.06:.2f}")
open(f'render{n}.py', 'w').write(head + body + caps + open('fixcaps.py').read() + open('/home/claude/common.py').read() + open('/home/claude/batch3/lib3.py').read() + open(f'/home/claude/batch3/s{n}.py').read() + foot)
