import os
import time
from src.model import CSV


class CSVParser:
    def __init__(
        self,
        input_file: str,
        delimiter: str = ",",
        skip_headers: bool = False,
        verbose: bool = False,
    ):
        if not os.path.exists(input_file):
            raise FileNotFoundError(f"Error: Input file '{input_file}' not found")
        self.input_file = input_file
        self.delimiter = delimiter
        self.skip_headers = skip_headers
        self.verbose = verbose
        self.data = CSV()

    def parse(self):
        start = time.time()
        if self.verbose:
            print(f"Begin parsing of '{self.input_file}'")

        row_count = 0

        with open(file=self.input_file, mode="r", encoding="utf8") as f:
            for line in f:
                items = line.split(self.delimiter)

                if row_count == 0 and not self.skip_headers:
                    headers = self._clean_row(items)
                    if len(items) != len(headers):
                        raise ValueError("Headers cannot contain any empty strings")
                    self.data.headers = headers
                else:
                    self.data.rows.append(self._clean_row(items))

                row_count += 1

        self.data.row_count = row_count - 1
        end = time.time()

        if self.verbose:
            duration = end - start
            print(
                f"Parsing completed in {duration:.4f} seconds. Total rows parsed: {self.data.row_count}\n"
            )

    def _clean_row(self, row: list[str]):
        return [item.strip() for item in row]

    def _display_headers(self):
        if not self.skip_headers:
            print(self.data.headers)
        count = 10 * len(
            self.data.headers
        )  # ideally this should be based on character count of the largest row, and then evenly spaced
        print(count * "=")

    def head(self, count=10):
        self._display_headers()
        for row in self.data.rows[:count]:
            print(row, end="\n")

    def tail(self, count=10):
        self._display_headers()
        for row in self.data.rows[-count:]:
            print(row, end="\n")

    def print_row(self, row_index: int):
        if 0 > row_index < self.data.row_count:
            raise ValueError(
                f"row index must be inclusive between 0 and {self.data.row_count}"
            )
        self._display_headers()
        print(self.data.rows[row_index], end="\n")

    def print_column(self, column_name: str):
        try:
            column_index = self.data.headers.index(column_name)
        except ValueError:
            raise (
                f"{column_name} not in headers [{f"{self.delimiter.join(self.data.headers)}"}]"
            )
        print([col[column_index] for col in self.data.rows], end="\n")
