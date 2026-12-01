# CPU Scheduling Visualizer & Performance Analyzer

A Python-based interactive application that simulates and visualizes CPU scheduling algorithms and analyzes their performance using standard Operating System metrics.

## About the Project

CPU Scheduling Visualizer & Performance Analyzer is an educational project developed as part of the Operating Systems (ENCS351) capstone project.

CPU scheduling is an essential function of an operating system that determines which process gets access to the CPU and for how long.

This application allows users to enter process details, select or compare scheduling algorithms, visualize execution sequences through Gantt charts, and analyze scheduling performance using calculated metrics.

## Problem Statement

When multiple processes are waiting for CPU execution, the operating system must decide which process should execute first.

Manually calculating execution sequences, waiting times, turnaround times and response times can be time-consuming and error-prone.

This project provides an interactive way to simulate different CPU scheduling algorithms, visualize their execution and compare their performance using the same set of process inputs.

## Objectives

- Understand CPU scheduling and process management.
- Implement different CPU scheduling algorithms.
- Generate Gantt charts to visualize process execution.
- Calculate process-wise scheduling metrics.
- Compare the performance of scheduling algorithms.
- Connect theoretical Operating System concepts with practical programming.

## Features

### 1. Process Input

Users can enter the following details for each process:

| Parameter | Description |
|---|---|
| Process ID | Unique identifier of a process |
| Arrival Time | Time at which a process enters the ready queue |
| Burst Time | CPU execution time required by a process |
| Priority | Priority assigned to a process |

### 2. CPU Scheduling Algorithms

The application supports four scheduling algorithms:

**First Come First Serve (FCFS)**
- Executes processes according to arrival time.
- Non-preemptive scheduling algorithm.

**Shortest Job First (SJF)**
- Selects the process with the shortest burst time among available processes.
- Non-preemptive scheduling algorithm in this project.

**Priority Scheduling**
- Selects a process according to its assigned priority.
- The priority scheduling implementation should specify whether it is preemptive or non-preemptive.

**Round Robin (RR)**
- Allocates CPU time to processes in turns.
- Uses a configurable time quantum.
- Preemptive scheduling algorithm.

### 3. Gantt Chart Visualization

Generates Gantt charts to represent the execution timeline of each scheduling algorithm:

- FCFS Gantt Chart
- SJF Gantt Chart
- Priority Scheduling Gantt Chart
- Round Robin Gantt Chart

### 4. Performance Analysis

The application calculates the following metrics for every process:

| Metric | Formula / Meaning |
|---|---|
| Completion Time (CT) | Time at which a process finishes execution |
| Turnaround Time (TAT) | CT - AT |
| Waiting Time (WT) | TAT - BT |
| Response Time (RT) | First CPU Start Time - AT |

### 5. Algorithm Comparison

The application compares the performance of all four scheduling algorithms using:

- Average Waiting Time
- Average Turnaround Time
- Average Response Time
- Process execution sequence
- Gantt chart visualization

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming and scheduling logic |
| Pandas | Process data and performance tables |
| Plotly | Interactive Gantt chart visualization |
| Git | Version control |
| GitHub | Team collaboration and source code management |

## System Workflow

1. Enter process details.
2. Select a scheduling algorithm.
3. Provide the time quantum for Round Robin.
4. Execute the scheduling simulation.
5. Generate the Gantt chart.
6. Calculate performance metrics.
7. Compare algorithm results.

## Performance Metrics

The simulator calculates:

- Completion Time (CT)
- Turnaround Time (TAT)
- Waiting Time (WT)
- Response Time (RT)
- Average Turnaround Time
- Average Waiting Time
- Average Response Time

## Project Structure

```text
CPU-Scheduling-Visualizer/
│
├── algorithms/
│   ├── fcfs.py
│   ├── sjf.py
│   ├── priority.py
│   └── round_robin.py
│
├── tests/
│   ├── test_fcfs.py
│   ├── test_sjf.py
│   ├── test_priority.py
│   └── test_round_robin.py
│
├── screenshots/
│
├── main.py
├── process_input.py
├── metrics.py
├── gantt_chart.py
├── comparison.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

### Prerequisites

- Python 3.9 or later
- pip
- Git

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
```

### 2. Navigate to the project directory

```bash
cd CPU-Scheduling-Visualizer
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

Windows
