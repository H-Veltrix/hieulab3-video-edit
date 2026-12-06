#!/usr/bin/env python3
"""Bản 2 (tập trung lãi + dễ chơi). Video: kèm học viên giao dịch qua cuộc gọi Zalo (IMG_0805). Giữ 9 đoạn lời giảng hay, làm mờ tên/ảnh khách.
Dùng: python3 cfg19.py [all|graphics|final]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vlib3 as vlib
import v5cfg
import v16cfg as V   # chữ font iPhone: CSSN, m1n, chip
E = V.E
SCR = os.path.dirname(vlib.TOOLS); P19 = os.path.join(SCR, 'p19')
SRC = {'N': os.path.expanduser('~/Downloads/IMG_0805.MOV')}
GRAD_L = V.GRAD_L

# làm mờ tên khách (3 chỗ), ảnh đại diện, ảnh tài khoản của khách — toạ độ trên khung 1080x1920
BOX = [(0, 100, 260, 85), (330, 240, 230, 66), (845, 205, 235, 145), (505, 585, 190, 210), (5, 270, 225, 470)]
def blur_chain():
    ch = []; cur = '0bx'
    for j, (x, y, w, h) in enumerate(BOX):
        src = '' if j == 0 else f'[bx{j}]'
        ch.append(f"{src}split=2[bm{j}][bc{j}];[bc{j}]crop={w}:{h}:{x}:{y},gblur=sigma=18:steps=3[bb{j}];[bm{j}][bb{j}]overlay={x}:{y}[bx{j + 1}]")
    return ';'.join(ch)
# màn hình máy tính (y 60..1160) phóng đủ ngang ở trên; phần còn lại là nền mờ (không để đen)
PRE = (blur_chain() + f";[bx{len(BOX)}]split=2[za][zb];[za]crop=1080:1100:0:60,scale=360:480,crop=270:480,boxblur=6:2,scale=1080:1920,eq=brightness=-0.04:saturation=0.9[zbg];"
       "[zb]crop=1080:1100:0:60[ztop];[zbg][ztop]overlay=0:150")

CSS19 = V.CSS13 + V.CSSN + r"""
.hk3{position:absolute;left:40px;right:40px;top:150px;text-align:center}
.hk3 .a{font-size:40px;font-weight:600;letter-spacing:-.2px;text-shadow:0 2px 12px rgba(0,0,0,.7)}
.hk3 .b{display:inline-block;margin-top:12px;background:#E8C547;color:#1C1B10;font-size:56px;font-weight:700;letter-spacing:-.6px;padding:6px 24px 10px;border-radius:14px;box-shadow:0 8px 22px rgba(0,0,0,.4)}
.chatc{position:absolute;left:170px;top:300px;width:740px}
.chatc img{width:740px;display:block;border-radius:28px;border:5px solid #fff;box-shadow:0 30px 70px rgba(0,0,0,.55)}
.chatc .hlb{position:absolute;left:40px;top:322px;width:410px;height:186px;border:6px solid #E8C547;border-radius:22px;box-shadow:0 0 0 4px rgba(0,0,0,.15)}
.chatc .tg{position:absolute;left:0;right:0;top:-62px;text-align:center}
.chatc .tg span{display:inline-block;background:#1F9D55;color:#fff;font-size:26px;font-weight:700;padding:8px 18px;border-radius:999px}
.dim{position:absolute;inset:0;background:rgba(8,10,16,.45)}
"""
def hook():
    return ('<body><div class="hk3"><div class="a">Có mỗi chị lời được nhiều giá nhất</div>'
            '<div class="b">Được 20 giá là chốt luôn</div></div></body>')
def chat_real():
    img = os.path.join(P19, 'chat_real.png')
    return (f'<body><div class="dim"></div><div class="chatc"><div class="tg"><span>✓ Tin nhắn thật của học viên</span></div>'
            f'<img src="file://{img}"><div class="hlb"></div></div></body>')
def foot(label, l1, l2=None): return V.m1n(label, l1, l2, where='face')

def make():
    O = []
    def cap(a, b, body, kind='cap'): O.append(('N', a, b, kind, body))
    base = lambda: dict(kind='demo', bgv=dict(vsrc='N', z=1.0, pre=PRE), noface=True, grad=GRAD_L)
    # Bản 2: tập trung LÃI và DỄ CHƠI. Thứ tự: lãi trước (20 giá, 30–40 giá, lướt 1–2 giá), rồi dễ (có người kèm, vốn nhỏ, tập demo)
    segs = [('N', 0.00, 5.60), ('N', 10.25, 14.20), ('N', 128.00, 137.50), ('N', 44.20, 60.60),
            ('N', 94.40, 101.10), ('N', 104.60, 107.40), ('N', 166.00, 179.45), ('N', 318.90, 330.40), ('N', 369.40, 374.40)]
    plan = [(s, a, b, base()) for s, a, b in segs]
    cap(0.00, 5.60, hook()); cap(10.25, 14.20, hook())
    cap(10.25, 14.20, foot('Học viên mới · vòng thứ 2', 'Thấy lên', 'là chốt luôn'))
    cap(128.00, 137.50, foot('Điểm lời lớn', '30–40 giá', 'không có nhiều đâu'))
    cap(44.20, 60.60, foot('Cách ăn lãi', 'Lướt 1–2 giá', 'hoặc giữ lệnh dài'))
    cap(94.40, 107.40, foot('Mới tham gia · vòng thứ 2', 'Có người gọi điện', 'kèm luôn từng lệnh'))
    cap(166.00, 179.45, foot('Vốn 1.000', 'Chỉ nên 0.01–0.02', 'để an toàn'))
    cap(318.90, 330.40, foot('Tập bằng tài khoản demo', 'Không phải tiền thật', 'lời lỗ không lo'))
    cap(369.40, 374.40, foot('Dễ bắt đầu', 'Lúc rảnh', 'tự tập bằng demo cũng được'))
    for a, b in ((44.20, 60.60), (166.00, 179.45), (318.90, 330.40)):
        cap(a, b, V.chip('mh'))
    return dict(name='giaodich20', build=os.path.join(SCR, 'giao_dich_v2'),
                final=os.path.join(v5cfg.OUTDIR, 'Kem_hoc_vien_giao_dich_v2_lai_de_choi_916.mp4'),
                src=SRC, segments=segs, plan=plan, overlays=O, il={}, pip=dict(face='', mask='', t0=0.0, n=0), css=CSS19, hits=[])

if __name__ == '__main__':
    vlib.Video(make()).build(sys.argv[1] if len(sys.argv) > 1 else 'all')
