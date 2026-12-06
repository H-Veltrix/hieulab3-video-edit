#!/usr/bin/env python3
"""Series Agent 3 tập theo Mẫu 1: video phủ kín, đáy chuyển tối, mặt tách nền góc trái, khối chữ có thanh vàng;
xen cảnh minh hoạ toàn màn hình (sơ đồ, ảnh thật) khi giải thích. Dùng: python3 v5cfg.py <1|2|3|all> [all|graphics|final]"""
import os, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vlib3 as vlib
from vlib3 import fmt, title

HOME = os.path.expanduser('~')
SCR = os.path.dirname(vlib.TOOLS)
P3 = os.path.join(SCR, 'p3')
vlib.ASSETS = os.path.join(P3, 'assets')
img = vlib.img
OUTDIR = os.environ.get('VIDEO_OUT', os.path.expanduser('~/Movies/hieulab3-xuat'))  # nơi xuất video
os.makedirs(OUTDIR, exist_ok=True)
SRC = {'F': f'{HOME}/Movies/CapCut/1203 (2).mov', 'D': f'{HOME}/Downloads/IMG_1399.MOV',
       'R0': f'{HOME}/Downloads/IMG_1400.MOV', 'R1': f'{HOME}/Downloads/IMG_1401.MOV',
       'R2': f'{HOME}/Downloads/IMG_1402.MOV', 'R3': f'{HOME}/Downloads/IMG_1403.MOV'}
PIP = dict(face=os.path.join(P3, 'face_all'), mask=os.path.join(P3, 'mask_all'), t0=0.0, n=2623)
Y = '#E8C547'

CSS = r"""
@font-face{font-family:S;src:url("file:///System/Library/Fonts/SFNS.ttf");font-weight:100 1000;font-stretch:30% 150%;}
body{font-family:S,-apple-system,sans-serif}
.m1{position:absolute;display:flex;gap:20px}
.m1 .vb{width:8px;border-radius:4px;background:#E8C547;flex:none;margin:4px 0}
.m1 .lb{color:#E8C547;font-size:30px;font-weight:700;letter-spacing:.3px;text-shadow:0 2px 10px rgba(0,0,0,.5)}
.m1 .tt{font-weight:800;font-stretch:72%;line-height:1.04;letter-spacing:-.5px;margin-top:8px;text-shadow:0 3px 14px rgba(0,0,0,.45)}
.m1 .y{color:#E8C547}
.m1 .bd{font-size:31px;font-weight:500;line-height:1.36;color:#f0f0f3;margin-top:12px;text-shadow:0 2px 10px rgba(0,0,0,.5)}
.tagt{position:absolute;left:44px;top:110px;background:rgba(10,10,12,.62);font-size:27px;font-weight:600;padding:9px 20px 11px;border-radius:999px;color:#fff}
.tagt b{color:#E8C547}
.ttl .line{font-size:76px;font-stretch:80%}
.ttl .bar{background:#E8C547}
.big{font-size:44px;font-weight:700;line-height:1.2}
.cp{display:inline-block;background:#2b2e36;color:#fff;font-size:42px;font-weight:700;padding:14px 28px 16px;border-radius:999px;
    border:2px solid rgba(255,255,255,.12);margin:0 16px 18px 0;white-space:nowrap;box-shadow:0 10px 24px rgba(0,0,0,.35)}
.cpy{background:#E8C547;color:#1C1B10;border-color:#E8C547}
.cpg{background:#364126;border-color:#4d5d36}
.side{position:absolute;left:540px;top:1170px;width:470px;padding:30px 32px;box-sizing:border-box}
.fl{position:absolute;left:110px;width:860px;height:80px;border-radius:24px;background:#202229;border:2px solid rgba(255,255,255,.09);
    display:flex;align-items:center;gap:20px;padding:0 24px;box-sizing:border-box;box-shadow:0 14px 36px rgba(0,0,0,.35)}
.fl .n{width:50px;height:50px;border-radius:50%;background:#33363f;font-size:28px;font-weight:800;display:flex;align-items:center;justify-content:center;flex:none;color:#cfd0d6}
.fl .tx{font-size:34px;font-weight:700;color:#d8d9df;white-space:nowrap}
.fl.on{background:#E8C547;border-color:#f0d769}.fl.on .n{background:#1C1B10;color:#E8C547}.fl.on .tx{color:#1C1B10}
.ar{position:absolute;left:510px;width:60px;text-align:center;color:#E8C547;font-size:30px;font-weight:800}
.box{background:#202229;border:2px solid rgba(255,255,255,.12);border-radius:30px;padding:26px 30px;font-size:44px;font-weight:700;text-align:center;box-shadow:0 14px 36px rgba(0,0,0,.4)}
.arrow{color:#E8C547;font-size:66px;font-weight:900;line-height:1;text-align:center}
.clk{width:200px;height:200px;border-radius:50%;background:#202229;border:6px solid #E8C547;display:flex;align-items:center;justify-content:center;font-size:58px;font-weight:800;box-shadow:0 14px 36px rgba(0,0,0,.4)}
.stp{display:flex;align-items:center;gap:24px;height:96px}
.stp .c{width:66px;height:66px;border-radius:50%;background:#E8C547;color:#1C1B10;font-size:36px;font-weight:800;display:flex;align-items:center;justify-content:center;flex:none}
.stp .t{font-size:44px;font-weight:700}
.bub{font-size:40px;font-weight:600;line-height:1.3;padding:22px 28px;border-radius:30px;box-shadow:0 14px 30px rgba(0,0,0,.35)}
.av{width:84px;height:84px;border-radius:50%;flex:none;display:flex;align-items:center;justify-content:center;font-size:36px;font-weight:800}
[data-k]:not(.hid){visibility:visible}
"""

