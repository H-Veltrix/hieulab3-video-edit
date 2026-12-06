"""Bộ máy dựng video dọc 9:16 dùng chung: đoạn tiếng -> cảnh hình -> chữ/minh hoạ -> âm thanh -> xuất."""
import os, json, subprocess, html
from concurrent.futures import ThreadPoolExecutor

FPS = 30
W, H = 1080, 1920
TOOLS = os.path.dirname(os.path.abspath(__file__))
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
COLOR = ['-color_range', 'tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709']
PIPG = dict(s=0.6, x=-60, crop_y=120)
BAND_Y = 1040
DY = 220
FACE = dict(x=-20, y=1128, w=476, h=792)
A2 = os.path.join(os.path.dirname(TOOLS), 'p3', 'assets2')
BAND_MASK = os.path.join(A2, 'band_mask.png')
FACE_STILL = os.path.join(A2, 'face_still.png')
FACE_SHADOW = os.path.join(A2, 'face_still_shadow.png')
BG2 = os.path.join(A2, 'bg2.png')
CARD_MASK = os.path.join(A2, 'card_mask.png')
CARD = dict(x=24, y=24, w=1032, h=1016)
CARD_SRC_H = round(1016 * 1080 / 1032 / 2) * 2
GRAD_M1 = os.path.join(A2, 'grad_m1.png')
FACEMASK_M1 = os.path.join(A2, 'facemask_m1.png')
FS, FX, FY = 0.46, -40, 900
ASSETS = None  # đặt bởi cấu hình

def run(cmd, **kw):
    if cmd and cmd[0] == 'ffmpeg':
        cmd = ['ffmpeg', '-nostdin', *cmd[1:]]
    r = subprocess.run(cmd, capture_output=True, text=True, stdin=subprocess.DEVNULL, **kw)
    if r.returncode != 0:
        print('FAILED:', ' '.join(cmd)[:600]); print(r.stderr[-3000:]); raise SystemExit(1)
    return r

