"""Downcast oval eyes, warm cheeks and a small, closed pout."""
from matplotlib.transforms import Affine2D

from ..palette import BLUSH, INK, LIGHT, RED


def _eye(canvas, x, side):
    # The corners droop outwards. Both glints sit low and to the viewer's left.
    lid = Affine2D().scale(side, 1).translate(x, 1180)
    with canvas.transformed(lid + canvas.transform):
        path = canvas.path
        path('M -119 -13 C -83 -57 22 -80 87 -60 '
             'C 133 -47 132 7 93 35 C 52 65 -44 78 -95 54 '
             'Q -146 30 -119 -13 Z', INK, w=10)
        path('M -95 1 C -64 -29 13 -48 65 -35 '
             'C 104 -25 104 7 75 27 C 38 53 -39 62 -76 46 '
             'Q -115 29 -95 1 Z', RED, 'none')
        path('M -95 1 C -64 -29 13 -48 65 -35 '
             'Q 86 -30 92 -14 Q 4 -31 -102 19 Q -103 10 -95 1 Z',
             '#80374f', 'none')
        path('M -87 32 Q 4 51 89 12 C 81 45 -42 73 -77 45 Z',
             '#d58ba0', 'none')
        canvas.ellipse(-33 * side, 18, 44, 20, LIGHT, angle=-7)
        canvas.ellipse(58 * side, 28 - side * 6, 12, 6, '#f5d0dc', angle=-7)


def draw(canvas):
    canvas.ellipse(488, 1240, 82, 42, '#fbe0e4', angle=7)
    canvas.ellipse(1116, 1240, 82, 42, '#fbe0e4', angle=-6)
    for x, y in [(444, 1235), (481, 1247), (518, 1249),
                 (1085, 1250), (1122, 1244), (1157, 1233)]:
        canvas.line([(x, y - 13), (x + 5, y + 12)], BLUSH, 12)

    _eye(canvas, 571, 1)
    _eye(canvas, 1033, -1)
    canvas.path('M 528 1091 Q 576 1092 617 1055 M 1032 1045 Q 1068 1081 1123 1081',
                w=17, rough=.5)
    canvas.path('M 777 1283 Q 802 1330 827 1283 Q 802 1293 777 1283 Z',
                BLUSH, 'none', rough=0)
    canvas.path('M 764 1292 C 784 1268 790 1290 802 1290 '
                'C 814 1290 820 1268 840 1292', w=10, rough=0)
