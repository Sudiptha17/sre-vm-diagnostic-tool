import re
from collections import Counter
from pathlib import Path


def parse_log_file(file_path: str) -> dict:
    """
    Parses a log file and counts common error patterns.
    """
    path = Path(file_path)

    if not path.exists():
        return {
            "error": f"Log file not found: {file_path}"
        }

    text = path.read_text(encoding="utf-8", errors="ignore")

    patterns = {
        "ERROR": r"\bERROR\b",
        "WARNING": r"\bWARNING\b|\bWARN\b",
        "FAILED": r"\bFAILED\b|\bFAIL\b",
        "TIMEOUT": r"\bTIMEOUT\b|\btimed out\b",
        "EXCEPTION": r"\bEXCEPTION\b|\bException\b",
        "CRITICAL": r"\bCRITICAL\b"
    }

    counts = {}
    for label, pattern in patterns.items():
        counts[label] = len(re.findall(pattern, text, flags=re.IGNORECASE))

    lines = text.splitlines()
    top_error_lines = [
        line for line in lines
        if re.search(r"error|failed|exception|timeout|critical", line, re.IGNORECASE)
    ][:10]

    return {
        "file": file_path,
        "total_lines": len(lines),
        "counts": counts,
        "sample_error_lines": top_error_lines
    }


def run_log_parser_workflow() -> None:
    """
    Interactive workflow for parsing a log file.
    """
    file_path = input("Enter log file path, example logs/sample.log: ").strip()
    result = parse_log_file(file_path)

    print("\n========== LOG PARSER REPORT ==========")

    if "error" in result:
        print(result["error"])
        return

    print(f"File: {result['file']}")
    print(f"Total lines: {result['total_lines']}")

    print("\nError Frequency:")
    for key, value in result["counts"].items():
        print(f"{key}: {value}")

    print("\nSample Error Lines:")
    for line in result["sample_error_lines"]:
        print(f"- {line}")

    print("=======================================\n")