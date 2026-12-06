#!/usr/bin/env python3
"""Video @hieulab3: trang cho người làm bất động sản — nhập địa chỉ lô đất, tự tìm vị trí, AI dựng nhà mô phỏng (05/12/2026).
Lời: 1205(3).mov (mặt). Cảnh thật: JhyrqCCXmUcLQ-zaefSCcw.MP4 (video demo do trang tạo, không tiếng).
Dùng: python3 cfg23.py [all|graphics|final]"""
import os, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vlib3 as vlib
import v5cfg
import v16cfg as V
E = html.escape
SCR = os.path.dirname(vlib.TOOLS); P23 = os.path.join(SCR, 'p23')
HOME = os.path.expanduser('~')
SRC = {'N': f'{HOME}/Movies/CapCut/1205(3).mov', 'B': f'{HOME}/Downloads/JhyrqCCXmUcLQ-zaefSCcw.MP4'}
PIP = dict(face=os.path.join(P23, 'face_all'), mask=os.path.join(P23, 'mask_all'), t0=0.0, n=1925)
CSS23 = V.CSS13 + V.CSSN + r"""
.chl{position:absolute;right:44px;top:108px;font-size:23px;font-weight:600;padding:8px 18px 9px;border-radius:999px;background:#1F9D55;color:#fff}
"""
def hook():
    return ('<body><div class="nhk" style="top:150px"><div class="a">Chỉ cần nhập địa chỉ lô đất</div>'
            '<div class="b">AI dựng nhà ngay trên đó</div></div></body>')
def foot(label, l1, l2=None): return V.m1n(label, l1, l2, where='face')
def side(label, l1, l2=None): return V.m1n(label, l1, l2, where='right')
def chip(t): return f'<body><div class="chl">{E(t)}</div></body>'

def make():
    O = []
    def cap(src, a, b, body, kind='cap'): O.append((src, a, b, kind, body))
    face = lambda z=1.0: dict(kind='face', z=z)
    def demo(v_in, speed=1.0, live=False, z=1.0, cy=0.45):   # video demo có sẵn chữ riêng ở trên/dưới -> để nguyên, không chồng mặt/chữ
        return dict(kind='demo', bgv=dict(vsrc='B', v_in=v_in, z=z, cy=cy, speed=speed), noface=not live, live=live, grad=V.GRAD_L)
    segs = [('N', 0.58, 13.83), ('N', 14.16, 18.99), ('N', 19.83, 21.09), ('N', 21.43, 33.12), ('N', 33.45, 44.93),
            ('N', 45.35, 58.68), ('N', 59.05, 63.37)]
    plan = [('N', 0.58, 2.58, demo(38.3, z=1.9, cy=0.43)),        # 2 giây đầu: nhà AI dựng xong trên lô đất (kết quả trước)
            ('N', 2.58, 8.30, face()), ('N', 8.30, 13.83, face(1.08)),
            ('N', 14.16, 18.99, face()), ('N', 19.83, 21.09, face(1.08)), ('N', 21.43, 26.00, face()),
            ('N', 26.00, 33.12, demo(0.5, 2.1)),                # tự tìm đúng vị trí lô đất (bản đồ) — tua nhanh 2,1 lần
            ('N', 33.45, 44.93, demo(17.5, 2.0)),               # bản demo: dựng nhà từng bước — tua nhanh 2 lần
            ('N', 45.35, 48.65, demo(38.0)),                    # nhà hoàn thiện trên lô đất
            ('N', 48.65, 53.45, face(1.08)), ('N', 53.45, 58.68, face()), ('N', 59.05, 63.37, face(1.08))]
    cap('N', 0.58, 2.58, hook()); cap('N', 0.58, 2.58, chip('✓ Video do trang tạo'))
    cap('N', 2.58, 8.30, foot('Làm bất động sản', 'Tìm vị trí lô đất, tìm ảnh', 'hay bế tắc'))
    cap('N', 8.30, 13.83, foot('Mỗi khi có khách', 'Biết vị trí rồi', 'vẫn bế tắc'))
    cap('N', 14.16, 18.99, foot('Giải pháp', 'Một trang phần mềm', 'giúp anh chị rất nhiều'))
    cap('N', 19.83, 26.00, foot('Cách dùng', 'Điền địa chỉ lô đất', 'có kích thước càng tốt'))
    cap('N', 26.00, 33.12, chip('✓ Video do trang tạo'))
    cap('N', 33.45, 48.65, chip('✓ Video do trang tạo · đã tua nhanh'))
    cap('N', 48.65, 53.45, foot('Trước đây', 'Làm video thế này', 'phải thuê rất nhiều tiền'))
    cap('N', 53.45, 58.68, foot('Bây giờ', 'Đã có một trang', 'tự làm được rồi'))
    cap('N', 59.05, 63.37, V.ctaN('Muốn dùng thử trang này?', 'Comment “xin link trang” 👇'))
    return dict(name='bds23', build=os.path.join(SCR, 'bds_dung_nha_v1'),
                final=os.path.join(v5cfg.OUTDIR, 'BDS_Nhap_Dia_Chi_AI_Dung_Nha_916.mp4'),
                src=SRC, segments=segs, plan=plan, overlays=O, il={}, pip=PIP, css=CSS23,
                hits=[('N', 2.58), ('N', 26.00), ('N', 33.45)])

if __name__ == '__main__':
    vlib.Video(make()).build(sys.argv[1] if len(sys.argv) > 1 else 'all')
