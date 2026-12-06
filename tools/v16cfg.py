#!/usr/bin/env python3
"""Video @hieulab3: "Phòng Agent làm thay bạn: đăng bài, làm ảnh, đi bình luận" — 9:16.
Lời: clip mặt 1204(1). Hình: quay màn hình điện thoại/máy tính (giao diện minh hoạ) + ảnh thật phần kết quả hội nhóm.
Dùng: python3 v13cfg.py [clips|graphics|all|final]"""
import os, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vlib3 as vlib
import v5cfg
from v5cfg import m1, tag
import stills
import v10cfg as L
from v14cfg import cam

HOME = os.path.expanduser('~')
SCR = os.path.dirname(vlib.TOOLS)
P8 = os.path.join(SCR, 'p8'); P9 = os.path.join(SCR, 'p9'); P10 = os.path.join(SCR, 'p10'); CL9 = os.path.join(P9, 'clips')
OUTDIR = v5cfg.OUTDIR
SRC = {'N': f'{HOME}/Movies/CapCut/1204(1).mov',
       'P': f'{HOME}/Downloads/phong-agent-man-hinh-dien-thoai-nhe.mp4',
       'C': f'{HOME}/Downloads/phong-agent-man-hinh2-may-tinh-nhe.mp4'}
for k in ('K11p', 'K03h', 'K05t', 'K04', 'Kban', 'Khook'):
    SRC[k] = os.path.join(CL9, f'{k}.mp4')
SRC['Khk'] = os.path.join(P10, 'clips', 'Khk.mp4')
SRC['Knavy'] = os.path.join(SCR, 'p14', 'Knavy.mp4')
SRC['Kblur'] = os.path.join(SCR, 'p18', 'Kblur.mp4')   # nền mờ sáng cho cảnh giao diện minh hoạ
PIP = dict(face=os.path.join(P9, 'face_all'), mask=os.path.join(P9, 'mask_all'), t0=0.0, n=4860)