def m1(label, l1, l2, body=None, where='right', fs=None):
    """Khối chữ Mẫu 1: thanh vàng + nhãn vàng + tiêu đề đậm hẹp (dòng 2 vàng) + mô tả."""
    longest = max(len(l1), len(l2 or ''))
    if where == 'right':
        pos = 'left:452px;bottom:330px;width:540px'; fs = fs or min(72, int(500 / (0.48 * longest)))
    else:
        pos = 'left:60px;bottom:330px;width:940px'; fs = fs or min(86, int(900 / (0.43 * longest)))
    t = f'{html.escape(l1)}' + (f'<br><span class="y">{html.escape(l2)}</span>' if l2 else '')
    b = f'<div class="bd">{html.escape(body)}</div>' if body else ''
    return (f'<body><div class="m1" style="{pos}"><div class="vb"></div><div>'
            f'<div class="lb">{html.escape(label)}</div><div class="tt" style="font-size:{fs}px">{t}</div>{b}</div></div></body>')

def tag(h):
    return f'<body><div class="tagt">{h}</div></body>'

# ---------------------------------------------------------------- cảnh minh hoạ toàn màn hình (nền tối, mặt ở góc trái dưới)
SCENE = '<div class="scene" data-k="base"></div>'
def side(text_html, k='base'):
    return f'<div class="el panel side" data-k="{k}"><div class="big">{text_html}</div></div>'
def hl(s):
    return fmt(s)

FLOW = [(1, 'Tìm tin theo chủ đề'), (2, 'Thiết kế ảnh + tút, đăng trang cá nhân'), (3, 'Kiểm lỗi, bổ sung cho hút người xem'),
        (5, 'Trả lời bình luận bài đăng'), (4, 'Comment hội nhóm, kéo khách cho shop')]
