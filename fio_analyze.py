import sys
import re
from pathlib import Path

def parse_fio_output(text):
    tests = {}

    bw_pattern = re.compile(r"BW=[\d\.]+[KMG]iB/s\s*\(([\d\.]+[kMGT]B/s)\)")
    iops_pattern = re.compile(r"IOPS=(\d+)")
    lat_pattern = re.compile(r"lat\s*\((msec|usec)\).*?avg=([\d\.]+)", re.S)
    util_pattern = re.compile(r"util=(\d+\.\d+)%")

    # Test sections
    blocks = {
        "write_throughput": r"write_throughput.*?\n.*?BW=.*",
        "write_iops":       r"write_iops.*?\n.*?BW=.*",
        "read_throughput":  r"read_throughput.*?\n.*?BW=.*",
        "read_iops":        r"read_iops.*?\n.*?BW=.*"
    }

    for key, block_pattern in blocks.items():
        m = re.search(block_pattern, text, re.S)
        if not m:
            continue
        block = m.group(0)

        bw_m = bw_pattern.search(block)
        iops_m = iops_pattern.search(block)
        lat_m = lat_pattern.search(block)
        util_m = util_pattern.search(block)

        # Latency always in msec
        if lat_m:
            unit = lat_m.group(1)
            value = float(lat_m.group(2))
            if unit == "usec":
                value = round(value / 1000, 3)
            latency = f"{value} msec"
        else:
            latency = "-"

        tests[key] = {
            "BW": bw_m.group(1) if bw_m else "-",
            "IOPS": iops_m.group(1) if iops_m else "-",
            "Latency": latency,
            "Utilization": f"{util_m.group(1)}%" if util_m else "-"
        }

    return tests


def print_table(tests):
    mapping = {
        "write_throughput": "Write Throughput (Sequential Write)",
        "write_iops":       "Write IOPS (Random Write)",
        "read_throughput":  "Read Throughput (Sequential Read)",
        "read_iops":        "Read IOPS (Random Read)"
    }

    print(f"{'Test Name':40} {'BW':15} {'IOPS':10} {'Latency(avg)':15} {'Utilization':12}")
    print("-" * 95)

    for key in mapping:
        if key in tests:
            t = tests[key]
            print(f"{mapping[key]:40} {t['BW']:15} {t['IOPS']:10} {t['Latency']:15} {t['Utilization']:12}")


def main():
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <fio_output_file>")
        sys.exit(1)

    file_path = Path(sys.argv[1])
    if not file_path.exists():
        print(f"Error: File not found: {file_path}")
        sys.exit(1)

    text = file_path.read_text(encoding="utf-8", errors="ignore")
    tests = parse_fio_output(text)

    if not tests:
        print("No fio test patterns found in the provided file.")
        sys.exit(1)

    print_table(tests)


if __name__ == "__main__":
    main()
