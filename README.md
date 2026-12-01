# Interactive CPU Scheduling Simulator

**CPU Scheduling Visualizer & Performance Analyzer**

An interactive Python-based command-line application that simulates and compares four CPU scheduling algorithms using Gantt charts and performance metrics.

## About the Project

The Interactive CPU Scheduling Simulator is a capstone project developed for the Operating System (ENCS351) course.

CPU scheduling is an important function of an operating system that determines which process gets access to the CPU and in what order.

This project provides an interactive environment where users can enter process details, execute different scheduling algorithms, visualize process execution through Gantt charts, and analyze their performance using standard scheduling metrics.

The application uses Python for scheduling logic, Pandas for data handling, and Plotly for interactive visualizations.

## Features

- Interactive command-line interface (CLI).
- Manual process input and sample process loading.
- Process ID, Arrival Time, Burst Time and Priority management.
- Implementation of four CPU scheduling algorithms.
- Interactive Gantt chart generation using Plotly.
- Process-wise performance metrics.
- Average Waiting Time, Turnaround Time and Response Time.
- Comparison of all four scheduling algorithms.
- Automatic identification of the algorithm with the lowest average waiting, turnaround and response time.
- CPU idle-time handling.
- Input validation for process details and time quantum.

## CPU Scheduling Algorithms

The simulator implements the following algorithms:

### 1. First Come First Serve (FCFS)
- Processes execute according to their arrival order.
- Non-preemptive scheduling algorithm.
- Simple and easy-to-understand scheduling approach.

### 2. Shortest Job First (SJF)
- Selects the process with the shortest burst time among the available processes.
- Non-preemptive scheduling algorithm.
- Uses arrival time and input order to resolve selection ties.

### 3. Priority Scheduling
- Selects a process based on its assigned priority.
- Non-preemptive scheduling algorithm.
- A lower priority number represents a higher priority.
- Processes with equal priorities are handled using arrival time and input order.

### 4. Round Robin (RR)
- Allocates CPU time to processes in a cyclic manner.
- Preemptive scheduling algorithm.
- Uses a configurable time quantum.
- Processes that are not completed during their allocated time are returned to the ready queue.

## Process Input

Users can manually enter process details or load predefined sample processes.

| Parameter | Description |
|---|---|
| PID | Unique process identifier |
| Arrival Time (AT) | Time when the process enters the ready queue |
| Burst Time (BT) | CPU execution time required |
| Priority | Scheduling priority assigned to the process |

## Performance Metrics

The simulator calculates the following metrics for every process:

| Metric | Formula / Description |
|---|---|
| Completion Time (CT) | Time when a process finishes execution |
| Turnaround Time (TAT) | CT - AT |
| Waiting Time (WT) | TAT - BT |
| Response Time (RT) | First CPU Start Time - AT |

It also calculates:

- Average Turnaround Time
- Average Waiting Time
- Average Response Time

## Algorithm Comparison

The comparison feature executes all four scheduling algorithms using the same process inputs.

It provides:

- Individual Gantt charts for each algorithm.
- Process-wise scheduling metrics.
- Average turnaround time comparison.
- Average waiting time comparison.
- Average response time comparison.
- A combined Gantt chart comparison.
- A grouped bar chart comparing average performance metrics.
- Identification of the lowest average value for each metric.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Scheduling logic and application development |
| Pandas | Process data management and performance tables |
| Plotly | Interactive Gantt charts and comparison visualizations |
| Git | Version control |
| GitHub | Source code hosting and team collaboration |

## Project Structure

```text
Interactive-CPU-Scheduling-Simulator/
│
├── README.md
├── requirements.txt
└── scheduler.py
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
cd Interactive-CPU-Scheduling-Simulator
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

The required Python libraries are:

```text
pandas
plotly
```

### 6. Run the application

```bash
python scheduler.py
```

To run the simulator without opening browser charts:

```bash
python scheduler.py --no-chart
```

## Application Menu

After running the program, users can access the following options:

| Option | Function |
|---|---|
| 1 | Enter processes manually |
| 2 | Load sample processes |
| 3 | View current processes |
| 4 | Run FCFS |
| 5 | Run SJF (Non-Preemptive) |
| 6 | Run Round Robin |
| 7 | Compare all algorithms |
| 8 | Run Priority Scheduling |
| 0 | Exit |

## Sample Process Data

The application includes predefined sample processes:

| Process | Arrival Time | Burst Time | Priority |
|---|---:|---:|---:|
| P1 | 0 | 8 | 2 |
| P2 | 1 | 4 | 1 |
| P3 | 2 | 9 | 4 |
| P4 | 3 | 5 | 3 |

For Round Robin, users can configure the time quantum before execution.

## Gantt Chart Visualization

Plotly is used to generate interactive Gantt charts that display:

- Process execution order.
- CPU start and completion times.
- Execution duration.
- CPU idle periods.
- Different process colours for easier identification.

The charts open in the default web browser.

## Future Scope

- Implementation of preemptive Priority Scheduling.
- Shortest Remaining Time First (SRTF).
- Multilevel Queue Scheduling.
- CPU utilization analysis.
- Context switching analysis.
- Exportable performance reports.
- Additional performance visualization features.

## Academic Information

**Project Title:** Interactive CPU Scheduling Simulator  
**Subject:** Operating System (ENCS351)  
**Department:** Computer Science and Engineering  
**School:** School of Engineering and Technology

## Team Members

Add the names, GitHub usernames and individual contributions of all team members here.

## Project Objective

The main objective of this project is to demonstrate CPU scheduling concepts practically and help students understand how different scheduling algorithms affect process execution, waiting time, turnaround time and response time.

This is an educational simulator and does not control the actual CPU scheduler of an operating system.