CSS13 = L.CSS10 + r"""
.cta{top:270px!important}.cta .a1{font-size:54px!important}.cta .a2{font-size:70px!important;white-space:nowrap}
.chipr{position:absolute;right:44px;top:104px;font-size:28px;font-weight:800;padding:9px 20px 11px;border-radius:999px;letter-spacing:.3px}
.chipr.demo{background:rgba(255,255,255,.92);color:#5B4A00;border:2px solid #E8C547}
.chipr.real{background:#1F9D55;color:#fff}
.hk2{position:absolute;left:30px;right:30px;top:120px;text-align:center}
.hk2 .ha{font-size:70px;font-weight:900;font-stretch:72%;line-height:1.05;color:#fff;letter-spacing:-.3px;text-shadow:0 4px 18px rgba(0,0,0,.6)}
.hk2 .hb{display:inline-block;margin-top:16px;background:#E8C547;color:#1C1B10;font-size:86px;font-weight:900;font-stretch:72%;line-height:1.02;
         padding:8px 28px 14px;border-radius:18px;box-shadow:0 12px 30px rgba(0,0,0,.45)}
"""
CSSN = r"""
.nhk{position:absolute;left:40px;right:40px;top:132px;text-align:center}
.nhk .a{font-size:40px;font-weight:600;letter-spacing:-.2px;text-shadow:0 2px 12px rgba(0,0,0,.6)}
.nhk .b,.ncta .b{display:inline-block;margin-top:12px;background:#E8C547;color:#1C1B10;font-size:52px;font-weight:700;letter-spacing:-.6px;
       padding:6px 22px 9px;border-radius:14px;box-shadow:0 8px 22px rgba(0,0,0,.4)}
.nm1{position:absolute;display:flex;gap:16px}
.nm1 .vb{width:6px;border-radius:3px;background:#E8C547;flex:none;margin:3px 0}
.nm1 .lb{color:#E8C547;font-size:25px;font-weight:600;text-shadow:0 2px 10px rgba(0,0,0,.5)}
.nm1 .tt{font-weight:700;line-height:1.14;letter-spacing:-.6px;margin-top:6px;text-shadow:0 2px 12px rgba(0,0,0,.5)}
.nm1 .y{color:#E8C547}
.nm1 .bd{font-size:23px;font-weight:500;line-height:1.35;color:#e6e7ea;margin-top:8px;text-shadow:0 2px 10px rgba(0,0,0,.5)}
.ntag{position:absolute;left:44px;top:112px;background:rgba(10,10,12,.6);font-size:24px;font-weight:600;padding:8px 18px 9px;border-radius:999px;color:#fff}
.ntag b{color:#E8C547;font-weight:700}
.nchip{position:absolute;right:44px;top:108px;font-size:23px;font-weight:600;padding:8px 18px 9px;border-radius:999px}
.nchip.demo{background:rgba(255,255,255,.92);color:#5B4A00}.nchip.real{background:#1F9D55;color:#fff}
.ncta{position:absolute;left:60px;right:60px;top:290px;text-align:center}
.ncta .a{font-size:40px;font-weight:600;text-shadow:0 2px 12px rgba(0,0,0,.6)}
.nst{position:absolute;left:452px;bottom:340px;display:flex;gap:16px}
.nst .vb{width:6px;border-radius:3px;background:#E8C547;flex:none;margin:6px 0}
.nst .lb{font-size:25px;font-weight:600;color:#E8C547;text-shadow:0 2px 10px rgba(0,0,0,.5)}
.nst .nm{font-size:120px;font-weight:700;line-height:1.02;letter-spacing:-3px;white-space:nowrap;text-shadow:0 4px 18px rgba(0,0,0,.55)}
.nst .un{font-size:34px;font-weight:700;color:#E8C547;margin-left:12px;letter-spacing:-.3px}
.zhl{position:absolute;border:3px solid #E8C547;border-radius:8px;box-shadow:0 0 0 2px rgba(0,0,0,.25)}
.zpb{position:absolute;border:4px solid #E8C547;border-radius:8px;box-shadow:0 18px 44px rgba(0,0,0,.5)}
.ztp{position:absolute;left:0;width:1080px;border-top:2px solid rgba(255,255,255,.2);border-bottom:2px solid rgba(255,255,255,.2);box-shadow:0 18px 44px rgba(0,0,0,.45)}
.zch{position:absolute;background:#E8C547;color:#1C1B10;font-size:23px;font-weight:700;padding:6px 16px 8px;border-radius:999px;box-shadow:0 8px 20px rgba(0,0,0,.4)}
.nfr{position:absolute;left:13px;width:1054px;border-radius:6px;border:2px solid rgba(255,255,255,.22);box-shadow:0 24px 60px rgba(0,0,0,.55)}
"""
# Mẫu A (to hơn): cả màn hình máy tính ở trên + khung phóng to chỗ thao tác ở giữa; phần trống là nền mờ của chính bản quay
TOPY, PANX, PANY, PZW, PZH = 150, 10, 790, 1060, 600
ZW = 1240; ZH = round(ZW * PZH / PZW / 2) * 2             # vùng cắt trong bản quay 1920x1080
BLUR = 'scale=-2:480,crop=270:480,boxblur=5:2,scale=1080:1920,eq=brightness=-0.05:saturation=0.9'
def PCA(rx, ry):
    return (f"split=3[za0][za1][za2];[za0]{BLUR}[zbg];[za1]scale=1080:-2[ztop];"
            f"[za2]crop={ZW}:{ZH}:{rx}:{ry},scale={PZW}:{PZH}:flags=lanczos[zpan];"
            f"[zbg][ztop]overlay=0:{TOPY}[zo1];[zo1][zpan]overlay={PANX}:{PANY}")
PFB = ("split=2[zp0][zp1];[zp0]crop=1080:1440:0:0,scale=360:480,crop=270:480,boxblur=5:2,scale=1080:1920,eq=brightness=-0.05:saturation=0.9[zpb];"
       "[zp1]crop=1080:1440:0:0[zpt];[zpb][zpt]overlay=0:0")   # điện thoại: đủ ngang, phần dưới là nền mờ thay màu đen
