#!/usr/bin/env python3
"""BẢN THỬ phong cách mới (không lưu thành mẫu): mặt nói 1204(1) toàn màn hình, máy quay đẩy/kéo theo mặt,
lớp đồ hoạ chuyển động đồng bộ lời nói (render riêng bằng motion14.py). Dùng: python3 v14cfg.py [graphics|all|final]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vlib3 as vlib
import v5cfg
from v5cfg import tag
import v10cfg as L

HOME = os.path.expanduser('~')
SCR = os.path.dirname(vlib.TOOLS)
P9 = os.path.join(SCR, 'p9')
SRC = {'N': f'{HOME}/Movies/CapCut/1204(1).mov'}
PIP = dict(face=os.path.join(P9, 'face_all'), mask=os.path.join(P9, 'mask_all'), t0=0.0, n=4860)

def cam(z0, z1, cx=0.5, cy=0.43, dur=10.0):
    n = max(2, round(dur * 30))
    pre = (f"scale=1620:2880:flags=lanczos,zoompan=z='{z0}+({z1}-{z0})*(1-cos(PI*min(on/{n},1)))/2':"
           f"x='iw*{cx}-iw/zoom/2':y='ih*{cy}-ih/zoom/2':d=1:s=1080x1920:fps=30")
    return dict(kind='demo', bgv=dict(vsrc='N', z=1.0, pre=pre), noface=True)

def make():
    segs = [('N', 0.35, 12.90), ('N', 106.55, 111.50), ('N', 118.60, 135.25), ('N', 25.45, 31.25)]
    plan = [('N', 0.35, 12.90, cam(1.00, 1.10, dur=12.55)),
            ('N', 106.55, 111.50, cam(1.14, 1.04, dur=4.95)),
            ('N', 118.60, 127.80, cam(1.00, 1.08, dur=9.2)),
            ('N', 127.80, 135.25, cam(1.12, 1.18, cy=0.42, dur=7.45)),
            ('N', 25.45, 31.25, cam(1.04, 1.12, dur=5.8))]
    tot = sum(round((b - a) * 30) for _, a, b in segs) / 30
    O = [('*', 2.0, tot, 'cap', tag('PHÒNG AGENT · <b>MIỄN PHÍ</b>'))]
    return dict(name='thu14', build=os.path.join(SCR, 'thu_motion_v1'),
                final=os.path.join(SCR, 'thu_motion_v1', 'base_tag.mp4'),
                src=SRC, segments=segs, plan=plan, overlays=O, il={}, pip=PIP, css=L.CSS10, hits=[('N', 106.55), ('N', 118.60), ('N', 25.45)])

if __name__ == '__main__':
    vlib.Video(make()).build(sys.argv[1] if len(sys.argv) > 1 else 'all')
