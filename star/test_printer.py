from printer import StarPrinter


def test_right_triangle():
    printer = StarPrinter()
    assert printer.right_triangle(3) == "*\n**\n***"


def test_inverted_triangle():
    printer = StarPrinter()
    assert printer.inverted_triangle(3) == "***\n**\n*"


def test_equilateral_triangle():
    printer = StarPrinter()
    assert printer.equilateral_triangle(3) == "  *\n ***\n*****"


def test_diamond():
    printer = StarPrinter()
    assert printer.diamond(3) == "  *\n ***\n*****\n ***\n  *"
