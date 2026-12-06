import sys, os, subprocess, tempfile
from concurrent.futures import ThreadPoolExecutor
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
html, outdir = sys.argv[1], sys.argv[2]
times = [float(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 and sys.argv[3] != 'all' else None
nfr = int(sys.argv[4]) if len(sys.argv) > 4 else 0
os.makedirs(outdir, exist_ok=True)
jobs = [(i, t) for i, t in enumerate(times)] if times else [(i, i / 30) for i in range(nfr)]
def shot(job):
    i, t = job; pp = os.path.join(outdir, f'm{i:05d}.png')
    if os.path.exists(pp) and os.path.getsize(pp) > 500: return
    for _ in range(3):
        with tempfile.TemporaryDirectory() as prof:
            subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--default-background-color=00000000',
                            '--allow-file-access-from-files', '--virtual-time-budget=1500', f'--user-data-dir={prof}', '--window-size=1080,1920',
                            f'--screenshot={pp}', f'file://{html}#t={t:.4f}&l=' + os.environ.get('LAYER', 'front') + os.environ.get('EXTRA', '')], capture_output=True, timeout=60)
        if os.path.exists(pp) and os.path.getsize(pp) > 500: return
with ThreadPoolExecutor(int(os.environ.get('PAR', '8'))) as ex: list(ex.map(shot, jobs))
print('done', len(jobs))
