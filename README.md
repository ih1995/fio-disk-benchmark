# fio-disk-benchmark

A lightweight and automated **disk benchmarking toolkit** built around [FIO](https://github.com/axboe/fio), designed to evaluate both **throughput** and **IOPS** performance for storage devices.  
It supports sequential and random workloads for both read and write operations, and provides an optional parser for easy-to-read performance summaries.

---

## Overview
The project consists of two core components:

1. **fio_core.sh** - the main shell script that runs multiple `fio` tests covering different IO patterns.
2. **fio_analyze.py** - a Python utility that parses the FIO output and produces a clean, English-formatted performance table.

This toolset is ideal for environments where consistent, repeatable disk performance benchmarking is required-such as validating TrueNAS, ZFS, or Linux storage configurations.

---

## Features
| Feature | Description |
|----------|-------------|
| Sequential Write Test | Measures write throughput with 1 MB block size (4 parallel jobs, iodepth=64). |
| Random Write Test | Measures write IOPS with 4 KB block size (iodepth=64). |
| Sequential Read Test | Measures read throughput with 1 MB block size (4 parallel jobs, iodepth=64). |
| Random Read Test | Measures read IOPS with 4 KB block size (iodepth=64). |
| Output Analyzer | Extracts BW, IOPS, average latency, and utilization metrics automatically. |

---

## Requirements
- Linux system with **bash** and **Python 3.6+**
- `fio` installed (`sudo apt install fio` or `yum install fio`)

---

## Usage
### 1. Run the benchmark
```bash
bash fio_core.sh /path/to/testdir
```
> The directory is created automatically if it doesn’t exist.

Each test will run for **60 seconds** and print its FIO summary in the terminal. Temporary files are automatically removed after each test.

### 2. Analyze the results
Save the output of `fio_core.sh` to a file and parse it using:
```bash
python3 fio_analyze.py fio_output.txt
```

---

## Example Output
```
Test Name                               BW              IOPS       Latency(avg)   Utilization
-----------------------------------------------------------------------------------------------
Write Throughput (Sequential Write)     225MB/s         900        3.2 msec       99.5%
Write IOPS (Random Write)               80MB/s          20000      1.8 msec       99.1%
Read Throughput (Sequential Read)       240MB/s         950        2.9 msec       99.6%
Read IOPS (Random Read)                 85MB/s          21000      1.7 msec       99.3%
```

---

## How It Works
- The **Bash script** executes a sequence of FIO jobs designed according to official Google Cloud storage benchmarking recommendations.
- Each stage tests a specific IO pattern (sequential/random, read/write) under controlled conditions (block size, parallel jobs, iodepth).
- Results can be captured and later parsed with the Python analyzer.

---

## File Details
### fio_core.sh
Performs four main tests:
- **write_throughput** — Sequential 1MB write, 4 jobs, 64 iodepth.
- **write_iops** — Random 4KB write, 64 iodepth.
- **read_throughput** — Sequential 1MB read, 4 jobs, 64 iodepth.
- **read_iops** — Random 4KB read, 64 iodepth.

### fio_analyze.py
Parses the FIO raw output and extracts:
- Bandwidth (exact MB/s or GiB/s value inside parentheses)
- IOPS
- Average latency (always normalized to milliseconds)
- Device utilization percentage (if available)

---

## Example Workflow
```bash
# Run benchmark and save output
bash fio_core.sh /mnt/testdisk | tee fio_results.txt

# Parse results into a readable summary
python3 fio_analyze.py fio_results.txt
```

---

## License

The Hand Project is licensed under the GNU General Public License v3.0 (GPL‑3.0).

You are free to use, modify, and distribute this software, provided that:
- All redistributions must include the same license and attribution.
- Any derivative work must be released under GPL‑3.0 as well.
- There is no warranty; this software is provided “as is”.

For full license terms, see: [https://www.gnu.org/licenses/gpl-3.0.txt](https://www.gnu.org/licenses/gpl-3.0.txt)

---

## Author Notes
This script is part of the **Homayouni.info Infrastructure Toolkit**, a collection of deployment and observability automation utilities designed for reliability and minimal user intervention.

**Please note that this is a personal project, and before deploying it in a production environment, you should review the systemd service file and reconsider the way the Python Flask application is executed.**

---

## Credits
- **Solution design & algorithms** – *Iman Homayouni*  
- **Documentation** – *ChatGPT (OpenAI)*  
© 2025 Homayouni.info