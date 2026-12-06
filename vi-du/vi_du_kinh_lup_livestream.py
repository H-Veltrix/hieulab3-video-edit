#!/usr/bin/env python3
"""Video @hieulab3: "Tặng cả nhà AI tự livestream 24/24 — trả lời bình luận ngay trong live" (05/12/2026).
Lời: 1205(1).mov (mặt). Cảnh thật: 1205(2).mov (live trực tiếp của Nhân vật AI, bình luận thật + Nhân vật AI trả lời), IMG_1518.MOV (live trên máy tính).
Dùng: python3 cfg22.py [all|graphics|final]"""
import os, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vlib3 as vlib
import v5cfg
import v16cfg as V
E = html.escape
SCR = os.path.dirname(vlib.TOOLS); P22 = os.path.join(SCR, 'p22')
HOME = os.path.expanduser('~')
SRC = {'N': f'{HOME}/Movies/CapCut/1205(1).mov', 'L': os.path.join(P22, 'Lz.mp4'), 'M': f'{HOME}/Downloads/IMG_1518.MOV'}
PIP = dict(face=os.path.join(P22, 'face_all'), mask=os.path.join(P22, 'mask_all'), t0=0.0, n=1614)
# che tên + ảnh đại diện người bình luận trong bản quay live (toạ độ khung gốc 1440x2560, rộng để theo kịp tay cầm điện thoại)
BX, BY, BW, BH = 230, 1110, 900, 920
PRE_L = (f"split=2[lm][lc];[lc]crop={BW}:{BH}:{BX}:{BY},gblur=sigma=34:steps=3[lb];[lm][lb]overlay={BX}:{BY}")

CSS22 = V.CSS13 + V.CSSN + r"""
.chl{position:absolute;right:44px;top:108px;font-size:23px;font-weight:600;padding:8px 18px 9px;border-radius:999px;background:#1F9D55;color:#fff}
.cp{position:absolute;left:110px;top:830px;width:860px;min-height:700px;background:rgba(255,255,255,.97);border-radius:30px;padding:22px 26px 16px;box-sizing:border-box;
    box-shadow:0 26px 60px rgba(0,0,0,.5);color:#0F172A}
.cp .hd{display:flex;align-items:center;gap:10px;font-size:25px;font-weight:700;color:#475569;margin-bottom:6px}
.cp .lk{background:#1F9D55;color:#fff;font-size:22px;font-weight:700;padding:5px 14px;border-radius:999px}
.cp .sm{font-size:21px;font-weight:500;color:#94A3B8;margin-left:auto}
.cm{display:flex;gap:14px;align-items:flex-start;margin:12px 0}
.cm .av{width:52px;height:52px;border-radius:50%;background:linear-gradient(135deg,#CBD5E1,#94A3B8);filter:blur(3px);flex:none}
.cm .cb{white-space:normal;background:#F1F5F9;border-radius:22px;padding:10px 18px 12px}
.cm.dim{opacity:.4;margin:6px 0}.cm.dim .ct{font-size:24px}.cm.dim .nm{display:none}.cm.dim .av{width:34px;height:34px}
.cm .nm{width:130px;height:16px;border-radius:8px;background:#CBD5E1;filter:blur(2.5px);margin:4px 0 8px}
.cm .ct{font-size:32px;font-weight:600;letter-spacing:-.3px;line-height:1.2}
.cm.hy .cb{background:#FDF3C4;border:4px solid #E8C547}
.rp{display:flex;gap:14px;margin:14px 0 6px 40px}
.rp .av{width:52px;height:52px;border-radius:50%;background:#2563EB;color:#fff;font-size:21px;font-weight:800;display:flex;align-items:center;justify-content:center;flex:none}
.rp .cb{flex:1;min-width:0;white-space:normal;background:#EFF6FF;border:3px solid #2563EB;border-radius:22px;padding:12px 18px}
.rp .cn{font-size:22px;font-weight:700;color:#1D4ED8;margin-bottom:6px}
.rp .ct{font-size:29px;font-weight:600;line-height:1.28;letter-spacing:-.3px}
.bcard{position:absolute;right:40px;top:300px;width:600px;background:rgba(255,255,255,.97);border-radius:28px;padding:18px 22px 16px;box-sizing:border-box;
       box-shadow:0 24px 56px rgba(0,0,0,.5);color:#0F172A}
.bcard .lk{display:inline-block;background:#1F9D55;color:#fff;font-size:22px;font-weight:700;padding:5px 14px;border-radius:999px;margin-bottom:6px}
.top1{position:absolute;left:60px;top:170px;width:960px}
"""
COMM = ['Giá bao nhiêu vậy shop', 'Có cafe không em', 'Bên mình có trà không', 'Shop giao hàng trong bao lâu', 'Shop ở đâu vậy']
def cm(t, hl=False, dim=False):
    return f'<div class="cm{" hy" if hl else ""}{" dim" if dim else ""}"><div class="av"></div><div class="cb"><div class="nm"></div><div class="ct">{E(t)}</div></div></div>'
