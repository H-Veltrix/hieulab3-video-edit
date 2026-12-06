#!/usr/bin/env python3
"""MẪU cấu hình một video @hieulab3. Chép file này thành tools/<ten_video>.py rồi sửa 5 chỗ có dấu ### SỬA.
Dùng: python3 -I tools/<ten_video>.py [all|graphics|final]
  all      : dựng cảnh + chữ + âm thanh + xuất
  graphics : chỉ vẽ lại chữ/nhãn (nhanh, dùng khi sửa chữ)
  final    : chỉ ghép lại bản cuối (sau khi chèn cảnh chuyển động vào base.mp4)
"""
import os, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vlib3 as vlib
import v5cfg
import v16cfg as V          # kiểu chữ iPhone: V.CSSN, V.m1n, V.ctaN, V.chip, V.GRAD_L
E = html.escape

### SỬA 1: tên video, nơi làm việc, nơi xuất
TEN = 'video_mau'
WORK = os.environ.get('VIDEO_WORK', os.path.expanduser('~/Movies/hieulab3-lam-viec'))
FINAL = os.path.join(v5cfg.OUTDIR, 'Video_Mau_916.mp4')

### SỬA 2: file gốc. N = clip mặt nói (bản CapCut đã làm đẹp nếu có). Thêm B, C… cho quay màn hình / video demo.
SRC = {'N': os.path.expanduser('~/Movies/CapCut/clip_mat.mov')}
# Khung mặt góc trái: chạy tools/tach_mat.sh <clip N> <WORK>/<TEN>_mat  rồi điền n = số khung in ra.
MAT = os.path.join(WORK, f'{TEN}_mat')
PIP = dict(face=os.path.join(MAT, 'face_all'), mask=os.path.join(MAT, 'mask_all'), t0=0.0, n=0)

CSS = V.CSS13 + V.CSSN + r"""
.chl{position:absolute;right:44px;top:108px;font-size:23px;font-weight:600;padding:8px 18px 9px;border-radius:999px;background:#1F9D55;color:#fff}
"""
# Lưu ý: CSS của bộ dựng đã dùng các tên lớp .ok .hl .bx .t .a .b .line .tag … — lớp mới phải đặt tên khác để khỏi vỡ bố cục.

### SỬA 3: câu mở đầu (2 giây đầu) — dòng nhỏ + hộp vàng, chữ thường, ngắn
def hook():
    return ('<body><div class="nhk" style="top:150px"><div class="a">Dòng nhỏ gây tò mò</div>'
            '<div class="b">Kết quả nói trước</div></div></body>')
def foot(label, l1, l2=None): return V.m1n(label, l1, l2, where='face')    # chữ Mẫu 1 dưới, khi cảnh là mặt
def side(label, l1, l2=None): return V.m1n(label, l1, l2, where='right')   # chữ Mẫu 1 bên phải khung mặt nhỏ
def chip(t): return f'<body><div class="chl">{E(t)}</div></body>'         # nhãn xanh góc phải: "✓ Ảnh thật", "✓ Live thật"

def make():
    O = []
    def cap(src, a, b, body, kind='cap'): O.append((src, a, b, kind, body))
    face = lambda z=1.0: dict(kind='face', z=z)                           # mặt toàn khung; z=1.08 để đổi nhịp
    def demo(src, v_in, speed=1.0, live=False, z=1.0, cy=0.45, grad=None):
        """Cảnh cắt sang video khác (quay màn hình/demo) trong lúc vẫn nghe tiếng N.
        live=True: có khung mặt góc trái; noface: không. speed>1 = tua nhanh (ghi rõ 'đã tua nhanh')."""
        return dict(kind='demo', bgv=dict(vsrc=src, v_in=v_in, z=z, cy=cy, speed=speed), noface=not live, live=live, grad=grad or V.GRAD_L)

    ### SỬA 4: đoạn giữ lại (nguồn, giây đầu, giây cuối) — cắt chào hỏi, im lặng, câu lặp. Lấy mốc từ tools/nghe_chu.sh
    segs = [('N', 0.50, 8.00), ('N', 8.40, 15.00)]
    # cảnh hình cho từng khúc (phải phủ kín đúng các đoạn trên, cùng nguồn tiếng)
    plan = [('N', 0.50, 2.50, face(1.08)),
            ('N', 2.50, 8.00, face()),
            ('N', 8.40, 15.00, face(1.08))]

    ### SỬA 5: chữ trên video (nguồn, giây đầu, giây cuối, nội dung) — dùng đúng lời người nói, không bịa số
    cap('N', 0.50, 2.50, hook())
    cap('N', 2.50, 8.00, foot('Nhãn nhỏ', 'Dòng chính', 'dòng vàng'))
    cap('N', 8.40, 12.00, foot('Nhãn nhỏ', 'Dòng chính', 'dòng vàng'))
    cap('N', 12.00, 15.00, V.ctaN('Muốn nhận cái này?', 'Comment “từ khóa” 👇'))
    return dict(name=TEN, build=os.path.join(WORK, TEN), final=FINAL,
                src=SRC, segments=segs, plan=plan, overlays=O, il={}, pip=PIP, css=CSS,
                hits=[('N', 2.50)])          # tiếng "tách" nhẹ ở chỗ đổi cảnh lớn

if __name__ == '__main__':
    vlib.Video(make()).build(sys.argv[1] if len(sys.argv) > 1 else 'all')
