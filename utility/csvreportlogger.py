import csv
import os
from datetime import datetime
from testdata import config


class CSVReporter:
    """
    A CSV-based reporting utility that logs automation test execution
    results in a structured and readable format.

    Each test case is printed as a separate section with:
        Testcase Name: <NAME>
        timestamp,testcase,keyword,item,expected,actual,status,message

    All subsequent log entries are appended under the same section.
    """
    FILE_PATH = config.reports

    @staticmethod
    def _ensure_file():
        """
                Ensure the report directory and file exist."""
        os.makedirs(os.path.dirname(CSVReporter.FILE_PATH), exist_ok=True)

        if not os.path.isfile(CSVReporter.FILE_PATH):
            with open(CSVReporter.FILE_PATH, "w", encoding="utf-8") as f:
                f.write("")

    @staticmethod
    def start_testcase(testcase_name):
        """
        Start a new test case section in the CSV report.

        This writes two parts:
        1. A readable header line:
               Testcase Name: <testcase_name>
        2. A CSV header row for structured logs:
               timestamp,testcase,keyword,item,expected,actual,status,message
        """
        CSVReporter._ensure_file()

        with open(CSVReporter.FILE_PATH, "a", newline="", encoding="utf-8") as f:
            # Section Header
            f.write(f"\nTestcase Name: {testcase_name}\n")

            # CSV Column Header
            writer = csv.writer(f)
            writer.writerow([
                "timestamp",
                "testcase",
                "keyword",
                "item",
                "expected",
                "actual",
                "status",
                "message"
            ])

    @staticmethod
    def log(testcase, keyword, item, expected, actual, status, message):
        """
           Log a single test execution step into the CSV.
        """
        CSVReporter._ensure_file()
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        with open(CSVReporter.FILE_PATH, "a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)

            writer.writerow([
                timestamp,
                testcase,
                keyword,
                item,
                expected,
                actual,
                status,
                message
            ])