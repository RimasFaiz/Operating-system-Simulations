# CPU & Banker's Algorithm Simulations

This repository contains two Python scripts that demonstrate classic operating system algorithms:

- `part1(CPU algorithms).py` — implementations of CPU scheduling algorithms (FCFS, SJF (non-preemptive), Priority (preemptive and non-preemptive), and Round Robin) with textual Gantt chart output and consolidated execution traces.
- `Part 2(Banker's).py` — a Banker's Algorithm implementation for resource allocation, safety checking, and interactive resource requests with an available-resources bar plot.

---

## Table of contents

- Features
- Requirements
- Installation
- Usage
  - CPU algorithms (part1(CPU algorithms).py)
  - Banker's algorithm (Part 2(Banker's).py)
- Example inputs
- What the scripts output
- Notes & troubleshooting
- Improvements & next steps
- License

---

## Features

part1(CPU algorithms).py
- Interactive input for a list of processes (PID, arrival time, burst time, priority).
- Implements:
  - FCFS (First-Come, First-Served)
  - SJF (Shortest Job First) — simplified non-preemptive variant
  - Non-preemptive Priority scheduling
  - Preemptive Priority scheduling
  - Round Robin scheduling (user-specified time quantum)
- Produces:
  - A textual Gantt chart
  - Consolidated execution trace
  - Turn-around and waiting times per process and average waiting times

Part 2(Banker's).py
- Interactive Banker's Algorithm:
  - Displays Max, Allocation, Need matrices and Available vector
  - Safety-state check and safe sequence detection
  - Allows processes to make resource requests; grants or denies based on safety check
  - Shows an updated bar plot of available resources (requires a GUI-capable environment)

---

## Requirements

- Python 3.8+ (should work on 3.8 — 3.11)
- Third-party packages:
  - numpy
  - pandas
  - matplotlib

Install requirements with pip:

```bash
pip install numpy pandas matplotlib
```

(or add a `requirements.txt` and run `pip install -r requirements.txt`)

---

## Installation

1. Clone or download this repository.
2. From the project folder, ensure dependencies are installed (see Requirements).
3. The scripts are interactive and run from the terminal.

Note: Some filenames contain spaces and parentheses (e.g., `Part 2(Banker's).py`, `part1(CPU algorithms).py`). Use quotes when running them, or rename the files to simpler names (recommended).

Example rename suggestions:
- `Part 2(Bankers).py`
- `part1_cpu_algorithms.py`

---

## Usage

Run each script from a terminal.

CPU algorithms:
```bash
python "part1(CPU algorithms).py"
```
or, if renamed:
```bash
python part1_cpu_algorithms.py
```

Banker's algorithm:
```bash
python "Part 2(Banker's).py"
```
or, if renamed:
```bash
python bankers.py
```

Follow the interactive prompts for inputs. Both scripts expect space-separated numeric values for vectors or matrix rows.

---

## Input format and examples

### CPU algorithms (interactive)
- First, enter the number of processes.
- For each process you will be prompted:
  - Process ID (e.g., `P1`, `P2`)
  - Arrival time (integer)
  - Burst time (integer)
  - Priority (integer; lower number = higher priority)

Example:
```
Please Enter the number of processes: 3

Enter details for Process 1:
Enter Process ID (e.g., P1): P1
Enter Arrival time: 0
Enter Burst time: 4
Enter priority (e.g., 1): 2

Enter details for Process 2:
Enter Process ID (e.g., P2): P2
Enter Arrival time: 1
Enter Burst time: 3
Enter priority (e.g., 1): 1

Enter details for Process 3:
Enter Process ID (e.g., P3): P3
Enter Arrival time: 2
Enter Burst time: 2
Enter priority (e.g., 1): 3
```

After running the algorithms you will be prompted for a time quantum for Round Robin.

### Banker's Algorithm (interactive)
- Enter number of processes `n` and number of resources `m`.
- Enter Available vector (m integers).
- For each process `Pi` (i from 0..n-1), enter:
  - Max vector (m integers): `Max P0: ...`
  - Allocation vector (m integers): `Allocation P0: ...`

Example (classic-style):
```
The Number of processes: 5
The Number of resources: 3
Available: 3 3 2

Max P0: 7 5 3
Allocation P0: 0 1 0

Max P1: 3 2 2
Allocation P1: 2 0 0

Max P2: 9 0 2
Allocation P2: 3 0 2

Max P3: 2 2 2
Allocation P3: 2 1 1

Max P4: 4 3 3
Allocation P4: 0 0 2
```

After initial display and safety check, the script will ask for process requests:
```
Process Making Request: 1
Request Vector: 1 0 2
```

The script will respond whether the request is granted or denied and update tables/plot.

---

## What the scripts output

part1(CPU algorithms).py
- For each scheduling algorithm:
  - A printed Gantt chart (text)
  - Consolidated trace listing each time slice: start - end and PID
  - A table of processes with Arrival, Burst, Priority, Turn-around, Waiting time
  - Average waiting time

Part 2(Banker's).py
- Printed Max, Allocation, Need matrices and Available vector
- Safety state result (safe/unsafe); if safe, prints safe sequence
- On resource requests: grant/deny message and updated matrices
- A matplotlib bar chart showing current available resources

Note: The Banker's bar chart will open a GUI window when executed in an environment with display support. In headless environments (e.g., some servers), plotting may fail; see Troubleshooting below.

---