FLOW_Y = [420, 528, 636, 744, 890]
def flow_map(on):
    h = SCENE + title(['Hệ thống', '[5 agent] tự chạy'])
    for (n, t), y in zip(FLOW, FLOW_Y):
        h += f'<div class="fl" data-k="base" style="top:{y}px"><div class="n">{n}</div><div class="tx">{html.escape(t)}</div></div>'
    for y in FLOW_Y[:3]:
        h += f'<div class="ar" data-k="base" style="top:{y + 78}px">&#8595;</div>'
    h += '<div class="el" data-k="base" style="left:112px;top:842px;font-size:28px;font-weight:600;color:#a9aab2">Chạy song song:</div>'
    for (n, t), y in zip(FLOW, FLOW_Y):
        if n in on:
            h += f'<div class="fl on" data-k="1" style="top:{y}px"><div class="n">{n}</div><div class="tx">{html.escape(t)}</div></div>'
    return h

def chips_rows(rows, top, k0=1):
    h = ''
    for i, (items, cls) in enumerate(rows):
        cs = ''.join(f'<span class="cp {cls}">{html.escape(x)}</span>' for x in items)
        h += f'<div class="el" data-k="{k0 + i}" style="left:80px;top:{top + i * 104}px;width:940px">{cs}</div>'
    return h

IL = {}
IL['v1_topics'] = (SCENE + title(['Agent 1 theo dõi', '[chủ đề nào]?']) +
    chips_rows([(['Video AI', 'Web AI', 'Thiết kế ảnh'], ''), (['Văn phòng', 'Bán hàng online'], ''), (['Học tập', 'Tin công nghệ'], 'cpy')], 470) +
    side(f'Bạn {hl("[tự thêm]")} chủ đề đang làm', 4))
IL['v1_post'] = (SCENE + title(['1 bài đăng =', '[tút + 3 ảnh]']) +
    ''.join(f'<div class="el" data-k="{k}" style="left:{80 + (k - 1) * 318}px;top:450px;transform:rotate({r}deg)">'
            f'<img src="{img(n)}" style="width:290px;height:430px;object-fit:cover;object-position:top;border-radius:24px;'
            f'border:3px solid rgba(255,255,255,.2);box-shadow:0 18px 40px rgba(0,0,0,.5)"></div>'
            for k, (n, r) in enumerate([('post1.png', -3), ('post2.png', 2), ('post3.png', -2)], 1)) +
    side(f'Ảnh do agent {hl("[tự thiết kế]")}, đã đăng lúc 8:11', 4))
IL['v1_clock'] = (SCENE + title(['Tự đăng', '[4 bài mỗi ngày]']) +
    ''.join(f'<div class="el" data-k="{k}" style="left:{70 + (k - 1) * 240}px;top:500px;text-align:center"><div class="clk">{t}</div>'
            f'<div class="big" style="margin-top:16px;color:#cfd0d6;font-size:38px">{lb}</div></div>'
            for k, (t, lb) in enumerate([('7h', 'sáng'), ('11h', 'trưa'), ('15h', 'chiều'), ('19h', 'tối')], 1)) +
    side(f'Cứ {hl("[4 tiếng]")} 1 bài, lên trang cá nhân', 5))
IL['v2_loop'] = (SCENE + title(['Agent 3 [kiểm tra]', 'trước khi đăng']) +
    '<div class="el box" data-k="base" style="left:200px;top:440px;width:680px">Agent 2 làm ảnh + tút</div>'
    '<div class="el arrow" data-k="1" style="left:200px;top:570px;width:680px">&#8595;</div>'
    '<div class="el box" data-k="1" style="left:200px;top:650px;width:680px;background:#E8C547;color:#1C1B10">Agent 3 kiểm tra</div>'
    '<div class="el" data-k="2" style="left:80px;top:790px;width:440px"><div class="arrow" style="font-size:54px">&#8601;</div>'
    '<div class="box" style="font-size:36px;background:#4a2725;border-color:#7a2f2a">Chưa ưng: gửi lại<br>Agent 2 sửa</div></div>'
    '<div class="el" data-k="3" style="left:560px;top:790px;width:440px"><div class="arrow" style="font-size:54px">&#8600;</div>'
    '<div class="box" style="font-size:36px;background:#364126;border-color:#4d5d36">Đạt: chấm điểm,<br>chọn bản tốt nhất</div></div>')