def panel(n=5, hl=False, reply=0):
    """Khung tin nhắn dạng A: cột bình luận thật trong live phóng to (tên + ảnh đã che), tô vàng câu Nhân vật AI trả lời."""
    hd = ('<div class="hd"><span class="lk">✓ Bình luận thật trong live</span><span class="sm">tên đã che</span></div>' if not reply else
          '<div class="hd"><span class="lk">✓ Trả lời thật</span><span class="sm">Nhân vật AI nói trong live</span></div>')
    if reply:
        body = ''.join(cm(c, j == 4, j < 4) for j, c in enumerate(COMM))
        t = 'Dạ, Shop có văn phòng trưng bày sản phẩm ở <địa chỉ shop>, nhà máy ở Phú Thọ ạ.'
        if reply >= 2: t += ' Đặt hàng thì bạn nhắn tin trực tiếp cho fanpage nhé.'
        body += f'<div class="rp"><div class="av">AI</div><div class="cb"><div class="cn">Nhân vật AI · nhân vật AI trả lời bằng giọng nói</div><div class="ct">{E(t)}</div></div></div>'
    else:
        body = ''.join(cm(c, hl and j == 4) for j, c in enumerate(COMM[:n]))
    return f'<body><div class="cp">{hd}{body}</div></body>'
def bcard():
    """Khung tin nhắn dạng B: thẻ bình luận thật bật lên góc trên phải (khác vị trí/hướng với khung A)."""
    return f'<body><div class="bcard"><span class="lk">✓ Bình luận thật</span>{cm(COMM[4])}</div></body>'
def hook():
    return ('<body><div class="nhk" style="top:150px"><div class="a">Đang trả lời bình luận thật</div>'
            '<div class="b">Tặng bạn AI tự livestream 24/24</div></div></body>')
def top(label, l1, l2=None):
    t = E(l1) + (f'<br><span class="y">{E(l2)}</span>' if l2 else '')
    return (f'<body><div class="nm1 top1"><div class="vb"></div><div><div class="lb">{E(label)}</div>'
            f'<div class="tt" style="font-size:50px">{t}</div></div></div></body>')
def foot(label, l1, l2=None): return V.m1n(label, l1, l2, where='face')
def side(label, l1, l2=None): return V.m1n(label, l1, l2, where='right')
def chip(t): return f'<body><div class="chl">{E(t)}</div></body>'

