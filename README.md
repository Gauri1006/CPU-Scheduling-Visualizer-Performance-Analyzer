# Interactive CPU Scheduling Simulator

An interactive Python-based CPU Scheduling Simulator developed as part of the Operating Systems (ENCS351) capstone project.

## About the Project

This project demonstrates how an operating system allocates CPU time to multiple processes using different scheduling algorithms.

Users can enter process details, select a scheduling algorithm and view the execution sequence through Gantt charts and performance tables.

## Features

- Process ID, Arrival Time and Burst Time input
- First Come First Serve (FCFS)
- Shortest Job First (Non-Preemptive)
- Round Robin (Preemptive)
- Configurable Round Robin Time Quantum
- Interactive Gantt chart visualisation
- Completion Time calculation
- Turnaround Time calculation
- Waiting Time calculation
- Response Time calculation
- Algorithm comparison

## Technologies Used

- Python
- Pandas
- Plotly

## Scheduling Algorithms

| Algorithm | Type |
|---|---|
| FCFS | Non-Preemptive |
| SJF | Non-Preemptive |
| Round Robin | Preemptive |

## Performance Metrics

- CT = Completion Time
- TAT = CT - AT
- WT = TAT - BT
- RT = First CPU Start Time - AT

## Project Structure

```text
CPU-Scheduling-Simulator/
├── algorithms/
├── tests/
├── screenshots/
├── main.py
├── metrics.py
├── gantt_chart.py
├── process_input.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

1. Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
```

2. Open the project directory:

```bash
cd CPU-Scheduling-Simulator
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run the application:

```bash
python main.py
```

## Screenshots

Add screenshots of:
- Application interface
- Process input
- FCFS output
- SJF output
- Round Robin output
- Gantt chart
- Performance comparison

## Team Members

Add the names and GitHub profiles of all team members here.

## Future Scope

- Priority Scheduling
- Shortest Remaining Time First
- Multilevel Queue Scheduling
- CPU Utilisation analysis
- Exportable simulation reports

## Academic Project

Operating Systems (ENCS351)  
B.Tech Computer Science and Engineering  
School of Engineering and Technology

**Note:** Update this documentation to match the final working implementation.