IL['v2_chat'] = (SCENE + title(['Agent 5', '[trả lời bình luận]']) +
    '<div class="el" data-k="base" style="left:80px;top:440px"><span class="cp cpg" style="font-size:32px">Ví dụ minh hoạ</span></div>'
    '<div class="el row" data-k="1" style="left:80px;top:560px;gap:20px;align-items:flex-start"><div class="av" style="background:#7d8597">K</div>'
    '<div class="bub" style="background:#2b2e36">Giá sao vậy shop?</div></div>'
    '<div class="el row" data-k="2" style="left:160px;top:720px;width:840px;gap:20px;align-items:flex-start;flex-direction:row-reverse">'
    '<div class="av" style="background:#E8C547;color:#1C1B10">AI</div><div class="bub" style="background:#364126">Dạ shop gửi bảng giá chi tiết qua tin nhắn nha!</div></div>'
    f'<div class="el panel side" data-k="3"><div class="big" style="margin-bottom:16px">Giọng {hl("[tuỳ chọn]")}</div>'
    '<span class="cp cpy" style="font-size:32px">Thân thiện</span><span class="cp cpy" style="font-size:32px">Chuyên nghiệp</span>'
    '<span class="cp cpy" style="font-size:32px">Hài hước</span></div>')
STEPS = ['Quét nhóm 1 giờ/lần', 'Lọc đúng bài cần', 'Tạo banner + câu trả lời', 'Bạn duyệt (hoặc tự động)', 'Tự đăng bình luận']
IL['v3_steps'] = (SCENE + title(['Agent 4', '[kéo khách] thế nào?']) +
    ''.join(f'<div class="el stp" data-k="{i + 1}" style="left:90px;top:{440 + i * 112}px"><div class="c">{i + 1}</div>'
            f'<div class="t">{html.escape(t)}</div></div>' for i, t in enumerate(STEPS)))
def info_row(k, y, icon, label):
    return (f'<div class="el row" data-k="{k}" style="left:90px;top:{y}px;gap:26px"><div class="ic" style="background:#2c2f37;color:#E8C547;'
            f'width:100px;height:100px;font-size:48px">{icon}</div><div class="big">{html.escape(label)}</div></div>')
IL['v3_info'] = (SCENE + title(['Bạn chỉ cần', '[điền thông tin]']) +
    info_row(1, 450, '%', 'Ưu đãi đang chạy') + info_row(2, 580, '&#9733;', 'Tên công ty, thương hiệu') +
    info_row(3, 710, '&#9742;', 'Số điện thoại, Zalo') + info_row(4, 840, '&#8599;', 'Link website, fanpage') +
    side(f'Càng chi tiết, {hl("[càng hút khách]")}', 5))
IL['v3_ban'] = (SCENE + title(['Banner agent', '[tự thiết kế]']) +
    ''.join(f'<div class="el" data-k="{k}" style="left:{80 + (k - 1) * 318}px;top:450px;transform:rotate({r}deg)">'
            f'<img src="{img(n)}" style="width:290px;height:400px;object-fit:cover;object-position:top;border-radius:22px;'
            f'border:3px solid rgba(255,255,255,.2);box-shadow:0 18px 40px rgba(0,0,0,.5)"></div>'
            for k, (n, r) in enumerate([('banner_game.png', -3), ('banner_dai.png', 2), ('banner_web.png', -2)], 1)) +
    side(f'Nhìn {hl("[chuyên nghiệp]")}, khách dễ liên hệ', 4))

# ---------------------------------------------------------------- đoạn tiếng
def q(t):
    return round(t * 30) / 30
F_HOOK = ('F', 0.0, q(9.933)); F_GROUP = ('F', 10.9, 34.62); F_BRIDGE = ('F', 35.1, 40.55)
D_INTRO = ('D', 0.43, 2.80); F_CTA = ('F', q(40.85), 53.52)