FACE_A = dict(ffy=1120)
GRAD_L = os.path.join(os.path.dirname(vlib.GRAD_M1), 'grad_light.png')   # chuyển tối nhẹ: nền mờ vẫn hiện, không đen kịt
def zbox(rx, ry):
    k = 1080 / 1920
    return (f'<body><div class="ztp" style="top:{TOPY - 2}px;height:612px"></div>'
            f'<div class="zhl" style="left:{rx * k:.0f}px;top:{TOPY + ry * k:.0f}px;width:{ZW * k:.0f}px;height:{ZH * k:.0f}px"></div>'
            f'<div class="zpb" style="left:{PANX - 4}px;top:{PANY - 4}px;width:{PZW + 8}px;height:{PZH + 8}px"></div>'
            f'<div class="zch" style="left:34px;top:{PANY - 24}px">Phóng to chỗ đang thao tác</div></body>')
SCR_Y = 410                                   # Mẫu B: màn hình máy tính 1050x590 đặt giữa, chữ ở trên, mặt ở dưới giữa
PCB = f'scale=1050:-2,pad=1080:1920:15:{SCR_Y}:color=0x0E1117'
FACE_B = dict(ffs=0.5556, ffx=240, ffy=SCR_Y + 590 - 70)
E = html.escape
def hookN():
    return '<body><div class="nhk"><div class="a">Đăng bài · Làm ảnh · Bình luận</div><div class="b">1 Phòng Agent làm hết</div></div></body>'
def m1n(label, l1, l2=None, where='right', body=None):
    longest = max(len(l1), len(l2 or ''))
    if where == 'right':
        pos = 'left:452px;bottom:340px;width:580px'; fs = min(46, int(560 / (0.55 * longest)))
    else:
        pos = 'left:60px;bottom:340px;width:940px'; fs = min(58, int(900 / (0.55 * longest)))
    t = E(l1) + (f'<br><span class="y">{E(l2)}</span>' if l2 else '')
    b = f'<div class="bd">{E(body)}</div>' if body else ''
    return (f'<body><div class="nm1" style="{pos}"><div class="vb"></div><div><div class="lb">{E(label)}</div>'
            f'<div class="tt" style="font-size:{fs}px">{t}</div>{b}</div></div></body>')
def mtop(label, l1, l2=None):
    """Mẫu B: chữ ở trên màn hình máy tính + viền khung màn hình."""
    t = E(l1) + (f' <span class="y">{E(l2)}</span>' if l2 else '')
    return (f'<body><div class="nm1" style="left:60px;top:182px;width:960px"><div class="vb"></div><div><div class="lb">{E(label)}</div>'
            f'<div class="tt" style="font-size:52px">{t}</div></div></div><div class="nfr" style="top:{SCR_Y - 2}px;height:594px"></div></body>')
def tagN(): return '<body><div class="ntag">Phòng Agent · <b>Miễn phí</b></div></body>'
def ctaN(a1, a2): return f'<body><div class="ncta"><div class="a">{E(a1)}</div><div class="b">{E(a2)}</div></div></body>'
def statN(label, num, unit):
    return (f'<body><div class="nst"><div class="vb"></div><div><div class="lb">{E(label)}</div>'
            f'<div class="nm">{num}<span class="un">{E(unit)}</span></div></div></div></body>')
def countupN(O, src, a, b, label, final, unit, n=5, first=0.35, step=0.09):
    vals = [0] + sorted({max(1, round(final * (1 - (1 - i / n) ** 2))) for i in range(1, n + 1)})
    if vals[-1] != final: vals.append(final)
    t = a
    for j, v in enumerate(vals):
        d = first if j == 0 else step; last = j == len(vals) - 1
        kind = 'cap_i' if j == 0 else ('cap_o' if last else 'cap_n')
        O.append((src, t, b if last else round(t + d, 3), kind, statN(label, v, unit)))
        t = round(t + d, 3)
def chip(kind):
    t = {'demo': 'Giao diện minh hoạ', 'mh': 'Minh họa'}.get(kind, '✓ Ảnh thật')
    return f'<body><div class="nchip {"demo" if kind == "mh" else kind}">{t}</div></body>'
def hook():
    return ('<body><div class="hk2"><div class="ha">ĐĂNG BÀI · LÀM ẢNH · BÌNH LUẬN</div>'
            '<div class="hb">1 PHÒNG AGENT LÀM HẾT</div></div></body>')

