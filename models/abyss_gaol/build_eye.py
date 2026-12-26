#!/usr/bin/env python3
"""壁の目 gaol_eye (幅24 高さ20)。原点は壁の面の中心、正面 -Z。金の輪の中に、鍵穴の瞳。鉄の瞼は兜の面頬のように上下へ回って輪の裏へ隠れる。"""
from gaol import *
M = Model('gaol_eye', 128, 2, SH, uvh=80); C, S, bone = M.C, M.S, M.bone; o = (0, 0, 3)
bone('root', None, (0, 0, 0)); bone('eyeball', 'root', o); bone('iris', 'eyeball', (0, 0, -3)); bone('pupil', 'eyeball', (0, 0, -3)); bone('lid_top', 'root', o); bone('lid_bottom', 'root', o)
C('root', 'back', (-7.75, -5, 2), (7.75, 5, 4), void); C('root', 'back_v', (-5, -7.75, 2.2), (5, 7.75, 3.8), void)
ringz(M, 'root', 'rim', (0, 0, -.75), 8.35, 2.1, 4.5, 10, gild(irn(.5, True), 1, 'tb', gap=.06), a0=18);
for g, m in side2():                                                                                             # 左右の蝶番: 太い鉄の留め具と鍵の歯
    C('root', f'hg_{m[0]}', *mm(g, (8.75, -3, -4), (11.25, 3, 1)), gild(irn(.7, True), 1, gap=.06)); C('root', f'hp_{m[0]}', *mm(g, (9.4, -4, -2.6), (10.6, 4, -.9)), au(.4, 0)); C('root', f'hs_{m[0]}', *mm(g, (11, -1.1, -2.75), (12, 1.1, -.5)), irn(1.4))
def ball_(q):
    r = math.hypot(q.x, q.y); v = 3.4 - .28 * r + (noise(q, 2.6, 3) - .5) * 1.8
    vein = abs(math.sin(math.atan2(q.y, q.x) * 5 + r * .5)) < .22 and r > 5.6
    return ramp(VT, 1.2 + .5 * noise(q, 3, 4) + 2.2 * vein) if r > 5.6 else glowc(max(.4, v - 1.2))
C('eyeball', 'ball', (-6.75, -5, -2.25), (6.75, 5, 1.5), ball_); C('eyeball', 'ball_v', (-5, -6.75, -2.1), (5, 6.75, 1.4), ball_)
I = circ(17, 9)
def irisp(q):
    if q.face not in ('north', 'south'): return None
    i, j = q.i if q.face == 'north' else q.w - 1 - q.i, q.j
    if I[j][i] != '#': return None
    r = math.hypot(i - 8, j - 8); a = math.atan2(j - 8, i - 8); return ramp(AU, 4.4 - .9 * (j > 11)) if r > 7.4 else glowc(5.5 - .42 * r + .7 * math.sin(a * 11))
C('iris', 'iris_', (-4.25, -4.25, -2.9), (4.25, 4.25, -2.4), cut(irisp)); K_ = ['.####.', '######', '######', '######', '.####.', '..##..', '..##..', '.####.', '.####.', '######']
C('pupil', 'pupil_', (-1.5, -2.5, -3.35), (1.5, 2.5, -2.85), cut(lambda q: None if q.face not in ('north', 'south') or K_[q.j][q.i] == '.' else VOID if q.face == 'north' else VOID))
for n, s in (('top', 1), ('bottom', -1)):                                                                          # 瞼: 弧に並ぶ3枚の板。静止時は開いて輪の裏に隠れている
    for k, (w, a) in enumerate(((13.6, 97), (12.4, 122), (8.6, 147))): R = a * s; C(f'lid_{n}', f'lid_{n[0]}{k + 1}', (-w / 2, -1.95, -4.7 - .04 * k), (w / 2, 1.95, -3.5), gild(irn(.5 - .15 * k, k == 1), 1, 'b' if s > 0 else 't', gap=.05) if k == 0 else irn(.5 - .15 * k, k == 1), (float(R), 0, 0), o)
import gaol_giant as Z; Z.eye_fx(M)
if __name__ == '__main__': finish(M, getattr(Z, 'eye', None))
