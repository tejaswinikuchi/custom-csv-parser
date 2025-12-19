# Custom CSV Parser from Scratch (Python)

## Overview
This project implements a custom CSV reader and writer from scratch in Python
without using the built-in `csv` module. The goal of this task is to understand
how CSV parsing works internally, including handling edge cases such as quoted
fields, escaped quotes, and multiline fields.

The implementation focuses on correctness, streaming file processing, and
clarity of logic rather than performance.

---

## Features

### CustomCsvReader
- Implemented as an iterator
- Reads CSV files in a streaming manner (no full file load)
- Handles:
  - Comma-separated fields
  - Quoted fields
  - Escaped double quotes (`""`)
  - Newlines inside quoted fields

### CustomCsvWriter
- Writes CSV files from lists of rows
- Automatically quotes fields when required
- Escapes internal double quotes correctly
- Output is compatible with standard CSV readers

---

## Project Structure

custom_csv_parser/
│
├── custom_csv/
│ ├── reader.py
│ └── writer.py
│
├── generate_data.py
├── benchmark.py
└── README.md


---

## Usage

### Reading a CSV file

```python
from custom_csv.reader import CustomCsvReader

reader = CustomCsvReader("data.csv")
for row in reader:
    print(row)

Writing a CSV file
from custom_csv.writer import CustomCsvWriter

data = [
    ["name", "comment"],
    ["Teja", "Hello, world"],
    ["Alex", 'He said "Hi"']
]

writer = CustomCsvWriter("output.csv")
writer.write_all(data)
writer.close()

Benchmarking

A benchmark was performed using a synthetically generated CSV file
with 10,000 rows and 5 columns, containing commas, quotes, and newlines.

Results
Operation	Custom Implementation (s)	Python csv module (s)
Reader	~2.5	~0.03
Writer	~2.6	~0.07
Analysis

The custom implementation is significantly slower than Python’s built-in
csv module. This is expected because the standard library implementation
is written in optimized C code, while this project uses pure Python and
character-by-character parsing.

The objective of this task was correctness and understanding CSV internals,
not performance optimization.

What I Learned

How CSV parsing requires state management rather than simple line splitting

Handling complex edge cases like escaped quotes and multiline fields

Implementing streaming file processing using Python iterators

Performance trade-offs between pure Python and C-optimized libraries

Conclusion

This project provided hands-on experience in low-level file parsing and data
serialization. While Python’s standard csv module should be used in production,
building a custom parser helped develop a deeper understanding of how such tools
work internally.
Both the reader and writer support usage via Python context managers (with statement) for safe file handling.