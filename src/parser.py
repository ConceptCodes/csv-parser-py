import os
import time
from typing import Optional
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

        if not delimiter or len(delimiter) != 1:
            raise ValueError("Delimiter must be a single character")

        self.input_file = input_file
        self.delimiter = delimiter
        self.skip_headers = skip_headers
        self.verbose = verbose
        self.data: Optional[CSV] = None

    def parse(self) -> CSV:
        try:
            start = time.time()
            self.data = CSV()

            if not os.access(self.input_file, os.R_OK):
                raise PermissionError(f"Cannot read file: {self.input_file}")

            if self.verbose:
                print(f"Begin parsing of '{self.input_file}'")

            file_size = os.path.getsize(self.input_file)
            if file_size > 100 * 1024 * 1024:  # 100MB
                print(f"Warning: Large file detected ({file_size / 1024 / 1024:.1f}MB)")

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
            return self.data
        except UnicodeDecodeError:
            raise ValueError(
                f"File encoding error. Try saving the file as UTF-8: {self.file_path}"
            )
        except Exception as e:
            raise RuntimeError(f"Failed to parse CSV file: {str(e)}")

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