def make():
    O = []
    def cap(src, a, b, body, kind='cap'): O.append((src, a, b, kind, body))
    face = lambda z=1.0: dict(kind='face', z=z)
    def lv(v_in=None, z=1.0):
        bg = dict(vsrc='L', z=z)
        if v_in is not None: bg['v_in'] = v_in
        return dict(kind='demo', bgv=bg, noface=True, grad=vlib.GRAD_M1)
    def mv(v_in=None, live=False):
        bg = dict(vsrc='M', z=1.15, cx=0.5, cy=0.45)
        if v_in is not None: bg['v_in'] = v_in
        return dict(kind='demo', bgv=bg, noface=not live, live=live, grad=vlib.GRAD_M1)
    segs = [('N', 0.33, 7.06), ('N', 7.60, 10.94), ('N', 11.50, 14.88), ('N', 15.28, 24.31), ('N', 24.90, 27.25),
            ('L', 0.30, 10.00), ('L', 15.60, 30.75), ('M', 0.00, 7.40),
            ('N', 30.87, 35.38), ('N', 35.70, 46.51), ('N', 46.82, 53.60)]
    plan = [('N', 0.33, 2.33, lv(23.5)),                  # 2 giây đầu: live thật, bình luận thật + Nhân vật AI
            ('N', 2.33, 7.06, face()), ('N', 7.60, 10.94, face(1.08)), ('N', 11.50, 14.88, face()),
            ('N', 15.28, 17.95, face(1.08)), ('N', 17.95, 24.31, face()), ('N', 24.90, 27.25, face(1.08)),
            ('L', 0.30, 10.00, lv()), ('L', 15.60, 30.75, lv()), ('M', 0.00, 7.40, mv()),
            ('N', 30.87, 35.38, face()), ('N', 35.70, 37.00, face(1.08)), ('N', 37.00, 44.00, mv(7.4, live=True)),
            ('N', 44.00, 46.51, face(1.08)), ('N', 46.82, 53.60, face())]
    # mở đầu
    cap('N', 0.33, 2.33, hook())
    # mặt
    cap('N', 2.33, 7.06, foot('Tặng cả nhà', 'AI tự livestream 24/24', 'không biết mệt'))
    cap('N', 7.60, 10.94, foot('AI livestream', 'Giới thiệu sản phẩm', 'đúng nhu cầu'))
    cap('N', 11.50, 14.88, foot('AI livestream', 'Cảm xúc luôn giữ', 'không bao giờ thay đổi'))
    cap('N', 15.28, 17.95, foot('AI livestream', 'Trả lời bình luận', 'cực nhanh'))
    cap('N', 16.10, 17.95, bcard())                               # KHUNG B: bình luận thật
    cap('N', 17.95, 24.31, V.ctaN('Muốn nhận con AI này?', 'Comment “xin AI livestream” 👇'))
    cap('N', 24.90, 27.25, foot('Xem thử', 'Đây là', 'bản demo'))
    # live thật của Nhân vật AI — KHUNG A: cột bình luận thật lần lượt hiện, tô vàng, rồi câu trả lời thật
    cap('L', 0.30, 10.00, top('Live thật', 'AI đã trả lời bình luận', 'trả lời chuẩn xác'))
    cap('L', 3.00, 8.40, chip('✓ Bình luận thật · tên đã che'))      # lúc phóng to vào cột chat
    cap('L', 15.60, 20.40, top('Live thật', 'Nhân vật AI xin phép trả lời', 'bình luận của một bạn'))
    cap('L', 20.40, 28.00, top('Nhân vật AI trả lời bằng giọng nói', 'Dạ, có văn phòng trưng bày ở Hà Nội', 'nhà máy ở Phú Thọ ạ'))
    cap('L', 28.00, 30.75, top('Nhân vật AI trả lời bằng giọng nói', 'Đặt hàng thì nhắn tin', 'trực tiếp cho fanpage nhé'))
    cap('L', 23.10, 29.40, chip('✓ Bình luận thật · tên đã che'))
    # live trên máy tính
    cap('M', 0.00, 7.40, chip('✓ Live thật trên Facebook'))
    cap('M', 0.00, 7.40, foot('Live thật', 'AI đang livestream', 'trực tiếp sản phẩm'))
    # nhiều trang cùng lúc
    cap('N', 30.87, 35.38, foot('Dùng hằng ngày', 'Áp dụng trực tiếp', 'để livestream mỗi ngày'))
    cap('N', 35.70, 37.00, foot('Dùng hằng ngày', 'Áp dụng trực tiếp', 'để livestream mỗi ngày'))
    cap('N', 37.00, 44.00, chip('✓ Live thật'))
    cap('N', 37.00, 44.00, side('Cùng một lúc', '10 nhân vật · 10 trang', 'khác nhau'))
    cap('N', 44.00, 46.51, foot('Cùng một lúc', '10 ngành hàng', 'vận hành cùng lúc'))
    cap('N', 46.82, 49.70, foot('Nhân viên AI', 'Không bao giờ', 'xin nghỉ việc'))
    cap('N', 49.70, 53.60, V.ctaN('Tặng cả nhà', 'Comment “xin AI livestream” 👇'))
    return dict(name='tanglive22', build=os.path.join(SCR, 'tang_ai_live_v1'),
                final=os.path.join(v5cfg.OUTDIR, 'Tang_AI_Tu_Livestream_24_24_916.mp4'),
                src=SRC, segments=segs, plan=plan, overlays=O, il={}, pip=PIP, css=CSS22,
                hits=[('N', 2.33), ('L', 0.30), ('M', 0.00)])

if __name__ == '__main__':
    vlib.Video(make()).build(sys.argv[1] if len(sys.argv) > 1 else 'all')
