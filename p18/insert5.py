import subprocess, sys, json, os
S = sys.argv[1]; B = f'{S}/lam_thay_v2'; U = f'{S}/p18/fr'
p = json.load(open(f'{B}/plan.json')); sh = p['shots']; TF = round(p['total'] * 30)
INS = [(1, 1, f'{U}/u1'), (4, 5, f'{U}/u2'), (7, 7, f'{U}/u3'), (9, 9, f'{U}/u4'), (10, 10, f'{U}/u5'), (11, 12, f'{U}/u6'),
       (14, 14, f'{S}/p14/mg2'), (15, 15, f'{U}/u7'), (17, 17, f'{U}/u8'), (18, 18, f'{S}/p14/mc'), (20, 20, f'{S}/p14/mb')]
R = [(round(sh[a][2] * 30), round(sh[b][3] * 30), d) for a, b, d in INS]
if len(sys.argv) > 2 and sys.argv[2] == 'counts':
    for (a, b, d) in R: print(os.path.basename(d), b - a)
    sys.exit(0)
def tr(a, b): return f'trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS'
parts = []; cur = 0
for a, b, d in R:
    if a > cur: parts.append(('p', cur, a, None))
    parts.append(('m', a, b, d)); cur = b
if cur < TF: parts.append(('p', cur, TF, None))
n = len(parts); fc = [f'[0:v]split={n}' + ''.join(f'[a{k}]' for k in range(n))]
ins = ['-i', f'{B}/base_goc.mp4']; labs = []; mi = 1
for k, (kind, a, b, d) in enumerate(parts):
    fc.append(f'[a{k}]{tr(a, b)}[x{k}]')
    if kind == 'm':
        ins += ['-framerate', '30', '-i', f'{d}/m%05d.png']
        fc.append(f'[x{k}][{mi}:v]overlay=eof_action=pass[y{k}]'); labs.append(f'[y{k}]'); mi += 1
    else:
        labs.append(f'[x{k}]')
fc.append(''.join(labs) + f'concat=n={n}:v=1:a=0,format=yuv420p[v]')
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', *ins, '-filter_complex', ';'.join(fc), '-map', '[v]', '-r', '30', '-c:v', 'libx264',
                '-preset', 'veryfast', '-crf', '14', '-pix_fmt', 'yuv420p', '-color_range', 'tv', '-colorspace', 'bt709', '-color_primaries', 'bt709',
                '-color_trc', 'bt709', f'{B}/base.mp4'], check=True)
print('inserted', [(a, b) for a, b, _ in R])
