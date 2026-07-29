Log Analyzer — Python CLI Tool

A lightweight, modular, and extensible Python command‑line tool for parsing log files, extracting insights, detecting patterns, and generating structured JSON reports.
Built with clean architecture, decorators, generators, and reusable modules.

Features

Parse logs line‑by‑line using a generator

Extract timestamp, log level, and message

Count log levels (INFO, WARNING, ERROR, etc.)

Detect slow operations (messages containing ms)

Keyword scanning (--keywords error timeout failed)

JSON report generation

Modular architecture (parser/, analyzer/, utils/)

CLI interface using argparse

Execution time measurement using decorators

Clean and extensible codebase

log_analyzer/
│
├── data/
│   └── sample_logs.txt
│
├── reports/
│   └── (generated JSON reports)
│
├── src/
│   ├── main.py
│   ├── parser/
│   │   ├── __init__.py
│   │   └── log_reader.py
│   ├── analyzer/
│   │   ├── __init__.py
│   │   └── log_analyzer.py
│   ├── utils/
│       ├── __init__.py
│       ├── decorators.py
│       └── file_writer.py

How to Run
python src/main.py --input data/sample_logs.txt --output reports/report.json

Installation
git clone https://github.com/<your-username>/log-analyzer.git






