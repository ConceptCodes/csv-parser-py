# CSV Parser

A command-line tool for parsing and analyzing CSV files with support for custom delimiters, header handling, and data inspection utilities.

## Features

- Parse CSV files with customizable delimiters
- Skip header rows when needed
- Display first N rows (head) or last N rows (tail) of the data
- Verbose parsing mode with timing information
- Built-in error handling for file validation
- Clean data structure using Pydantic models

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/conceptcodes/csv-parser-py.git
   cd csv-parser-py
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Basic Usage

Parse a CSV file with default settings (comma delimiter, includes headers):

```bash
python main.py assets/sample.csv
```

### Command Line Options

```bash
python main.py [input_file] [options]
```

**Arguments:**
- `input_file`: Path to the input CSV file (required)

**Options:**
- `-d, --delimiter`: CSV delimiter (default: comma)
- `--skip-header`: Skip the first row (header)
- `-v, --verbose`: Enable verbose output with parsing time
- `--head N`: Display the first N rows of the CSV file
- `--tail N`: Display the last N rows of the CSV file

### Examples

1. **Parse with custom delimiter:**
   ```bash
   python main.py data.csv -d ";"
   ```

2. **Skip headers and show verbose output:**
   ```bash
   python main.py data.csv --skip-header -v
   ```

3. **Display first 5 rows:**
   ```bash
   python main.py assets/sample.csv --head 5
   ```

4. **Display last 3 rows:**
   ```bash
   python main.py assets/sample.csv --tail 3
   ```

5. **Combine options:**
   ```bash
   python main.py data.csv -d "|" --skip-header -v --head 10
   ```

## Project Structure

```
csv-parser/
├── main.py              # Entry point with command-line interface
├── requirements.txt     # Project dependencies
├── README.md           # Project documentation
├── assets/
│   └── sample.csv      # Sample CSV file for testing
└── src/
    ├── model.py        # Pydantic data models
    └── parser.py       # Core CSV parsing logic
```

## Code Overview

### Core Components

1. **`main.py`**: Command-line interface using argparse for user interaction
2. **`src/parser.py`**: Contains the `CSVParser` class with parsing logic and data display methods
3. **`src/model.py`**: Defines the `CSV` Pydantic model for structured data representation

### Key Classes

#### CSVParser
The main parsing class that handles:
- File validation and reading
- Row-by-row parsing with custom delimiters  
- Header extraction and validation
- Data cleaning (strip whitespace)
- Performance timing
- Data display utilities (head/tail)

#### CSV Model
A Pydantic model that structures the parsed data:
- `headers`: List of column headers
- `row_count`: Total number of data rows
- `rows`: List of data rows (each row is a list of strings)

## Sample Data

The project includes a sample CSV file (`assets/sample.csv`) with the following structure:

| id | name     | age | city          |
|----|----------|-----|---------------|
| 1  | Emma     | 28  | New York      |
| 2  | Liam     | 34  | Los Angeles   |
| 3  | Olivia   | 22  | Chicago       |
| ... | ...     | ... | ...           |

## Error Handling

The parser includes robust error handling for:
- Missing input files (`FileNotFoundError`)
- Invalid header rows (empty string validation)
- General parsing exceptions with proper error propagation

## Dependencies

- **pydantic**: For data validation and structured models

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is open source. Please refer to the LICENSE file for details.