def make(v):
    O = []; ills = {}
    def cap(src, a, b, body): O.append((src, a, b, 'cap', body))
    def lay(src, a, b, name, frags):
        ills[name] = IL[name] if name in IL else ills.get(name)
        for k, t in frags:
            O.append((src, max(a, t), b, 'il', (name, k)))
    def demo(**kw): return dict(kind='demo', **kw)
    def scene(name, **kw): return dict(kind='scene', il=name, **kw)
    if v in (1, 2):
        hook_bg = dict(vsrc='R0', v_in=2.0) if v == 1 else dict(vsrc='R1', v_in=0.3, speed=0.95)
        segs = [F_HOOK, F_BRIDGE, D_INTRO]
        plan = [('F', 0.0, 4.0, dict(kind='face')),
                ('F', 4.0, F_HOOK[2], demo(bgv=hook_bg, live=True, pip_in=True)),
                ('F', F_BRIDGE[1], F_BRIDGE[2], scene(f'map{v}', live=True)),
                ('D', D_INTRO[1], D_INTRO[2], demo())]
        ills[f'map{v}'] = flow_map((1, 2) if v == 1 else (3, 5))
        O.append(('F', F_BRIDGE[1] + 0.8, F_BRIDGE[2], 'il', (f'map{v}', 1)))
        cap('F', 0.0, 4.0, tag(f'SERIES AGENT · <b>TẬP {v}/3</b>'))
        hits = [('F', 4.0), ('F', 35.1), ('D', 0.43), ('F', F_CTA[1])]
    if v == 1:
        segs += [('D', 2.98, 23.45), ('D', 37.55, 57.92), ('D', 74.50, 94.10), ('D', 103.10, 111.10),
                 ('D', 125.62, 146.85), ('D', 59.80, 72.70), F_CTA]
        plan += [('D', 2.98, 14.62, demo()), ('D', 14.62, 23.45, scene('v1_topics')), ('D', 37.55, 49.51, demo()),
                 ('D', 49.51, 57.92, demo()), ('D', 74.50, 79.72, demo()), ('D', 79.72, 94.10, demo()),
                 ('D', 103.10, 111.10, scene('v1_post')), ('D', 125.62, 138.88, demo(bgv=dict(vsrc='R0', v_in=12.0))),
                 ('D', 138.88, 146.85, demo(bgv=dict(vsrc='R0', v_in=24.0))), ('D', 59.80, 72.70, scene('v1_clock')),
                 ('F', F_CTA[1], F_CTA[2], dict(kind='face'))]
        cap('F', 0.0, 4.0, m1('Series Agent', '5 agent tự chạy', 'cả ngày cho bạn?', where='face'))
        cap('F', 4.0, F_HOOK[2], m1('Tự động 100%', 'Tự tìm tin, làm ảnh', 'tự đăng bài'))
        cap('D', 2.98, 14.62, m1('Agent 1 · Ý tưởng', 'Tự tìm tin', 'theo chủ đề', 'Theo dõi, cập nhật đúng thứ bạn đang làm'))
        lay('D', 14.62, 23.45, 'v1_topics', [(1, 15.0), (2, 17.6), (3, 19.4), (4, 21.0)])
        cap('D', 37.55, 49.51, m1('Agent 1 · Ý tưởng', 'Quét tin', '14 ngày gần nhất', 'Mạng xã hội, Google, TikTok…'))
        cap('D', 49.51, 57.92, m1('Agent 1 → Agent 2', 'Tìm xong là', 'tự chuyển việc', 'Sang thiết kế ảnh + viết tút'))
        cap('D', 74.50, 79.72, m1('Agent 2 · Thiết kế', 'Tự thiết kế ảnh', '+ viết tút'))
        cap('D', 79.72, 94.10, m1('Agent 2 · Thiết kế', 'Tạo ảnh bằng', 'ChatGPT, Gemini', 'Copilot, Codex, công cụ bạn đang dùng'))
        lay('D', 103.10, 111.10, 'v1_post', [(1, 103.5), (2, 103.9), (3, 104.3), (4, 108.4)])
        cap('D', 125.62, 138.88, m1('Agent 2 · Đăng bài', 'Mỗi ngày 4 bài', 'tự lên trang', '3 bài ảnh + tút, 1 bài chỉ tút'))
        cap('D', 138.88, 146.85, m1('Agent 2 · Viết tút', 'Giọng viết', 'tuỳ chọn', 'Hài hước, nghiêm túc, chuyên môn, chuyên gia'))
        lay('D', 59.80, 72.70, 'v1_clock', [(5, 62.5), (1, 68.6), (2, 69.6), (3, 70.6), (4, 71.6)])
        nxt = 'Tập sau: <b>Agent 3 + 5</b> kiểm lỗi & trả lời bình luận'
    elif v == 2:
        segs += [('D', 156.13, 191.40), ('D', 202.80, 210.95), ('D', 419.00, 433.12), F_CTA]
        plan += [('D', 156.13, 163.80, demo()), ('D', 163.80, 179.34, scene('v2_loop')),
                 ('D', 179.34, 191.40, demo(bgv=dict(vsrc='R1', v_in=0.0, speed=0.85))), ('D', 202.80, 210.95, demo()),
                 ('D', 419.00, 421.40, demo()), ('D', 421.40, 433.12, scene('v2_chat')), ('F', F_CTA[1], F_CTA[2], dict(kind='face'))]
        cap('F', 0.0, 4.0, m1('Series Agent', 'Agent tự kiểm tra', 'và tự trả lời khách?', where='face'))
        cap('F', 4.0, F_HOOK[2], m1('Tự động 100%', 'Kiểm lỗi, chấm điểm', 'trả lời bình luận'))
        cap('D', 156.13, 163.80, m1('Agent 3 · Kiểm soát', 'Code lõi', 'trái tim hệ thống'))
        lay('D', 163.80, 179.34, 'v2_loop', [(1, 166.0), (2, 172.1), (3, 177.0)])
        cap('D', 179.34, 191.40, m1('Agent 3 · Kiểm soát', 'Tự chấm điểm', 'từng bài viết', 'Chọn bản hiệu suất cao để đăng'))
        cap('D', 202.80, 210.95, m1('Agent 3 · Kiểm soát', 'Dùng càng nhiều', 'càng thông minh', 'Đã học kiến thức cốt lõi của chuyên gia'))
        cap('D', 419.00, 421.40, m1('Agent 5 · Bình luận', 'Bài vừa đăng', 'có người hỏi?'))
        lay('D', 421.40, 433.12, 'v2_chat', [(1, 421.8), (2, 424.4), (3, 430.4)])
        nxt = 'Tập sau: <b>Agent 4</b> tự săn khách trong hội nhóm'
    else:
        segs = [F_GROUP, ('D', 212.65, 220.77), ('D', 239.62, 254.92), ('D', 262.62, 283.62), ('D', 283.84, 290.24),
                ('D', 316.55, 321.90), ('D', 327.55, 335.82), ('D', 336.00, 363.62), ('D', 395.90, 405.73), F_CTA]
        plan = [('F', 10.9, 14.0, dict(kind='face')), ('F', 14.0, 17.2, scene('map3', live=True)),
                ('F', 17.2, 25.2, demo(bgv=dict(vsrc='R2', v_in=3.0), live=True)),
                ('F', 25.2, 34.62, demo(bgv=dict(vsrc='R3', v_in=0.0, speed=1.1), live=True)),
                ('D', 212.65, 220.77, demo()), ('D', 239.62, 254.92, scene('v3_steps')), ('D', 262.62, 283.62, demo()),
                ('D', 283.84, 290.24, scene('v3_info')), ('D', 316.55, 321.90, demo()), ('D', 327.55, 335.82, demo()),
                ('D', 336.00, 346.00, demo()), ('D', 346.00, 363.62, scene('v3_ban')), ('D', 395.90, 405.73, demo()),
                ('F', F_CTA[1], F_CTA[2], dict(kind='face'))]
        ills['map3'] = flow_map((4,))
        O.append(('F', 14.4, 17.2, 'il', ('map3', 1)))
        cap('F', 10.9, 14.0, tag('SERIES AGENT · <b>TẬP 3/3</b>'))
        cap('F', 10.9, 14.0, m1('Series Agent', 'Agent tự săn khách', 'trong hội nhóm', where='face'))
        cap('F', 17.2, 25.2, m1('Agent 4 · Hội nhóm', 'Khách cần sản phẩm?', 'Agent tự vào nhóm'))
        cap('F', 25.2, 34.62, m1('Agent 4 · Hội nhóm', 'Tự làm banner + tút', 'trả lời, hút khách'))
        cap('D', 212.65, 220.77, m1('Agent 4 · Hội nhóm', 'Kéo khách', 'cho chủ shop', 'Dành cho người bán hàng trên mạng xã hội'))
        lay('D', 239.62, 254.92, 'v3_steps', [(1, 240.0), (2, 241.0), (3, 242.0), (4, 243.0), (5, 244.0)])
        cap('D', 262.62, 283.62, m1('Agent 4 · Bước 2', 'Lọc đúng bài', 'cần dịch vụ', 'Không đúng nhu cầu thì không bình luận'))
        lay('D', 283.84, 290.24, 'v3_info', [(1, 284.2), (2, 284.8), (3, 285.4), (4, 286.0), (5, 287.4)])
        cap('D', 316.55, 321.90, m1('Agent 4 · Bước 3', 'Đang thiết kế', 'banner trả lời'))
        cap('D', 327.55, 335.82, m1('Bài khách vừa đăng', '“Cần thuê làm video', 'AI trailer game”'))
        cap('D', 336.00, 346.00, m1('Agent 4 · Bước 3', 'Tự viết', 'câu trả lời', 'Kèm số điện thoại để khách liên hệ'))
        lay('D', 346.00, 363.62, 'v3_ban', [(1, 346.4), (2, 346.9), (3, 347.4), (4, 352.5)])
        cap('D', 395.90, 405.73, m1('Agent 4 · Bước 4-5', 'Bạn ấn duyệt', 'agent tự đăng', 'Hoặc để agent tự duyệt luôn'))
        hits = [('F', 14.0), ('F', 17.2), ('D', 212.65), ('F', F_CTA[1])]
        nxt = 'Xem lại <b>Tập 1, 2</b>: Agent 1, 2, 3, 5'
    # cảnh minh hoạ: ảnh nền (base) dùng trong khung hình; các lớp xuất hiện dần trong bước ghép chữ
    for _, _, _, kind, body in list(O):
        if kind == 'il' and body[0] not in ills:
            ills[body[0]] = IL[body[0]]
    for p in plan:
        if p[3].get('il') and p[3]['il'] not in ills:
            ills[p[3]['il']] = IL[p[3]['il']]
    cap('F', F_CTA[1], 48.4, m1('Thấy hay?', 'Thả tim', '+ follow nhé', where='face'))
    cap('F', 48.4, F_CTA[2], m1('Nhắn tin để dùng ngay', 'Comment', '“Xin phòng agent”', where='face', fs=92))
    cap('F', F_CTA[1], 48.3, tag(nxt))
    names = {1: 'Series_Agent_Tap1_Tu_lam_noi_dung', 2: 'Series_Agent_Tap2_Kiem_soat_va_binh_luan', 3: 'Series_Agent_Tap3_San_khach_hoi_nhom'}
    return dict(name=f'm{v}', build=os.path.join(SCR, f'mau1_v{v}'), final=os.path.join(OUTDIR, f'{names[v]}.mp4'),
                src=SRC, segments=segs, plan=plan, overlays=O, il=ills, hits=hits, pip=PIP, css=CSS,
                face_pool=[(53.7, 79.9), (0.3, 9.9)] if v == 3 else [(10.9, 34.6), (53.7, 79.9)])

if __name__ == '__main__':
    which = sys.argv[1] if len(sys.argv) > 1 else 'all'
    step = sys.argv[2] if len(sys.argv) > 2 else 'all'
    for v in (range(1, 4) if which == 'all' else [int(which)]):
        vlib.Video(make(v)).build(step)
