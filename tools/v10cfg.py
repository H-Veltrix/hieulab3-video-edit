#!/usr/bin/env python3
"""Video @hieulab3: "Phòng Agent tự trả lời khách trong hội nhóm — làm tay vs Agent" (Mẫu 1, ảnh thật, số đếm chạy, bảng so sánh).
Dùng: python3 v10cfg.py [all|graphics|final]"""
import os, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vlib3 as vlib
import v5cfg
from v5cfg import m1, tag, CSS
import stills

HOME = os.path.expanduser('~')
SCR = os.path.dirname(vlib.TOOLS)
P3 = os.path.join(SCR, 'p3'); P7 = os.path.join(SCR, 'p7'); IMG = os.path.join(P7, 'img'); CL = os.path.join(P7, 'clips')
OUTDIR = v5cfg.OUTDIR
BAN = os.path.join(SCR, 'tu-lieu', 'banner-that')  # ảnh banner thật của bạn (không kèm trong gói)
SRC = {'D': f'{HOME}/Downloads/IMG_1399.MOV', 'F': f'{HOME}/Movies/CapCut/1203 (2).mov'}
PIP = dict(face=os.path.join(P3, 'face_all'), mask=os.path.join(P3, 'mask_all'), t0=0.0, n=2623)

CSS10 = CSS + r"""
.hk{position:absolute;left:30px;right:30px;top:118px;text-align:center}
.hk .ha{font-size:80px;font-weight:900;font-stretch:72%;line-height:1.02;color:#fff;letter-spacing:-.5px}
.hk .ha .r{color:#FF6B5E}
.hk .hb{display:inline-block;margin-top:16px;background:#E8C547;color:#1C1B10;font-size:80px;font-weight:900;font-stretch:72%;line-height:1.02;
       letter-spacing:-.5px;padding:8px 26px 14px;border-radius:18px;box-shadow:0 12px 30px rgba(0,0,0,.45)}
.st{position:absolute;left:452px;bottom:318px;display:flex;gap:24px}
.st .vb{width:12px;border-radius:6px;background:#E8C547;flex:none;margin:8px 0}
.st .lb{font-size:40px;font-weight:800;color:#E8C547;letter-spacing:.5px;text-shadow:0 3px 14px rgba(0,0,0,.6)}
.st .nm{font-size:176px;font-weight:900;font-stretch:70%;line-height:.9;color:#fff;text-shadow:0 6px 26px rgba(0,0,0,.65);white-space:nowrap}
.st .un{font-size:64px;font-weight:800;color:#E8C547;margin-left:14px;font-stretch:80%}
.stamp{position:absolute;right:60px;top:300px;transform:rotate(-6deg);border:7px solid #E8C547;border-radius:28px;padding:10px 30px 14px;
       color:#E8C547;font-size:90px;font-weight:900;font-stretch:72%;letter-spacing:2px;background:rgba(10,10,12,.6);box-shadow:0 18px 40px rgba(0,0,0,.45)}
.cta{position:absolute;left:60px;right:60px;top:330px;text-align:center}
.cta .a1{font-size:60px;font-weight:800;font-stretch:75%;color:#fff;text-shadow:0 3px 14px rgba(0,0,0,.6)}
.cta .a2{display:inline-block;margin-top:12px;font-size:88px;font-weight:900;font-stretch:72%;background:#E8C547;color:#1C1B10;
         padding:8px 28px 12px;border-radius:20px;box-shadow:0 14px 34px rgba(0,0,0,.45)}
.th{position:absolute;top:150px;left:40px;right:40px;display:flex;gap:12px;align-items:flex-end}
.th .c0{width:170px;flex:none}
.th .c1,.th .c2{font-size:50px;font-weight:900;font-stretch:74%;text-align:center;padding:10px 0 12px;border-radius:18px}
.th .c1{width:380px;background:rgba(255,107,94,.18);color:#FF8A80;border:3px solid rgba(255,107,94,.5)}
.th .c2{flex:1;background:#E8C547;color:#1C1B10}
.tr{position:absolute;left:40px;right:40px;height:118px;display:flex;gap:12px}
.tr .c0{width:170px;flex:none;display:flex;align-items:center;font-size:34px;font-weight:800;color:#E8C547;line-height:1.1;background:rgba(12,14,19,.88);border-radius:18px;padding:0 16px;box-sizing:border-box}
.tr .c1,.tr .c2{display:flex;align-items:center;padding:0 22px;border-radius:18px;font-size:31px;font-weight:700;line-height:1.22;box-sizing:border-box}
.tr .c1{width:380px;background:rgba(40,22,24,.86);color:#FFC9C4;border:2px solid rgba(255,107,94,.35)}
.tr .c2{flex:1;background:rgba(26,30,22,.88);color:#fff;border:2px solid rgba(232,197,71,.55)}
"""

