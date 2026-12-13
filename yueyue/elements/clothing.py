"""Black wool dress with an ivory lace collar and a garnet ribbon."""
from matplotlib.transforms import Affine2D

from ..palette import BLACK, INK, RED

IVORY = '#fff8ed'
VELVET = '#26222b'
PLUM = '#594b5f'


def draw_back(canvas):
    path = canvas.path
    path('M 683 1384 L 657 1398 Q 632 1418 549 1436 '
         'C 457 1454 438 1544 448 1740 L 1178 1740 '
         'C 1189 1538 1168 1455 1072 1433 Q 993 1414 963 1396 '
         'L 937 1384 Z', BLACK, w=20)
    path('M 548 1445 Q 612 1419 657 1388 L 959 1388 Q 1021 1427 1078 1442 '
         'Q 1013 1470 1000 1728 L 620 1728 Q 618 1481 548 1445 Z', VELVET, 'none')
    path('M 504 1483 Q 571 1510 568 1650 M 1116 1486 Q 1053 1517 1057 1670',
         stroke=PLUM, w=13)
    path('M 513 1543 Q 547 1576 543 1656 M 1112 1540 Q 1073 1587 1088 1689',
         w=13)


def _collar_half(canvas):
    path = canvas.path
    # Scallops follow the outside edge of the folded collar.
    path('M 685 1381 Q 645 1393 575 1437 '
         'Q 545 1482 595 1484 Q 582 1522 625 1516 '
         'Q 616 1555 663 1548 Q 666 1585 705 1571 '
         'Q 720 1605 753 1585 Q 770 1601 785 1550 '
         'L 802 1434 Z', IVORY, w=11, rough=.4)
    path('M 680 1377 Q 642 1395 575 1437 Q 663 1543 796 1557 '
         'L 800 1431 Z', BLACK, w=10)
    path('M 614 1443 Q 681 1511 761 1522', stroke=PLUM, w=9)
    for x, y in [(582, 1465), (611, 1498), (647, 1530), (687, 1553),
                 (730, 1569)]:
        canvas.ellipse(x, y, 6, 6, PLUM)


def _ribbon_half(canvas):
    path = canvas.path
    path('M 794 1453 Q 758 1500 710 1677 L 758 1654 L 793 1680 '
         'Q 780 1570 817 1461 Z', '#86344d', w=11)
    path('M 780 1515 Q 761 1566 757 1587', stroke='#bc6077', w=8)
    path('M 807 1454 C 764 1424 705 1393 679 1411 '
         'Q 650 1454 684 1512 Q 720 1526 807 1479 Z', RED, w=13)
    path('M 684 1503 Q 697 1466 775 1476 Q 709 1509 684 1503 Z',
         '#6b2e44', 'none')
    path('M 701 1430 Q 734 1432 754 1447', stroke='#d57e93', w=10, rough=.3)
    path('M 723 1462 Q 755 1454 794 1468', stroke='#6b2e44', w=8)


def draw_front(canvas):
    path = canvas.path
    path('M 677 1376 Q 811 1438 943 1376 L 958 1434 Q 810 1503 662 1434 Z',
         VELVET, w=12)
    mirror = Affine2D().scale(-1, 1).translate(1620, 0)
    for half in (_collar_half, _ribbon_half):
        half(canvas)
        with canvas.transformed(mirror + canvas.transform):
            half(canvas)

    canvas.ellipse(810, 1465, 34, 42, IVORY, INK, 11)
    canvas.ellipse(810, 1465, 21, 29, RED, '#632d45', 6)
    canvas.ellipse(803, 1455, 6, 9, '#ffd5d8', angle=20)


def draw(canvas):
    draw_back(canvas)
    draw_front(canvas)
