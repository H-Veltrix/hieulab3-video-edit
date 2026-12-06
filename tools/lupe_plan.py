#!/usr/bin/env python3
"""Lập kế hoạch "kính lúp" cho bản quay có bình luận/chat thật: phóng to vào cột chat, che tên + ảnh đại diện theo từng khung.

Đầu vào: ocr.json do `tools/ocr <thư_mục_khung> ocr.json` tạo (khung đặt tên fNNNN.png, 30 khung/giây).
Đầu ra: lupe_plan.json cho `tools/lupe <thư_mục_khung> lupe_plan.json <thư_mục_ra>`.

Ví dụ:
  python3 lupe_plan.py ocr.json --ten 'vong|quoc|minh' --cua-so 9.0-14.4,29.0-35.4 --to-vang 29.3-35.6 --khung 1440x2560
  --ten     : biểu thức tìm TÊN người bình luận trong chữ OCR (không dấu, chữ thường). Xem ocr.json để biết tên nào hiện.
  --cua-so  : các đoạn (giây, tính theo số khung) cần phóng to.
  --to-vang : đoạn có viền vàng quanh bình luận dưới cùng (bình luận mới nhất).
Sau khi dựng xong, chạy lại ocr trên khung ra và kiểm tra bằng --kiem-tra để chắc không còn tên đọc được.
"""
import json, re, sys, unicodedata, argparse

ap = argparse.ArgumentParser()
ap.add_argument('ocr'); ap.add_argument('--ten', required=True); ap.add_argument('--cua-so', required=True)
ap.add_argument('--to-vang', default=''); ap.add_argument('--zoom', type=float, default=2.0); ap.add_argument('--ramp', type=float, default=0.45)
ap.add_argument('--khung', default='1440x2560'); ap.add_argument('--ra', default='lupe_plan.json')
ap.add_argument('--kiem-tra', action='store_true', help='chỉ đếm số khung còn đọc được tên trong ocr.json (dùng cho khung đã dựng)')
A = ap.parse_args()
FW, FH = map(int, A.khung.split('x'))
def rng(s): return [tuple(map(float, p.split('-'))) for p in s.split(',') if p]
WIN = rng(A.cua_so); HL = rng(A.to_vang)
def nm(s):
    s = unicodedata.normalize('NFD', s.lower()); return ''.join(c for c in s if unicodedata.category(c) != 'Mn')
RX = re.compile(A.ten)
d = json.load(open(A.ocr))
F = sorted(d); idx = {f: int(re.sub(r'\D', '', f)) for f in F}
det = {idx[f]: [r[1:] for r in d[f] if RX.search(nm(r[0]))] for f in F}
if A.kiem_tra:
    bad = [f for f in F if det[idx[f]]]
    print('khung còn đọc được tên:', len(bad), bad[:20]); sys.exit(1 if bad else 0)
I = sorted(det)
def nearest(i, src, r):
    for k in range(r + 1):
        for j in (i - k, i + k):
            if src.get(j): return src[j]
    return None
def ease(x): x = max(0, min(1, x)); return x * x * (3 - 2 * x)
def zf(t):
    q = 0
    for a, b in WIN:
        if a - A.ramp < t < b + A.ramp: q = max(q, min(ease((t - a) / A.ramp), ease((b - t) / A.ramp)))
    return q
raw = {i: (sum(r[0] for r in det[i]) / len(det[i]) + 170, (min(r[1] for r in det[i]) + max(r[1] + r[3] for r in det[i])) / 2 + 30)
       for i in I if len(det[i]) >= 2}
ks = sorted(raw)
if not ks: sys.exit('Không tìm thấy tên nào khớp --ten trong ocr.json')
def interp(i):
    if i in raw: return raw[i]
    lo = [k for k in ks if k < i]; hi = [k for k in ks if k > i]
    if not lo: return raw[hi[0]]
    if not hi: return raw[lo[-1]]
    a, b = lo[-1], hi[0]; u = (i - a) / (b - a)
    return tuple(raw[a][j] + (raw[b][j] - raw[a][j]) * u for j in (0, 1))
cen = {i: interp(i) for i in I}
sm = {}
for i in I:
    w = [cen[j] for j in range(i - 12, i + 13) if j in cen]
    sm[i] = (sum(p[0] for p in w) / len(w), sum(p[1] for p in w) / len(w))
def boxes(i):
    """Hộp tên ở khung i: đọc đủ thì dùng luôn; thiếu thì nội suy từng hộp giữa 2 khung đủ gần nhất (chống lộ tên khi máy rung)."""
    win = [len(det.get(j, [])) for j in range(i - 8, i + 9)]
    n = max(win) if win else 0
    if n == 0: return nearest(i, det, 20) or []
    cur = sorted(det.get(i, []), key=lambda r: r[1])
    if len(cur) == n: return cur
    lo = next((j for j in range(i - 1, i - 9, -1) if len(det.get(j, [])) == n), None)
    hi = next((j for j in range(i + 1, i + 9) if len(det.get(j, [])) == n), None)
    if lo is None and hi is None: return [r for j in range(i - 3, i + 4) for r in det.get(j, [])]
    if lo is None or hi is None: return sorted(det[lo if hi is None else hi], key=lambda r: r[1]) + cur
    a_ = sorted(det[lo], key=lambda r: r[1]); b_ = sorted(det[hi], key=lambda r: r[1]); u = (i - lo) / (hi - lo)
    return [[a[k] + (b[k] - a[k]) * u for k in range(4)] for a, b in zip(a_, b_)] + cur
plan = {}
for f in F:
    i = idx[f]; t = i / 30; q = zf(t); z = 1 + (A.zoom - 1) * q
    w, h = FW / z, FH / z
    cx = FW / 2 + (sm[i][0] - FW / 2) * q; cy = FH / 2 + (sm[i][1] - FH / 2) * q
    x = min(max(0, cx - w / 2), FW - w); y = min(max(0, cy - h / 2), FH - h)
    names = boxes(i); bl = []
    for (nx, ny, nw, nh) in names:
        bl.append([nx - 12, ny - 6, nw + 24, min(nh, 40) + 8])   # tên
        bl.append([nx - 112, ny - 38, 104, 112])                 # ảnh đại diện bên trái tên
    p = dict(crop=[x, y, w, h], blur=bl)
    for a, b in HL:
        if a <= t <= b and names:
            nb = max(names, key=lambda r: r[1])
            p['hl'] = [nb[0] - 28, nb[1] - 18, 385, 104]; p['hla'] = min(1, (t - a) / 0.3, (b - t) / 0.3)
    plan[f] = p
json.dump(plan, open(A.ra, 'w'))
print(len(plan), 'khung;', sum(1 for f in F if zf(idx[f] / 30) > 0), 'khung có phóng to ->', A.ra)