def hook():
    return ('<body><div class="hk"><div class="ha"><span class="r">HỌ:</span> “IB ZALO 09XX”</div>'
            '<div class="hb">MÌNH: BANNER RIÊNG<br>CHO TỪNG KHÁCH</div></div></body>')

def stat(label, num, unit):
    return (f'<body><div class="st"><div class="vb"></div><div><div class="lb">{html.escape(label)}</div>'
            f'<div class="nm">{num}<span class="un">{html.escape(unit)}</span></div></div></div></body>')

def stamp(t): return f'<body><div class="stamp">{html.escape(t)}</div></body>'

def cta(a1, a2): return f'<body><div class="cta"><div class="a1">{html.escape(a1)}</div><div class="a2">{html.escape(a2)}</div></div></body>'

ROWS = [('Tìm khách', 'Tự lướt từng nhóm, dễ bỏ sót', 'Mỗi giờ tự quét 8 nhóm'),
        ('Đọc bài', 'Hàng giờ mỗi ngày', '253 bài/ngày, tự lọc 238 bài rác'),
        ('Bình luận', '“ib zalo 09xx” giống hàng chục người', 'Câu trả lời đúng nhu cầu từng khách'),
        ('Hình ảnh', 'Không có', 'Banner riêng, 3 mẫu, chấm điểm chọn mẫu tốt nhất'),
        ('Tốc độ', 'Tới khi bài đã 20 bình luận', '13 phút từ lúc phát hiện'),
        ('Kiểm tra', 'Không ai soát', 'Agent Kiểm soát rà lỗi, sửa đến khi đạt')]

def table_head():
    return '<body><div class="th"><div class="c0"></div><div class="c1">LÀM TAY</div><div class="c2">PHÒNG AGENT</div></div></body>'

def table_row(i):
    lab, a, b = ROWS[i]
    return (f'<body><div class="tr" style="top:{262 + i * 130}px"><div class="c0">{html.escape(lab)}</div>'
            f'<div class="c1">{html.escape(a)}</div><div class="c2">{html.escape(b)}</div></div></body>')

def table_all():
    return ('<body>' + table_head()[6:-7] + ''.join(table_row(i)[6:-7] for i in range(len(ROWS))) + '</body>')

# ------------------------------------------------------------------ đoạn ảnh tĩnh có chuyển động
def I(n): return os.path.join(IMG, n)
CLIPS = {  # khoá: (ảnh, k0, k1, top)
    'Khook': (I('i10h.png'), (592, 600, 700), (580, 590, 660), 440),
    'Koth':  (I('i10b.png'), (520, 560, 560), (505, 640, 500), 200),
    'Kagt':  (I('i10b.png'), (570, 520, 700), (570, 560, 600), 200),
    'K09':   (I('i09b.png'), (392, 500, 784), (392, 525, 730), 200),
    'K10p':  (I('i10b.png'), (590, 470, 700), (520, 650, 500), 200),
    'K01':   (I('i01.png'), (752, 470, 700), (700, 450, 570), 200),
    'K02':   (I('i02p.png'), (752, 470, 700), (740, 440, 640), 200),
    'K04a':  (I('i04.png'), (740, 560, 700), (575, 560, 520), 200),
    'K04b':  (I('i04.png'), (905, 560, 540), (910, 600, 480), 200),
    'K04r':  (I('i04.png'), (580, 620, 560), (575, 850, 440), 200),
    'K05':   (I('i05.png'), (740, 340, 700), (575, 420, 400), 200),
    'K06':   (I('i06.png'), (762, 471, 660), (720, 446, 560), 200),
    'K07':   (I('i07.png'), (600, 520, 560), (595, 520, 440), 200),
    'K05z':  (I('i05.png'), (570, 450, 420), (568, 470, 300), 200),
    'K03':   (I('i03.png'), (752, 470, 700), (752, 470, 620), 200),
    'K08':   (I('i08.png'), (740, 520, 700), (575, 600, 420), 200),
    'K03d':  (I('i03.png'), (752, 471, 680), (752, 420, 520), 200),
    'Kpost': (I('i10b.png'), (570, 520, 680), (470, 560, 520), 200),
    'Ktab':  (I('i10d.png'), (600, 470, 700), (600, 470, 640), 200),
}
MONT = ['1871234337410057_mau-b.png', '2238443523405239_mau-b.png', '2237528413496750_mau-b.png', '2651413798656559_mau-b.png',
        '30578500395071751_mau-b.png', '30590556387199485_mau-b.png', '3218597471815713_mau-b.png', '3218583458483781_mau-b.png']