FONT = '@font-face{font-family:R;src:url("file:///System/Library/Fonts/SFNS.ttf");font-weight:100 1000;}'
CSS = FONT + r"""
html,body{margin:0;padding:0;background:transparent}
body{width:1080px;height:1920px;position:relative;overflow:hidden;font-family:R,-apple-system,sans-serif;color:#fff}
.wrap{position:absolute;left:72px}
.glow{position:absolute;left:-70px;right:-70px;top:-60px;bottom:-60px;background:rgba(8,9,12,.56);filter:blur(46px);border-radius:80px}
.a{position:relative;display:flex;gap:28px}
.bar{width:11px;border-radius:6px;background:#CDB851;flex:none;margin:6px 0}
.lines{display:flex;flex-direction:column;gap:12px}
.line{font-weight:800;font-size:var(--fs,86px);line-height:1.16;letter-spacing:-.5px;white-space:nowrap;text-shadow:0 3px 16px rgba(0,0,0,.45)}
.hl{background:#C9B44F;color:#1C1B10;border-radius:.2em;padding:0 .2em .03em;text-shadow:none;display:inline-block;line-height:1.1}
.b{position:relative;display:flex;align-items:center;gap:26px}
.pill{background:#364126;color:#fff;font-weight:800;font-size:56px;padding:16px 38px 18px;border-radius:999px;white-space:nowrap;letter-spacing:.5px;flex:none;box-shadow:0 6px 22px rgba(0,0,0,.30)}
.btxt{font-weight:800;font-size:60px;line-height:1.14;text-shadow:0 3px 16px rgba(0,0,0,.5)}
.tag{background:#C9B44F;color:#1C1B10;font-weight:800;font-size:40px;padding:12px 30px 14px;border-radius:999px;box-shadow:0 6px 22px rgba(0,0,0,.35);position:relative;display:inline-block}
/* ảnh minh hoạ */
.scene{position:absolute;inset:0;background:
  radial-gradient(circle at 85% 12%,rgba(201,180,79,.20),transparent 42%),
  radial-gradient(circle at 5% 70%,rgba(70,86,48,.40),transparent 48%),
  linear-gradient(rgba(255,255,255,.035) 2px,transparent 2px) 0 0/72px 72px,
  linear-gradient(90deg,rgba(255,255,255,.035) 2px,transparent 2px) 0 0/72px 72px,
  linear-gradient(180deg,#121317,#1c1e24)}
.ttl{position:absolute;left:72px;right:60px;top:190px;display:flex;gap:28px}
.ttl .line{font-size:80px}
.el{position:absolute}
.card{background:#202229;border:2px solid rgba(255,255,255,.09);border-radius:34px;box-shadow:0 18px 50px rgba(0,0,0,.45)}
.panel{background:rgba(20,21,26,.93);border:2px solid rgba(255,255,255,.10);border-radius:38px;box-shadow:0 20px 60px rgba(0,0,0,.5)}
.ticket{width:440px;height:210px;white-space:nowrap;background:#F2EAD3;color:#1C1B10;border-radius:26px;display:flex;flex-direction:column;justify-content:center;padding-left:70px;box-sizing:border-box;box-shadow:0 16px 40px rgba(0,0,0,.45)}
.ticket:before{content:"";position:absolute;left:-22px;top:83px;width:44px;height:44px;border-radius:50%;background:#16171b}
.ticket small{font-size:30px;font-weight:800;letter-spacing:3px;color:#6b6440}
.ticket b{font-size:76px;font-weight:900;line-height:1}
.ic{width:120px;height:120px;border-radius:28px;display:flex;align-items:center;justify-content:center;font-size:64px;font-weight:900;flex:none}
.row{display:flex;align-items:center;gap:30px}
.t44{font-size:46px;font-weight:800;line-height:1.15;white-space:nowrap}
.t54{font-size:56px;font-weight:800;line-height:1.12}
.mut{color:#b9b9c0}
.chip{display:inline-block;background:#364126;color:#fff;font-size:34px;font-weight:800;padding:8px 22px 10px;border-radius:999px;margin-top:10px}
.chipy{display:inline-block;background:#C9B44F;color:#1C1B10;font-size:34px;font-weight:800;padding:8px 22px 10px;border-radius:999px;margin-top:10px}
.thumb{width:170px;height:190px;border-radius:24px;object-fit:cover;flex:none;border:3px solid rgba(255,255,255,.15)}
.ok{width:62px;height:62px;border-radius:50%;background:#C9B44F;color:#1C1B10;display:flex;align-items:center;justify-content:center;font-size:40px;font-weight:900;flex:none}
.no{width:62px;height:62px;border-radius:50%;background:#7a2f2a;color:#fff;display:flex;align-items:center;justify-content:center;font-size:40px;font-weight:900;flex:none}
.hid{visibility:hidden!important}
"""
FIT_JS = r"""<script>
document.fonts.ready.then(()=>{const w=document.querySelector('.wrap.fit'); if(!w) return;
 const maxW=+w.dataset.max||900; let fs=parseFloat(getComputedStyle(document.body).getPropertyValue('--fs'))||86; let g=0;
 while(w.getBoundingClientRect().width>maxW && g++<60){fs-=2; document.body.style.setProperty('--fs',fs+'px');}});
// lớp: #base = nền + tiêu đề; #k = chỉ phần tử thứ k
const h=location.hash.slice(1);
if(h){document.querySelectorAll('[data-k]').forEach(e=>{ if(h==='base'?e.dataset.k!=='base':e.dataset.k!==h) e.classList.add('hid'); });}
</script>"""

def fmt(s):
    s = html.escape(s)
    return s.replace('[', '<span class="hl">').replace(']', '</span>')

def pos_style(pos):
    return {'low': 'bottom:440px', 'top': 'top:250px', 'broll': 'top:300px', 'mid': 'top:700px'}[pos]

def cap_A(lines, pos='low', fs=86):
    ls = ''.join(f'<div class="line">{fmt(l)}</div>' for l in lines)
    return (f'<body style="--fs:{fs}px"><div class="wrap fit" data-max="900" style="{pos_style(pos)}"><div class="glow"></div>'
            f'<div class="a"><div class="bar"></div><div class="lines">{ls}</div></div></div></body>')

def cap_B(pill, text, pos='low'):
    return (f'<body><div class="wrap" style="{pos_style(pos)};max-width:900px"><div class="glow"></div>'
            f'<div class="b"><div class="pill">{html.escape(pill)}</div><div class="btxt">{fmt(text)}</div></div></div></body>')

