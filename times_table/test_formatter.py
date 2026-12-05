from formatter import horizontal, vertical


TWO = [
    (2, 1, 2),
    (2, 2, 4),
]
THREE = [
    (3, 1, 3),
    (3, 2, 6),
]


def test_vertical():
    assert vertical([TWO, THREE]) == "2 x 1 =  2\n2 x 2 =  4\n\n3 x 1 =  3\n3 x 2 =  6"


def test_horizontal():
    assert horizontal([TWO, THREE]) == "2 x 1 =  2   3 x 1 =  3\n2 x 2 =  4   3 x 2 =  6"