def countup(O, src, a, b, label, final, unit, n=9, first=0.35, step=0.06):
    vals = [0] + sorted({max(1, round(final * (1 - (1 - i / n) ** 2))) for i in range(1, n + 1)})
    if vals[-1] != final: vals.append(final)
    t = a
    for j, v in enumerate(vals):
        d = first if j == 0 else step
        last = j == len(vals) - 1
        kind = 'cap_i' if j == 0 else ('cap_o' if last else 'cap_n')
        O.append((src, t, b if last else round(t + d, 3), kind, stat(label, v, unit)))
        t = round(t + d, 3)

def make():
    O = []
    def cap(src, a, b, body, kind='cap'): O.append((src, a, b, kind, body))
    def demo(k, v_in=0.0, live=False): return dict(kind='demo', bgv=dict(vsrc=k, v_in=v_in, z=1.0), live=live)
    segs = [('D', 374.30, 383.20), ('D', 232.80, 239.40), ('D', 240.85, 248.35), ('D', 277.45, 283.60), ('F', 20.25, 34.62),
            ('D', 183.75, 191.50), ('D', 165.05, 176.30), ('D', 394.98, 397.25), ('D', 401.74, 405.70), ('D', 356.10, 364.00),
            ('F', 35.10, 40.55), ('F', 48.30, 53.52)]
    plan = [
        ('D', 374.30, 376.30, demo('Khook')),                 # 2 giây đầu: so sánh thật, chữ to, mặt góc trái
        ('D', 376.30, 379.00, demo('Koth')),
        ('D', 379.00, 383.20, demo('Kagt')),
        ('D', 232.80, 235.80, demo('K09')),                   # nỗi đau
        ('D', 235.80, 239.40, demo('K10p')),
        ('D', 240.85, 244.60, demo('K01')),                   # agent tìm khách + số đếm
        ('D', 244.60, 248.35, demo('K02')),
        ('D', 277.45, 280.50, demo('K04a')),
        ('D', 280.50, 283.60, demo('K04b')),
        ('F', 20.25, 23.60, demo('K04r', live=True)),         # TRỌNG TÂM: trả lời riêng từng khách (mặt nói thật)
        ('F', 23.60, 27.00, demo('K05', live=True)),
        ('F', 27.00, 30.80, demo('K06', live=True)),
        ('F', 30.80, 34.62, demo('K07', live=True)),
        ('D', 183.75, 187.75, demo('Kban')),                  # chèn nhanh banner thật
        ('D', 187.75, 191.50, demo('K05z')),
        ('D', 165.05, 170.50, demo('K03')),                   # kiểm soát
        ('D', 170.50, 176.30, demo('K08')),
        ('D', 394.98, 397.25, demo('K03d')),                  # bạn chỉ bấm duyệt
        ('D', 401.74, 405.70, demo('Kpost')),                 # đã đăng, 13 phút
        ('D', 356.10, 364.00, demo('Ktab')),                  # bảng so sánh
        ('F', 35.10, 40.55, demo('Ktab', v_in=round(7.9 * 30) / 30, live=True)),
        ('F', 48.30, 53.52, dict(kind='face', z=1.08)),       # kết
    ]
    cap('D', 374.30, 376.30, hook())
    cap('D', 376.30, 379.00, m1('Người khác bình luận', 'Chỉ “ib zalo 09xx”', 'giống hệt nhau'))
    cap('D', 379.00, 383.20, m1('Agent của mình', 'Trả lời đúng ý khách', '+ banner riêng'))
    cap('D', 232.80, 235.80, m1('Khách đăng 1 bài', 'Cần video AI', 'dưới 4 phút'))
    cap('D', 235.80, 239.40, m1('Làm tay', 'Hàng chục người', 'vào “ib zalo”', 'Tới muộn: bài đã 20 bình luận'))
    countup(O, 'D', 240.85, 244.60, 'MỖI GIỜ TỰ QUÉT', 8, 'NHÓM', n=8)
    countup(O, 'D', 244.60, 248.35, '1 NGÀY ĐỌC', 253, 'BÀI')
    countup(O, 'D', 277.45, 280.50, 'TỰ LỌC BỎ', 238, 'BÀI RÁC')
    countup(O, 'D', 280.50, 283.60, 'TÌM RA', 15, 'KHÁCH THẬT')
    cap('F', 20.25, 23.60, m1('Banner nhóm', 'Tự vào bài khách', 'trả lời từng người'))
    cap('F', 23.60, 27.00, m1('Mỗi khách', '3 mẫu banner', 'làm riêng'))
    cap('F', 27.00, 30.80, m1('Mỗi khách', '3 câu trả lời', 'chọn câu đúng ý'))
    cap('F', 30.80, 34.62, m1('Mẫu đã chọn', 'Banner riêng', 'cho từng khách'))
    cap('D', 183.75, 187.75, m1('Banner thật agent đã làm', 'Mỗi khách', 'một banner riêng'))
    cap('D', 187.75, 191.50, m1('Tự chấm điểm', 'Chọn mẫu 9/10', None))
    cap('D', 165.05, 170.50, m1('Kiểm soát', 'Có agent riêng', 'soi lỗi từng bài'))
    cap('D', 170.50, 176.30, m1('Kiểm soát', 'Sửa 4 vòng', 'mới cho đăng'))
    cap('D', 394.98, 397.25, m1('Bạn chỉ cần', 'Bấm DUYỆT', None))
    cap('D', 401.74, 405.70, stamp('ĐÃ ĐĂNG'))
    countup(O, 'D', 401.74, 405.70, 'PHÁT HIỆN → ĐĂNG', 13, 'PHÚT', n=7)
    # bảng so sánh: tiêu đề + 6 dòng hiện dần, sang đoạn mặt nói vẫn giữ nguyên bảng
    cap('D', 356.10, 364.00, table_head(), 'cap_i')
    for i in range(len(ROWS)):
        cap('D', round(356.5 + i * 1.15, 2), 364.00, table_row(i), 'cap_i')
    cap('F', 35.10, 40.55, table_all(), 'cap_o')
    cap('F', 48.30, 53.52, cta('COMMENT ĐỂ NHẬN MIỄN PHÍ', '“XIN PHÒNG AGENT” 👇'))
    tot = sum(round((b - a) * 30) for _, a, b in segs) / 30
    O.insert(0, ('*', 2.0, tot, 'cap', tag('PHÒNG AGENT · <b>MIỄN PHÍ</b>')))
    src = dict(SRC); src.update({k: os.path.join(CL, f'{k}.mp4') for k in list(CLIPS) + ['Kban']})
    return dict(name='lt', build=os.path.join(SCR, 'lam_tay_v1'),
                final=os.path.join(OUTDIR, 'Phong_Agent_Lam_Tay_vs_Agent.mp4'),
                src=src, segments=segs, plan=plan, overlays=O, il={}, pip=PIP, css=CSS10,
                hits=[('D', 232.80), ('D', 240.85), ('F', 20.25), ('D', 165.05), ('D', 356.10)],
                face_pool=[(0.5, 20.0), (65.0, 87.0), (41.0, 48.2), (53.6, 58.2)])

def make_clips(V):
    os.makedirs(CL, exist_ok=True)
    need = {}
    for (src, a, b, p) in V['plan']:
        k = p.get('bgv', {}).get('vsrc')
        if k and k.startswith('K'):
            need[k] = max(need.get(k, 0), p['bgv']['v_in'] + (b - a) + 0.4)
    for k, d in need.items():
        if k == 'Kban':
            stills.montage([os.path.join(BAN, f) for f in MONT], V['src'][k], each=d / len(MONT))
        else:
            img, k0, k1, top = CLIPS[k]
            stills.make_clip(img, V['src'][k], d, k0, k1, top=top)

if __name__ == '__main__':
    step = sys.argv[1] if len(sys.argv) > 1 else 'all'
    V = make()
    if step in ('all', 'clips'):
        make_clips(V)
        if step == 'clips':
            sys.exit(0)
    vlib.Video(V).build(step)
