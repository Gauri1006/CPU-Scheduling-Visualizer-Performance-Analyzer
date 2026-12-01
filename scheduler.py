"""
Interactive CPU Scheduling Simulator
------------------------------------
Operating System (ENCS351) - Capstone Project

Algorithms : FCFS, SJF (Non-Preemptive), Priority (Non-Preemptive), Round Robin
Metrics    : Completion Time (CT), Turnaround Time (TAT),
             Waiting Time (WT), Response Time (RT)
Output     : Gantt chart (Plotly), results table (Pandas), comparison

Run:  python scheduler.py
"""

import argparse
import sys
from collections import deque

import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots


# ---------------------------------------------------------------------------
# 1. Process input and management
# ---------------------------------------------------------------------------
class Process:
    """A single process: PID, arrival time, burst time and priority."""

    def __init__(self, pid, arrival, burst, priority=1, order=0):
        self.pid = pid
        self.arrival = arrival
        self.burst = burst
        self.priority = priority
        self.order = order  # input order, used to break ties


SAMPLE_PROCESSES = [
    Process("P1", 0, 8, 2, 0),
    Process("P2", 1, 4, 1, 1),
    Process("P3", 2, 9, 4, 2),
    Process("P4", 3, 5, 3, 3),
]


def read_int(prompt, minimum):
    """Keep asking until the user types an integer >= minimum."""
    while True:
        text = input(prompt).strip()
        try:
            value = int(text)
        except ValueError:
            print("  Invalid input. Please enter a whole number.")
            continue
        if value < minimum:
            print(f"  Value must be at least {minimum}.")
            continue
        return value


def read_processes():
    """Collect process details from the user with basic validation."""
    n = read_int("Number of processes: ", 1)
    processes, used = [], set()
    for i in range(n):
        print(f"\nProcess {i + 1}")
        while True:
            pid = input(f"  Process ID [P{i + 1}]: ").strip() or f"P{i + 1}"
            if pid in used:
                print("  PID already used. Enter a unique PID.")
                continue
            used.add(pid)
            break
        arrival = read_int("  Arrival time (>= 0): ", 0)
        burst = read_int("  Burst time (>= 1): ", 1)
        priority = read_int("  Priority (lower number = higher priority): ", 1)
        processes.append(Process(pid, arrival, burst, priority, i))
    return processes


def processes_table(processes):
    return pd.DataFrame(
        [{"PID": p.pid, "AT": p.arrival, "BT": p.burst,
          "Priority": p.priority} for p in processes]
    )


# ---------------------------------------------------------------------------
# 2. Scheduling engine
#    Every algorithm returns:
#      segments : list of (pid, start, end)  - "Idle" marks CPU idle time
#      first    : dict pid -> time of first CPU start
#      finish   : dict pid -> completion time
# ---------------------------------------------------------------------------
def _merge(segments):
    """Join back-to-back segments of the same process for a cleaner chart."""
    merged = []
    for pid, start, end in segments:
        if merged and merged[-1][0] == pid and merged[-1][2] == start:
            merged[-1] = (pid, merged[-1][1], end)
        else:
            merged.append((pid, start, end))
    return merged


def fcfs(processes):
    segments, first, finish = [], {}, {}
    time = 0
    for p in sorted(processes, key=lambda p: (p.arrival, p.order)):
        if time < p.arrival:
            segments.append(("Idle", time, p.arrival))
            time = p.arrival
        first[p.pid] = time
        segments.append((p.pid, time, time + p.burst))
        time += p.burst
        finish[p.pid] = time
    return _merge(segments), first, finish


def sjf_non_preemptive(processes):
    segments, first, finish = [], {}, {}
    pending = sorted(processes, key=lambda p: (p.arrival, p.order))
    time = 0
    while pending:
        ready = [p for p in pending if p.arrival <= time]
        if not ready:  # CPU idle until the next process arrives
            nxt = min(p.arrival for p in pending)
            segments.append(("Idle", time, nxt))
            time = nxt
            continue
        p = min(ready, key=lambda p: (p.burst, p.arrival, p.order))
        pending.remove(p)
        first[p.pid] = time
        segments.append((p.pid, time, time + p.burst))
        time += p.burst
        finish[p.pid] = time
    return _merge(segments), first, finish


