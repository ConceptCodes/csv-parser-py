import sys
import argparse
from pathlib import Path
from src.parser import CSVParser


def main():
    parser = argparse.ArgumentParser(description="CSV Parser Tool")
    parser.add_argument("input_file", help="Path to the input CSV file")
    parser.add_argument(
        "-d", "--delimiter", help="CSV delimiter (default: comma)", default=","
    )
    parser.add_argument(
        "--skip-header", action="store_true", help="Skip the first row (header)"
    )
    parser.add_argument(
        "-v", "--verbose", action="store_true", help="Enable verbose output"
    )
    parser.add_argument(
        "--head", type=int, metavar="N", help="display the first N rows of the csv file"
    )
    parser.add_argument(
        "--tail", type=int, metavar="N", help="display the last N rows of the csv file"
    )

    args = parser.parse_args()

    if not Path(args.input_file).exists():
        print(f"Error: File '{args.input_file}' does not exist")
        sys.exit(1)

    if args.head is not None and args.head < 1:
        print("Error: --head value must be positive")
        sys.exit(1)

    if args.tail is not None and args.tail < 1:
        print("Error: --tail value must be positive")
        sys.exit(1)

    csv_parser = CSVParser(
        input_file=args.input_file,
        skip_headers=args.skip_header,
        delimiter=args.delimiter,
        verbose=args.verbose,
    )

    try:
        csv_parser.parse()

        if args.head:
            csv_parser.head(int(args.head))
        elif args.tail:
            csv_parser.tail(int(args.tail))

        return 0
    except Exception as e:
        raise e


if __name__ == "__main__":
    main()
