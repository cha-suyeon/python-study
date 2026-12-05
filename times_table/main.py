import argparse
from formatter import horizontal, vertical
from times_table import tables


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Times table printer")
    parser.add_argument("--start", type=int, default=2, help="start number")
    parser.add_argument("--end", type=int, default=9, help="end number")
    parser.add_argument(
        "--layout",
        choices=["horizontal", "vertical"],
        default="horizontal",
        help="horizontal or vertical",
    )
    args = parser.parse_args()

    rows = tables(args.start, args.end)
    if args.layout == "vertical":
        print(vertical(rows))
    else:
        print(horizontal(rows))