def cap_tag(text, pos='top'):
    return f'<body><div class="wrap" style="{pos_style(pos)}"><div class="tag">{html.escape(text)}</div></div></body>'

def img(name):
    return f'file://{ASSETS}/{name}'

def title(lines, top=190):
    ls = ''.join(f'<div class="line">{fmt(l)}</div>' for l in lines)
    return f'<div class="ttl" data-k="base" style="top:{top}px"><div class="bar"></div><div class="lines">{ls}</div></div>'

# ================================================================ dựng
class Video:
    def __init__(self, cfg):
        self.c = cfg
        self.B = cfg['build']
        for d in ('shots', 'ov', 'html', 'il'):
            os.makedirs(os.path.join(self.B, d), exist_ok=True)
        self.SRC = cfg['src']
        segs = cfg['segments']; self.SEG = segs
        self.tl = []; f = 0
        for src, a, b in segs:
            n = round((b - a) * FPS); self.tl.append((src, a, a + n / FPS, f, n)); f += n
        self.TF = f; self.T = f / FPS
        self.shots = []
        for i, (src, a, b, p) in enumerate(cfg['plan']):
            j0 = self.seg_idx(src, a); s = self.tl[j0]
            f0 = s[3] + round((a - s[1]) * FPS)
            je = self.seg_idx(src, b, end=True); se = self.tl[je]
            f1 = se[3] + se[4] if abs(b - segs[je][2]) < 0.02 else se[3] + round((b - se[1]) * FPS)
            self.shots.append(dict(i=i, src=src, f0=f0, f1=f1, src_in=s[1] + (f0 - s[3]) / FPS, **p))
        for x, y in zip(self.shots, self.shots[1:]):
            assert x['f1'] == y['f0'], (cfg['name'], x['i'], x['f1'], y['f0'])
        pool = cfg.get('face_pool', []); pi = 0; cur = pool[0][0] if pool else None
        for sh in self.shots:
            if sh['kind'] in ('demo', 'scene') and not sh.get('live') and not sh.get('noface') and pool:
                d = (sh['f1'] - sh['f0']) / FPS
                tries = 0
                while cur + d > pool[pi][1] - 0.05 and tries < 2 * len(pool):
                    pi = (pi + 1) % len(pool); cur = pool[pi][0]; tries += 1
                sh['face_in'] = cur; cur += d
        assert self.shots[0]['f0'] == 0 and self.shots[-1]['f1'] == self.TF, (self.shots[-1]['f1'], self.TF)

    def seg_idx(self, src, t, end=False):
        for j, (s, a, b, f0, n) in enumerate(self.tl):
            if s == src and a - 1e-6 <= t <= self.SEG[j][2] + 0.02:
                if end and abs(t - a) < 1e-6:
                    continue
                return j
        raise ValueError(f'{self.c["name"]}: {src} {t} ngoài đoạn')

    def to_out(self, src, t):
        s, a, b, f0, n = self.tl[self.seg_idx(src, t)]
        return f0 / FPS + min(t - a, n / FPS)

    # ---------------- hình
    @staticmethod
    def zoom_vf(z, cx=0.5, cy=0.45):
        if z == 1.0:
            return f'scale={W}:{H}:flags=lanczos'
        return (f"crop=w='iw/{z}':h='ih/{z}':x='max(0,min(iw-iw/{z},{cx}*iw-iw/{z}/2))':"
                f"y='max(0,min(ih-ih/{z},{cy}*ih-ih/{z}/2))',scale={W}:{H}:flags=lanczos")

    def vid_chain(self, sp):
        """(đầu vào ffmpeg, chuỗi lọc) cho một nguồn hình có zoom/tốc độ."""
        speed = sp.get('speed', 1.0)
        pre = sp.get('pre') or self.c.get('pre', {}).get(sp['vsrc'], '')
        vf = (pre + ',' if pre else '') + f"{self.zoom_vf(sp.get('z', 1.0), sp.get('cx', 0.5), sp.get('cy', 0.45))},setpts=(PTS-STARTPTS)/{speed},fps={FPS}"
        if sp.get('eq'):
            vf += f",{sp['eq']}"
        return ['-ss', f"{sp['v_in']:.3f}", '-i', self.SRC[sp['vsrc']]], vf

    def render_shot(self, sh):
        """Mẫu 1: video phủ kín + đáy chuyển tối + mặt tách nền góc trái; scene: cảnh minh hoạ toàn màn hình + mặt góc."""
        out = os.path.join(self.B, 'shots', f"s{sh['i']:02d}.mp4")
        n = sh['f1'] - sh['f0']
        enc = ['-frames:v', str(n), '-r', str(FPS), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-pix_fmt', 'yuv420p', *COLOR, out]
        ins = []; fc = []
        if sh['kind'] == 'face':
            z = sh.get('z', 1.0); fx, fy = sh.get('fx', 540), sh.get('fy', 1000)
            if z == 1.0:
                vf = f"fps={FPS},scale={W}:{H}:flags=lanczos"
            else:
                vf = (f"fps={FPS},crop=w='iw*{1 / z:.5f}':h='ih*{1 / z:.5f}':x='iw*{(fx - fx / z) / W:.5f}':y='ih*{(fy - fy / z) / H:.5f}',"
                      f"scale={W}:{H}:flags=lanczos")
            ins += ['-ss', f"{sh['src_in']:.4f}", '-i', self.SRC[sh['src']], '-loop', '1', '-framerate', str(FPS), '-i', GRAD_M1]
            fc.append(f"[0:v]{vf},format=rgba[a];[1:v]format=rgba[g];[a][g]overlay=0:0,scale=out_range=tv,format=yuv420p[v]")
            run(['ffmpeg', '-v', 'error', '-y', *ins, '-an', '-filter_complex', ';'.join(fc), '-map', '[v]', *enc])
            return out
        if sh['kind'] == 'scene':
            ins += ['-loop', '1', '-framerate', str(FPS), '-i', os.path.join(self.B, 'il', f"{sh['il']}_base.png")]
            fc.append("[0:v]format=rgba[base]"); idx = 1
        else:
            sp = dict(sh.get('bgv', {}))
            sp.setdefault('vsrc', sh['src']); sp.setdefault('v_in', sh['src_in'])
            bgin, vf = self.vid_chain(sp)
            ins += bgin + ['-loop', '1', '-framerate', str(FPS), '-i', sh.get('grad', GRAD_M1)]
            fc.append(f"[0:v]{vf},format=rgba[fg];[1:v]format=rgba[g];[fg][g]overlay=0:0[base]"); idx = 2
        # mặt tách nền (động): tiếng của mặt -> khớp khẩu hình; tiếng thuyết minh -> dùng đoạn mặt khác, tắt tiếng
        pc = self.c['pip']
        t_face = None if sh.get('noface') else (sh['src_in'] if sh.get('live') else sh.get('face_in'))
        if t_face is not None:
            start = round((t_face - pc['t0']) * FPS) + 1
            assert start >= 1 and start + n - 1 <= pc['n'], (self.c['name'], sh['i'], start, n)
            ins += ['-framerate', str(FPS), '-start_number', str(start), '-i', os.path.join(pc['face'], 'f%04d.png'),
                    '-framerate', str(FPS), '-start_number', str(start), '-i', os.path.join(pc['mask'], 'f%04d.png'),
                    '-loop', '1', '-framerate', str(FPS), '-i', FACEMASK_M1]
            i_f, i_m, i_g = idx, idx + 1, idx + 2
            fs_, fx_, fy_ = sh.get('ffs', FS), sh.get('ffx', FX), sh.get('ffy', FY)  # mặt: cỡ/vị trí riêng từng cảnh (Mẫu B: giữa)
            fw, fh = round(W * fs_ / 2) * 2, round(H * fs_ / 2) * 2
            yexpr = f"{fy_}+{fh}*pow(max(0\\,1-t/0.4)\\,3)" if sh.get('pip_in') else f"{fy_}"
            fc.append(f"[{i_m}:v]format=gray,erosion,gblur=sigma=1.6[m0];[{i_g}:v]format=gray[gr];[m0][gr]blend=all_mode=multiply[m];"
                      f"[{i_f}:v]format=rgba[fc];[fc][m]alphamerge,scale={fw}:{fh}:flags=lanczos[p1];"
                      f"[base][p1]overlay=x={fx_}:y='{yexpr}':eval=frame,scale=out_range=tv,format=yuv420p[v]")
        else:
            fc.append("[base]scale=out_range=tv,format=yuv420p[v]")
        run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', ';'.join(fc), '-map', '[v]', '-an', *enc])
        return out

    # ---------------- chữ / minh hoạ
    def chrome_png(self, body, name, frag=''):
        tag = f'{name}{("_" + frag) if frag else ""}'
        hp = os.path.join(self.B, 'html', f'{tag}.html')
        pp = os.path.join(self.B, 'il' if frag else 'ov', f'{tag}.png')
        with open(hp, 'w', encoding='utf-8') as fh:
            fh.write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}{self.c.get("css", "")}</style></head>{body}{FIT_JS}</html>')
        import tempfile, time
        for attempt in range(3):
            if os.path.exists(pp):
                os.remove(pp)
            with tempfile.TemporaryDirectory() as prof:
                try:
                    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--default-background-color=00000000',
                                    '--allow-file-access-from-files', '--virtual-time-budget=3000', f'--user-data-dir={prof}',
                                    f'--window-size={W},{H}', f'--screenshot={pp}', f'file://{hp}' + (f'#{frag}' if frag else '')],
                                   capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=120)
                except subprocess.TimeoutExpired:
                    pass
            if os.path.exists(pp) and os.path.getsize(pp) > 1000:
                return
            time.sleep(1)
        raise SystemExit(f'chrome failed for {pp}')

    def render_graphics(self):
        jobs = []
        for k, (src, a, b, kind, body) in enumerate(self.c['overlays']):
            if kind.startswith('cap'):
                jobs.append((body, f'c{k:02d}', ''))
        for name, body in self.c['il'].items():
            for frag in ['base'] + [str(i) for i in range(1, 10)]:
                if f'data-k="{frag}"' in body:
                    jobs.append((f'<body>{body}</body>', name, frag))
        with ThreadPoolExecutor(4) as ex:
            list(ex.map(lambda j: self.chrome_png(*j), jobs))

    def ov_png(self, k):
        src, a, b, kind, body = self.c['overlays'][k]
        if kind.startswith('cap'):
            return os.path.join(self.B, 'ov', f'c{k:02d}.png')
        return os.path.join(self.B, 'il', f'{body[0]}_{body[1]}.png')

    # ---------------- âm thanh
    def build_audio(self):
        wavs, gains = {}, {}
        used = sorted({s for s, a, b in self.SEG})
        for k in used:
            w = os.path.join(self.B, f'a{k}.wav')
            run(['ffmpeg', '-v', 'error', '-y', '-i', self.SRC[k], '-map', '0:a:0', '-ac', '1', '-ar', '48000', w])
            r = subprocess.run(['ffmpeg', '-nostdin', '-v', 'info', '-i', w, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True)
            I = [l for l in r.stderr.splitlines() if l.strip().startswith('I:')][-1]
            gains[k] = -18.0 - float(I.split()[1]); wavs[k] = w
        inputs = []; fl = []; labels = []
        for k in used:
            inputs += ['-i', wavs[k]]
        for j, (src, a, b, f0, n) in enumerate(self.tl):
            fl.append(f"[{used.index(src)}:a]atrim=start={a:.5f}:duration={n / FPS:.5f},asetpts=PTS-STARTPTS,volume={gains[src]:.2f}dB,"
                      f"afade=t=in:d=0.012,afade=t=out:st={n / FPS - 0.015:.4f}:d=0.015[s{j}]")
            labels.append(f'[s{j}]')
        voice = os.path.join(self.B, 'voice.wav')
        fl.append(''.join(labels) + f"concat=n={len(labels)}:v=0:a=1,highpass=f=75,afftdn=nf=-32,"
                  f"acompressor=threshold=-21dB:ratio=3:attack=6:release=90:makeup=2,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000,"
                  f"alimiter=limit=0.87:level=false,atrim=duration={self.T:.5f},apad=whole_dur={self.T:.5f},aformat=channel_layouts=stereo[out]")
        run(['ffmpeg', '-v', 'error', '-y', *inputs, '-filter_complex', ';'.join(fl), '-map', '[out]', '-ar', '48000', '-c:a', 'pcm_s16le', voice])
        sfx = os.path.join(self.B, 'whoosh.wav')
        run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'anoisesrc=color=pink:d=0.55:a=0.6:r=48000',
             '-af', 'highpass=f=350,lowpass=f=4500,afade=t=in:d=0.22:curve=qsin,afade=t=out:st=0.22:d=0.33:curve=exp,volume=-15dB,aformat=channel_layouts=stereo', sfx])
        mix = os.path.join(self.B, 'audio.wav')
        ins = ['-f', 'lavfi', '-t', f'{self.T:.5f}', '-i', 'anullsrc=r=48000:cl=stereo', '-i', voice]; fl = []; ls = ['[0:a]', '[1:a]']
        for j, (src, t) in enumerate(self.c.get('hits', [])):
            ins += ['-i', sfx]; d = max(0, int((self.to_out(src, t) - 0.24) * 1000))
            fl.append(f'[{j + 2}:a]adelay={d}|{d}[w{j}]'); ls.append(f'[w{j}]')
        fl.append(''.join(ls) + f'amix=inputs={len(ls)}:normalize=0:duration=first,alimiter=limit=0.89:level=false[out]')
        run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', ';'.join(fl), '-map', '[out]', '-c:a', 'pcm_s16le', mix])
        return mix

    # ---------------- xuất
    def build(self, step='all'):
        print(f"[{self.c['name']}] tổng {self.T:.2f}s ({self.TF} khung)", flush=True)
        base = os.path.join(self.B, 'base.mp4'); audio = os.path.join(self.B, 'audio.wav')
        if step in ('all', 'graphics'):
            self.render_graphics()
            if step == 'graphics':
                return
        if step == 'all':
            with ThreadPoolExecutor(3) as ex:
                paths = list(ex.map(self.render_shot, self.shots))
            lst = os.path.join(self.B, 'shots.txt')
            with open(lst, 'w') as fh:
                fh.writelines(f"file '{p}'\n" for p in paths)
            run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', base])
            audio = self.build_audio()
        O = self.c['overlays']
        ins = ['-i', base]; fl = []; cur = '[0:v]'; tl = []
        for k, (src, a, b, kind, body) in enumerate(O):
            t0 = a if src == '*' else self.to_out(src, a); t1 = b if src == '*' else self.to_out(src, b); t1 = min(t1, self.T); d = t1 - t0
            tl.append((round(t0, 2), round(t1, 2), kind, body if kind == 'il' else src))
            ins += ['-loop', '1', '-framerate', str(FPS), '-t', f'{d:.3f}', '-i', self.ov_png(k)]
            # kiểu hiện: cap = vào + ra; cap_i = chỉ vào; cap_n = không hiệu ứng (số đếm); cap_o = chỉ ra
            ain = kind in ('cap', 'cap_i', 'il') and t0 >= 0.05
            aout = kind in ('cap', 'cap_o', 'il')
            fin = 0.22 if ain else 0.01
            fo = f',fade=t=out:st={max(0, d - 0.18):.3f}:d=0.18:alpha=1' if aout else ''
            fl.append(f'[{k + 1}:v]format=rgba,fade=t=in:st=0:d={fin}:alpha=1{fo},'
                      f'setpts=PTS-STARTPTS+{t0:.3f}/TB[o{k}]')
            y = f"'26*pow(max(0,1-(t-{t0:.3f})/0.32),3)'" if ain else '0'
            fl.append(f'{cur}[o{k}]overlay=x=0:y={y}:eof_action=pass:format=auto[v{k}]'); cur = f'[v{k}]'
        fl.append(f'{cur}format=yuv420p[vout]')
        ins += ['-i', audio]
        run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', ';'.join(fl), '-map', '[vout]', '-map', f'{len(O) + 1}:a',
             '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-maxrate', '12M', '-bufsize', '24M', '-profile:v', 'high',
             '-pix_fmt', 'yuv420p', *COLOR, '-r', str(FPS), '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart',
             '-t', f'{self.T:.5f}', self.c['final']])
        json.dump(dict(total=self.T, segments=self.tl, overlays=tl,
                       shots=[(s['i'], s['src'], round(s['f0'] / FPS, 2), round(s['f1'] / FPS, 2), s['kind']) for s in self.shots]),
                  open(os.path.join(self.B, 'plan.json'), 'w'), ensure_ascii=False, indent=1)
        print('DONE', self.c['final'], flush=True)
