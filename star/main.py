import argparse
from printer import StarPrinter


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Star printer")
    parser.add_argument("n", type=int, help="Height")
    args = parser.parse_args()

    printer = StarPrinter()

    print("직각삼각형")
    print(printer.right_triangle(args.n))
    print()
    print("역삼각형")
    print(printer.inverted_triangle(args.n))
    print()
    print("정삼각형")
    print(printer.equilateral_triangle(args.n))
    print()
    print("다이아몬드")
    print(printer.diamond(args.n))