# ảnh thật mở đầu: ảnh chế mặt người dùng, chừa dải tối phía trên cho chữ to
HOOK_CLIP = (os.path.join(P8, 'img', 'i10.png'), (465, 470, 640), (465, 480, 600), 440)
PFULL = 'crop=1080:1440:0:0,pad=1080:1920:0:0:color=0x0E1117'          # điện thoại: đủ chiều ngang, chỉ bỏ phụ đề in sẵn + thanh dưới
def PCW(cx): return f'scale=1600:-2,crop=1080:900:{max(0, min(520, round(cx * 1600 - 540)))}:0,pad=1080:1920:0:230:color=0x0E1117'  # máy tính: phóng to, cân giữa

def make():
    O = []
    def cap(src, a, b, body, kind='cap'): O.append((src, a, b, kind, body))
    def ph(v_in): return dict(kind='demo', bgv=dict(vsrc='P', v_in=v_in, z=1.0, pre=PFB), live=True, grad=GRAD_L)
    def pc(v_in, zr): return dict(kind='demo', bgv=dict(vsrc='C', v_in=v_in, z=1.0, pre=PCA(*zr)), live=True, zr=zr, grad=GRAD_L, **FACE_A)
    def ui(): return dict(kind='demo', bgv=dict(vsrc='Kblur', v_in=0.0, z=1.0), live=True, grad=GRAD_L)   # cảnh giao diện (ghép sau)
    def real(k, v_in=0.0): return dict(kind='demo', bgv=dict(vsrc=k, v_in=v_in, z=1.0), live=True)
    segs = [('N', 0.35, 12.90), ('N', 35.95, 56.05), ('N', 60.00, 74.00), ('N', 76.20, 87.25), ('N', 106.55, 111.50),
            ('N', 118.60, 135.25), ('N', 153.55, 159.40), ('N', 15.75, 19.45), ('N', 25.45, 31.25)]
    plan = [
        ('N', 0.35, 2.35, real('Khook')),                  # 2 giây đầu: so sánh thật + chữ to, mặt nói ngay
        ('N', 2.35, 5.95, ui()),                        # đăng bài
        ('N', 5.95, 8.65, ph(69.3)),                       # trả lời bình luận
        ('N', 8.65, 12.90, ph(65.6)),                      # vào hội nhóm bình luận
        ('N', 35.95, 39.60, ui()),                     # dạng 1: video có sẵn -> kho video
        ('N', 39.60, 42.10, ui()),                     # lên Reel
        ('N', 42.10, 47.10, ph(38.8)),                     # dạng 2: ảnh -> gõ lệnh
        ('N', 47.10, 53.00, ui()),  # các agent nhận việc
        ('N', 53.00, 56.05, ph(52.6)),                     # đạt -> lên fanpage
        ('N', 60.00, 74.00, ui()),     # ĐỒ HOẠ MÔ TẢ 1: chụp 5-6 góc mặt -> AI phân tích -> ảnh chế (ghép sau)
        ('N', 76.20, 80.00, ui()),                     # cài đặt số bài
        ('N', 80.00, 85.00, ui()),                      # lịch 7h -> 22h
        ('N', 85.00, 87.25, ui()),                     # đã đổi mỗi 2 giờ, lưu lại
        ('N', 106.55, 111.50, real('K11p')),               # hội nhóm: người ta chỉ "ib zalo" (ảnh thật)
        ('N', 118.60, 127.90, cam(1.00, 1.08, dur=9.3)),   # ĐỒ HOẠ MÔ TẢ 2: khách hỏi 10h tối -> quán ăn đêm (ghép sau)
        ('N', 127.90, 131.85, ui()),
        ('N', 131.85, 135.25, real('K05t')),
        ('N', 153.55, 156.70, ui()),
        ('N', 156.70, 159.40, real('Knavy')),               # KIỂU C: 2 màn hình kết quả thật (ghép sau)
        ('N', 15.75, 19.45, dict(kind='face')),            # kết
        ('N', 25.45, 31.25, dict(kind='face', z=1.08)),
    ]
    cap('N', 0.35, 2.35, hookN())
    cap('N', 2.35, 5.95, m1n('Một agent làm tất cả', 'Tự đăng bài', 'theo lịch mỗi ngày'))
    cap('N', 5.95, 8.65, m1n('Một agent làm tất cả', 'Tự trả lời', 'bình luận'))
    cap('N', 8.65, 12.90, m1n('Một agent làm tất cả', 'Vào hội nhóm', 'bình luận kèm ảnh'))
    cap('N', 35.95, 39.60, m1n('Đăng bài dạng 1', 'Video bạn', 'đã quay sẵn'))
    cap('N', 39.60, 42.10, m1n('Đăng bài dạng 1', 'Tự lên Reel'))
    cap('N', 42.10, 47.10, m1n('Đăng bài dạng 2', 'Không cần gửi ảnh', 'nó tự tạo ảnh'))
    cap('N', 47.10, 53.00, m1n('Các agent nhận việc', 'Ý tưởng → Ảnh → Tút', 'theo chủ đề bạn muốn'))
    cap('N', 53.00, 56.05, m1n('Giám khảo chấm', 'Đạt mới đăng', 'lên Facebook'))
    cap('N', 76.20, 80.00, m1n('Cài đặt', 'Đăng bao nhiêu bài', 'tuỳ bạn chọn'))
    cap('N', 80.00, 85.00, m1n('Như em đang cài', '7h sáng → 22h tối', '2 tiếng 1 bài'))
    cap('N', 85.00, 87.25, m1n('Như em đang cài', '7h sáng → 22h tối', '2 tiếng 1 bài'))
    cap('N', 106.55, 111.50, m1n('Người bán hàng', 'Người ta chỉ', '“ib zalo 09xx”'))
    cap('N', 127.90, 131.85, m1n('Săn bài nhóm', 'Tự tìm đúng bài', 'mỗi giờ quét nhóm'))
    cap('N', 131.85, 135.25, m1n('Bình luận nhóm', 'Trả lời bình luận', '+ kèm 1 tấm ảnh'))
    cap('N', 153.55, 156.70, m1n('Hôm nay 07:21 → 11:21', '5 khách', 'trong 4 tiếng'))
    cap('N', 60.00, 69.30, m1n('Ảnh chế từ mặt bạn', 'Chỉ cần chụp', '5–6 góc mặt'))
    cap('N', 69.30, 74.00, m1n('Ảnh chế từ mặt bạn', 'Đúng vóc dáng', 'bạn muốn'))
    cap('N', 156.70, 159.40, m1n('Kết quả thật', 'Banner agent', 'đã làm cho khách'))
    cap('N', 15.75, 19.45, m1n('Phòng Agent', 'Tặng miễn phí', 'ai đang quan tâm', where='face'))
    cap('N', 25.45, 31.25, ctaN('Comment: “Tôi quan tâm”', '“Cho tôi xin con agent” 👇'))
    for (src, a, b, p) in plan:          # Mẫu A: khung vàng chỗ phóng to
        if p.get('zr'):
            cap(src, a, b, zbox(*p['zr']))
    # chip phân biệt: giao diện minh hoạ (quay màn hình) / ảnh thật
    for (src, a, b, p) in plan:
        if p['kind'] != 'demo':
            continue
        k = p['bgv']['vsrc']
        if k == 'N' or a < 1.0:      # chỉ bỏ đoạn mở đầu
            continue
        cap(src, a, b, chip('mh' if k == 'Kblur' else 'demo' if k in ('P', 'C') else 'real'))
    tot = sum(round((b - a) * 30) for _, a, b in segs) / 30
    O.insert(0, ('*', 2.0, tot, 'cap', tagN()))
    return dict(name='lamthay2', build=os.path.join(SCR, 'lam_thay_v2'),
                final=os.path.join(OUTDIR, 'Phong_Agent_Lam_Thay_Ban_v2_916.mp4'),
                src=SRC, segments=segs, plan=plan, overlays=O, il={}, pip=PIP, css=CSS13 + CSSN,
                hits=[('N', 35.95), ('N', 60.00), ('N', 76.20), ('N', 106.55), ('N', 15.75)])

def make_clips():
    os.makedirs(os.path.join(P10, 'clips'), exist_ok=True)
    img, k0, k1, top = HOOK_CLIP
    stills.make_clip(img, SRC['Khk'], 2.4, k0, k1, top=top)

if __name__ == '__main__':
    step = sys.argv[1] if len(sys.argv) > 1 else 'all'
    vlib.Video(make()).build(step)