def priority_non_preemptive(processes):
    segments, first, finish = [], {}, {}
    pending = sorted(processes, key=lambda p: (p.arrival, p.order))
    time = 0
    while pending:
        ready = [p for p in pending if p.arrival <= time]
        if not ready:
            nxt = min(p.arrival for p in pending)
            segments.append(("Idle", time, nxt))
            time = nxt
            continue
        p = min(ready, key=lambda p: (p.priority, p.arrival, p.order))
        pending.remove(p)
        first[p.pid] = time
        segments.append((p.pid, time, time + p.burst))
        time += p.burst
        finish[p.pid] = time
    return _merge(segments), first, finish


def round_robin(processes, quantum):
    segments, first, finish = [], {}, {}
    arrivals = sorted(processes, key=lambda p: (p.arrival, p.order))
    remaining = {p.pid: p.burst for p in processes}
    queue, idx, time = deque(), 0, 0

    def admit(now):
        nonlocal idx
        while idx < len(arrivals) and arrivals[idx].arrival <= now:
            queue.append(arrivals[idx])
            idx += 1

    while len(finish) < len(processes):
        admit(time)
        if not queue:  # nothing ready: jump to the next arrival
            nxt = arrivals[idx].arrival
            segments.append(("Idle", time, nxt))
            time = nxt
            continue
        p = queue.popleft()
        first.setdefault(p.pid, time)
        run = min(quantum, remaining[p.pid])
        segments.append((p.pid, time, time + run))
        time += run
        remaining[p.pid] -= run
        admit(time)  # new arrivals go in BEFORE the preempted process
        if remaining[p.pid] > 0:
            queue.append(p)
        else:
            finish[p.pid] = time
    return _merge(segments), first, finish


# ---------------------------------------------------------------------------
# 3. Metric calculation   TAT = CT - AT,  WT = TAT - BT,  RT = first start - AT
# ---------------------------------------------------------------------------
def calculate_metrics(processes, first, finish):
    rows = []
    for p in sorted(processes, key=lambda p: p.order):
        ct = finish[p.pid]
        tat = ct - p.arrival
        wt = tat - p.burst
        rt = first[p.pid] - p.arrival
        rows.append(
            {"PID": p.pid, "AT": p.arrival, "BT": p.burst,
             "CT": ct, "TAT": tat, "WT": wt, "RT": rt}
        )
    return pd.DataFrame(rows)


def averages(df):
    return {m: float(round(df[m].mean(), 2)) for m in ("TAT", "WT", "RT")}


def run_algorithm(name, processes, quantum=None):
    """Run one algorithm by name and return (segments, metrics dataframe)."""
    if name == "FCFS":
        segments, first, finish = fcfs(processes)
    elif name == "SJF":
        segments, first, finish = sjf_non_preemptive(processes)
    elif name == "Priority":
        segments, first, finish = priority_non_preemptive(processes)
    elif name == "RR":
        segments, first, finish = round_robin(processes, quantum)
    else:
        raise ValueError(f"Unknown algorithm: {name}")
    return segments, calculate_metrics(processes, first, finish)


def full_name(name, quantum=None):
    return {
        "FCFS": "First Come First Serve (FCFS)",
        "SJF": "Shortest Job First (Non-Preemptive)",
        "Priority": "Priority Scheduling (Non-Preemptive)",
        "RR": f"Round Robin (Time Quantum = {quantum})",
    }[name]


# ---------------------------------------------------------------------------
# 4. Gantt chart generation (Plotly)
# ---------------------------------------------------------------------------
PALETTE = [
    "#4C78A8", "#F58518", "#54A24B", "#E45756", "#B279A2",
    "#72B7B2", "#EECA3B", "#FF9DA6", "#9D755D", "#8C6BB1",
]


def colour_map(processes):
    cmap = {p.pid: PALETTE[i % len(PALETTE)] for i, p in enumerate(processes)}
    cmap["Idle"] = "#D3D3D3"
    return cmap
