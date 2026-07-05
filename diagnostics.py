import json
import os
import platform
import subprocess
from datetime import datetime
from pathlib import Path


REPORTS_DIR = Path("reports")
REPORTS_DIR.mkdir(exist_ok=True)


def run_command(command: list[str]) -> str:
    """
    Safely runs a system command and returns output.
    Uses a list instead of shell=True to reduce command injection risk.
    """
    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            check=False
        )
        if result.stdout:
            return result.stdout.strip()
        return result.stderr.strip()
    except FileNotFoundError:
        return f"Command not found: {command[0]}"
    except Exception as error:
        return f"Error running command {command}: {error}"


def get_system_diagnostics() -> dict:
    """
    Collects local system diagnostics using Linux/macOS CLI tools.
    The project requirement asks for commands like ps, free, df, top, ss/netstat.
    This supports both Linux and macOS where possible.
    """
    os_name = platform.system().lower()

    diagnostics = {
        "timestamp": datetime.now().isoformat(),
        "system": platform.system(),
        "machine": platform.machine(),
        "cpu_process_summary": run_command(["ps", "aux"]),
        "disk_usage": run_command(["df", "-h"]),
        "top_snapshot": run_command(["top", "-l", "1"]) if os_name == "darwin" else run_command(["top", "-bn1"]),
    }

    if os_name == "linux":
        diagnostics["memory_usage"] = run_command(["free", "-h"])
        diagnostics["network_connections"] = run_command(["ss", "-tuln"])
    else:
        diagnostics["memory_usage"] = run_command(["vm_stat"])
        diagnostics["network_connections"] = run_command(["netstat", "-an"])

    return diagnostics


def print_summary_report(diagnostics: dict) -> None:
    """
    Prints a readable summary report to the terminal.
    """
    print("\n========== SRE LOCAL DIAGNOSTICS REPORT ==========")
    print(f"Timestamp: {diagnostics['timestamp']}")
    print(f"System: {diagnostics['system']} ({diagnostics['machine']})")

    print("\n--- Disk Usage ---")
    print(diagnostics["disk_usage"])

    print("\n--- Memory Usage ---")
    print(diagnostics["memory_usage"])

    print("\n--- Network Connections ---")
    print(diagnostics["network_connections"][:2000])

    print("\n--- Process Snapshot ---")
    print(diagnostics["cpu_process_summary"][:2000])

    print("\nReport complete.")
    print("=================================================\n")


def save_report(diagnostics: dict) -> str:
    """
    Saves diagnostics report as JSON for persistent performance history.
    """
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_path = REPORTS_DIR / f"diagnostics_{timestamp}.json"

    with open(report_path, "w", encoding="utf-8") as file:
        json.dump(diagnostics, file, indent=4)

    return str(report_path)


def run_diagnostics_workflow() -> None:
    """
    Full diagnostics workflow used by main.py.
    """
    diagnostics = get_system_diagnostics()
    print_summary_report(diagnostics)
    report_path = save_report(diagnostics)
    print(f"Saved report to: {report_path}")