\# System Resource Monitor



A Windows desktop application developed in Python to monitor

system performance and resource utilization in real time.



\## Features



\- Live CPU, RAM, and disk capacity monitoring

\- Real-time CPU and RAM history graphs

\- Network upload and download speeds

\- Disk read and write speeds

\- Process monitoring with CPU and RAM sorting

\- Scrollable dashboard

\- Timestamped CSV data logging

\- Application CPU and memory overhead monitoring



\## Technologies



\- Python

\- Tkinter

\- Matplotlib

\- psutil

\- Visual Studio



\## Installation



Install the required dependencies:



```bash

python -m pip install -r requirements.txt

```



Launch the application:



```bash

python dashboard.py

```



\## Performance Benchmark



| Configured Delay | Average CPU | Average RAM | Actual Interval |

|---|---:|---:|---:|

| 500 ms | 2.21% | 117.50 MiB | 1.67 s |

| 1000 ms | 1.68% | 117.75 MiB | 2.14 s |

| 2000 ms | 1.15% | 117.55 MiB | 3.15 s |



Increasing the configured delay from 500 ms to 2000 ms

reduced average application CPU consumption by 47.9%.



The default delay of 1000 ms was selected to balance

application overhead and dashboard responsiveness.



These preliminary benchmarks were conducted before the

final scrollbar improvements using three separate runs

of different durations. Initial samples were excluded

from CPU and memory averages.



\## Learning Objectives



This project provided hands-on experience with system

performance monitoring, resource profiling, data logging,

GUI development, benchmarking, and performance optimization.



\## Developed By



Blake Mealer | Mealer Interactive



Part of my Software \& AI Performance Engineering

Career Roadmap.

