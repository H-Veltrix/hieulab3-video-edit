"""Ảnh tĩnh -> đoạn video 1080x1920 có lướt/phóng to mượt (zoompan trên ảnh phóng lớn), nền tối phía trên.
Khung nhìn k = (cx, cy, w) tính theo điểm ảnh của ảnh gốc; chiều cao khung = w * H / 1080."""
import os, subprocess, math

FPS = 30
BG = '0x0E1117'

def _probe(path):
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', path],
                       capture_output=True, text=True, check=True)
    w, h = map(int, r.stdout.strip().split(',')[:2]); return w, h

def make_clip(img, out, dur, k0, k1, top=200, pad_color='0E1117', K=2, P=320, pre='', OH=1920):
    if os.path.exists(out):
        return out
    H = OH - top
    A = 1080 / H                                   # tỉ lệ khung (rộng/cao)
    iw, ih = _probe(img)
    W2, H2 = iw + 2 * P, ih + 2 * P
    if W2 / H2 > A: H2 = math.ceil(W2 / A)
    else: W2 = math.ceil(H2 * A)
    W2 += W2 % 2; H2 = round(W2 / A); H2 += H2 % 2
    N = max(2, round(dur * FPS))
    (cx0, cy0, w0), (cx1, cy1, w1) = k0, k1
    e = f'((1-cos(PI*on/{N - 1}))/2)'
    wexp = f'({w0}+({w1}-{w0})*{e})'
    z = f'{W2}/{wexp}'
    x = f'({K}*({P}+{cx0}+({cx1}-{cx0})*{e}))-iw/zoom/2'
    y = f'({K}*({P}+{cy0}+({cy1}-{cy0})*{e}))-ih/zoom/2'
    vf = ((pre + ',') if pre else '') + (
          f'format=rgb24,pad={W2}:{H2}:{P}:{P}:color=0x{pad_color},scale={W2 * K}:{H2 * K}:flags=lanczos,'
          f"zoompan=z='{z}':x='{x}':y='{y}':d={N}:s=1080x{H}:fps={FPS},"
          f'pad=1080:{OH}:0:{top}:color={BG},setsar=1,format=yuv420p')
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', img, '-vf', vf, '-frames:v', str(N), '-r', str(FPS),
                    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-pix_fmt', 'yuv420p', out], check=True)
    return out

def montage(imgs, out, each=0.5, top=230, OH=1920, bh=1350):
    """Chèn nhanh nhiều ảnh (banner) liên tiếp, mỗi ảnh phóng nhẹ."""
    if os.path.exists(out):
        return out
    ins, fc = [], ''
    n = round(each * FPS)
    for i, p in enumerate(imgs):
        ins += ['-loop', '1', '-framerate', str(FPS), '-t', f'{each:.3f}', '-i', p]
        fc += (f'[{i}:v]scale=1080:-2:flags=lanczos,format=rgb24,'
               f"zoompan=z='1+0.05*on/{n}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1080x{bh}:fps={FPS},"
               f'pad=1080:{OH}:0:{top}:color={BG},setsar=1,format=yuv420p[v{i}];')
    fc += ''.join(f'[v{i}]' for i in range(len(imgs))) + f'concat=n={len(imgs)}:v=1:a=0[o]'
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', *ins, '-filter_complex', fc, '-map', '[o]', '-r', str(FPS),
                    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-pix_fmt', 'yuv420p', out], check=True)
    return out
