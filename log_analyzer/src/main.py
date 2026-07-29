import argparse
import logging
from parser.log_reader import read_logs
from analyzer.log_analyzer import analyze_logs
from utils.file_writer import write_json_report
from utils.decorators import time_it


@time_it
def main():
    parser = argparse.ArgumentParser(description="Log Analyzer CLI Tool")
    parser.add_argument("--input", required=True, help="Path to log file")
    parser.add_argument("--output", required=True, help="Path to JSON report")
    parser.add_argument("--keywords", nargs="*", help="Keywords to detect", default=[])
    args = parser.parse_args()

    logging.info("Reading logs...")
    logs = read_logs(args.input)

    logging.info("Analyzing logs...")
    report = analyze_logs(logs, args.keywords)

    logging.info("Writing report...")
    write_json_report(args.output, report)

    logging.info("Analysis complete.")


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(levelname)s - %(message)s")
    main()
