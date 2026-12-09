import sys, glob, subprocess, os
from PIL import Image
n = sys.argv[1]; os.chdir(f'/home/claude/hf{n}')
for f in glob.glob('prev_*.jpg'): os.remove(f)
subprocess.run(['python3', f'render{n}.py', 'preview'] + sys.argv[2:], check=True)
fs = sorted(glob.glob('prev_*.jpg'))
for k in range(0, len(fs), 16):
    g = fs[k:k + 16]; im = Image.new('RGB', (360 * 4, 640 * 4))
    for i, f in enumerate(g): im.paste(Image.open(f), ((i % 4) * 360, (i // 4) * 640))
    im.save(f'tile{k // 16}.jpg', quality=80)
