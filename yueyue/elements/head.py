"""The complete skull silhouette and neck, independent of hair and expression.

All editable head elements use this local coordinate frame. Hair is aligned to
this skull, with extra volume above and beside it; do not fit the skull to the
outer silhouette of individual hair locks. Horn placement is separately frozen.
"""
from matplotlib.transforms import Affine2D
from ..palette import SKIN

HEAD_PIVOT = (790, 790)
HEAD_ANGLE = -11.5
SKULL_PATH = (
    'M 858 242 C 1074 256 1231 357 1284 521 C 1328 653 1321 792 1290 928 '
    'C 1308 1106 1272 1229 1148 1284 C 1055 1324 923 1346 802 1349 '
    'C 635 1349 459 1318 381 1247 C 285 1156 285 893 292 710 '
    'C 294 526 326 399 414 335 C 546 241 702 221 858 242 Z'
)


def pose():
    return Affine2D().rotate_deg_around(*HEAD_PIVOT, HEAD_ANGLE)


def draw_neck(canvas):
    canvas.path('M 686 1277 L 689 1427 Q 823 1489 933 1425 L 931 1277 Z', SKIN, w=12)
    canvas.path('M 693 1312 L 925 1300 L 925 1350 Q 820 1387 694 1371 Z',
                '#f3dce1', 'none')


def draw_skull(canvas):
    canvas.path(SKULL_PATH, SKIN, w=23)


def draw(canvas):
    draw_neck(canvas)
    draw_skull(canvas)
