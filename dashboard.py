import tkinter as tk
import psutil
from tkinter import ttk
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from collections import deque
import time
import csv
from datetime import datetime
from pathlib import Path


window = tk.Tk()

window.title("Mealer Interactive - System resource Monitor")
window.geometry("1000x700")
window.configure(bg="#131923")

scrollBar = ttk.Scrollbar(window, orient="vertical")
scrollBar. pack(side="right", fill="y")

scrollCanvas = tk.Canvas(
    window,
    bg="#131923",
    highlightthickness=0,
    yscrollcommand=scrollBar.set
)

scrollCanvas.pack(side="left", fill="both", expand=True)

scrollBar.config(command=scrollCanvas.yview)

contentFrame = tk.Frame(scrollCanvas, bg="#131923")

contentWindow = scrollCanvas.create_window(
    (0, 0),
    window=contentFrame,
    anchor="nw"
    )

contentFrame.bind(
    "<Configure>",
    lambda event: scrollCanvas.configure(
        scrollregion=scrollCanvas.bbox("all")
        )
    )

scrollCanvas.bind(
    "<Configure>",
   lambda event: scrollCanvas.itemconfigure(
       contentWindow, width=event.width
       )
   )

def scrollDashboard(event):
    scrollCanvas.yview_scroll(
        int(-event.delta / 120), "units"
    )

window.bind_all("<MouseWheel>", scrollDashboard)

style = ttk.Style()
style.theme_use("clam")

style.configure(
    "Dashboard.Vertical.TScrollbar",
    background="#64748b",
    troughcolor="#202938",
    boardercolor="#131923",
    lightcolor="#64748b",
    darkcolor="#64748b",
    arrowsize=12,
    gripcount=0,
    borderwidth=0
    )

style.layout(
    "Dashboard.Vertical.TScrollbar",
    [
        ("Vertical.Scrollbar.trough",{
            "sticky":"ns",
            "children": [
                ("Vertical.Scrollbar.thumb",{
                 "expand": 1,
                 "sticky": "nswe"
                })
            ]
        })
    ]
)

style.map(
    "Dashboard.Vertical.TScrollbar",
    background=[
        ("pressed", "#60a5fa"),
        ("active", "#94a3b8")
    ]
)

scrollBar.configure(
    style="Dashboard.Vertical.TScrollbar"
    )

style.configure("CPU.Horizontal.TProgressbar",
                background="#22c55e",
                troughcolor="#131923")

style.configure("RAM.Horizontal.TProgressbar",
                background="#60a5fa",
                troughcolor="#131923")

style.configure("Disk.Horizontal.TProgressbar",
                background="#f59e0b",
                troughcolor="#131923")

style.configure(
    "Process.Treeview",
    background="#202938",
    foreground="white",
    fieldbackground="#202938",
    rowheight=25,
    font=("Segoe UI", 10)
)

style.configure(
    "Process.Treeview.Heading",
     background="#334155",
     foreground="white",
     font=("Segoe UI", 11, "bold")
)


header = tk.Label(
    contentFrame, 
    text="System Resource Monitor", 
    font=("Segoe UI", 24, "bold"), 
    bg="#131923", 
    fg="white"
)

header.pack(pady=20)

resourceFrame = tk.Frame(contentFrame, bg="#131923")
resourceFrame.pack(fill="x", padx=20)

cpuFrame = tk.Frame(resourceFrame, bg="#202938")
cpuFrame.pack(side="left", expand=True, fill="both", padx=5)

cpuTitle = tk.Label(
    cpuFrame, 
    text="CPU Usage", 
    font=("Segoe UI", 16),
    bg="#202938",
    fg="white"
)

cpuTitle.pack(pady=10)

cpuValue = tk.Label(
    cpuFrame, 
    text="0.0%",
    font=("Segoe UI", 28, "bold"),
    bg="#202938",
    fg="#22c55e"
)

cpuValue.pack(pady=10)

cpuBar = ttk.Progressbar(
    cpuFrame,
    style="CPU.Horizontal.TProgressbar", 
    maximum=100, 
    mode="determinate"
)

cpuBar.pack(fill="x", padx=15, pady=15)

ramFrame= tk.Frame(resourceFrame, bg="#202938")
ramFrame.pack(side="left", expand=True, fill="both", padx=5)

ramTitle = tk.Label(
    ramFrame,
    text="RAM Usage", 
    font=("Segoe UI", 16),
    bg="#202938",
    fg="white"
)

ramTitle.pack(pady=10)

ramValue = tk.Label(
    ramFrame,
    text="0.0%",
    font=("Segoe UI", 28, "bold"),
    bg="#202938",
    fg="#60a5fa"
)

ramValue.pack(pady=10)

ramBar = ttk.Progressbar(
    ramFrame,
    style="RAM.Horizontal.TProgressbar",
    maximum=100, 
    mode="determinate"
)
ramBar.pack(fill="x", padx=15, pady=15)


diskFrame = tk.Frame(resourceFrame, bg="#202938")
diskFrame.pack(side="left", expand=True, fill="both", padx=5)

diskTitle = tk.Label(
    diskFrame,
    text="Disk Usage", 
    font=("Segoe UI", 16), 
    bg="#202938",
    fg="white"
)

diskTitle.pack(pady=10)

diskValue = tk.Label(
    diskFrame,
    text="0.0%",
    font=("Segoe UI", 28, "bold"),
    bg="#202938",
    fg="white"
)

diskValue.pack(pady=10)

diskBar = ttk.Progressbar(
    diskFrame,
    style="Disk.Horizontal.TProgressbar",
    maximum=100,
    mode="determinate"
)
diskBar.pack(fill="x", padx=15, pady=15)

cpuHistory = deque(maxlen=60)
ramHistory = deque(maxlen=60)

figure = Figure(figsize=(9, 3), facecolor="#131923")

graph = figure.add_subplot(111)
graph.set_facecolor("#202938")

graph.set_title("CPU and RAM History", color="white")
graph.set_ylim(0, 100)
graph.set_xlim(0, 59)

graph.set_ylabel("Utilization (%)", color="white")
graph.set_xlabel("Sample", color="white")
graph.tick_params(axis="both", colors="white", labelcolor="white")
graph.grid(alpha=0.2)

cpuLine, = graph.plot([], [], color="#22c55e", label="CPU")
ramLine, = graph.plot([], [], color="#60a5fa", label="RAM")

graph.legend()

figure.tight_layout()

canvas = FigureCanvasTkAgg(figure, master=contentFrame)

canvas.get_tk_widget().pack(fill="x", padx=20, pady=20)

canvas.draw()

activityFrame = tk.Frame(contentFrame, bg="#131923")
activityFrame.pack(fill="x", padx=15, pady=5)

networkFrame = tk.Frame(activityFrame, bg="#202938")
networkFrame.pack(side="left", expand=True, fill="both", padx=5)


networkTitle = tk.Label(
    networkFrame,
    text="Network Activity", 
    font=("Segoe UI", 16, "bold"), 
    bg="#202938",
    fg="white"
)

networkTitle.pack(pady=5)

networkValue = tk.Label(
    networkFrame,
    text="Upload: 0.00 KiB/s | Download: 0.00 KiB/s",
    font=("Segoe UI", 14),
    bg="#202938",
    fg="#60a5fa"
)

networkValue.pack(pady=10)

previousNetwork = psutil.net_io_counters()
previousNetworkTime = time.perf_counter()

diskActivityFrame = tk.Frame(activityFrame, bg="#202938")
diskActivityFrame.pack(side="left", expand=True, fill="both", padx=5)
diskActivityTitle = tk.Label( 
    diskActivityFrame, 
    text="Disk Activity", 
    font=("Segoe UI", 16, "bold"),
    bg="#202938",
    fg="white"
)

diskActivityTitle.pack(pady=5)

diskActivityValue = tk.Label(
    diskActivityFrame,
    text="Read: 0.00 MiB/s | Write: 0.00 MiB/s",
    font=("Segoe UI", 14),
    bg="#202938",
    fg="#f59e0b"
)

diskActivityValue.pack(pady=10)

previousDiskIO = psutil.disk_io_counters()
previousDiskTime = time.perf_counter()

processTitle = tk.Label(
    contentFrame,
    text="Top 5 Processes by PU Usage", 
    font=("Segoe UI", 16, "bold"),
    bg="#131923",
    fg="white"
)

processTitle.pack(pady=5)

sortMode = tk.StringVar(value="CPU")

processTable = ttk.Treeview(
    contentFrame,
    columns=("name", "pid", "cpu", "ram"),
    show="headings",
    height=5,
    style="Process.Treeview"
)

logicalCPUs = psutil.cpu_count(logical=True) or 1

for process in psutil.process_iter(['cpu_percent']):
    pass

processTable.heading("name", text="Process Name")
processTable.heading("pid", text="PID")
processTable.heading(
    "cpu",
    text="CPU Usage",
    command=lambda: sortMode.set("CPU")
)

processTable.heading(
    "ram",
    text="RAM Usage",
    command=lambda: sortMode.set("RAM")
)

logPath =Path(__file__).with_name(
        f"resource_log_{datetime.now():%Y%m%d_%H%M%S}.csv"
        )

with logPath.open("w",newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow([
            "Timestamp",
            "CPU Usage (%)",
            "Ram Usage (%)",
            "Disk Usage (%)",
            "Upload (KiB/s)",
            "Download (KiB/s)",
            "Disk Read (MiB/s)",
            "Disk Write (MiB/s)",
            "Monitor CPU (%)",
            "Monitor RAM (MiB)",
            "Sampling Interval (ms)"
            ])

processTable.column("name", width=300)
processTable.column("pid", width=100, anchor="center")
processTable.column("cpu", width=150, anchor="center")
processTable.column("ram", width=150, anchor="center")

processTable.pack(fill="x", padx=20, pady=10)

monitorProcess = psutil.Process()
monitorProcess.cpu_percent(interval=None)

sampleInterval = 1000

def updateResources():
    global previousNetwork, previousNetworkTime
    global previousDiskIO, previousDiskTime
    cpuUsage = psutil.cpu_percent(interval=None)
    ramUsage = psutil.virtual_memory().percent
    diskUsage = psutil.disk_usage("c:/").percent

    cpuValue.config(text=f"{cpuUsage:.1f}%")
    ramValue.config(text=f"{ramUsage:.1f}%")
    diskValue.config(text=f"{diskUsage:.1f}%")
    cpuBar["value"] = cpuUsage
    ramBar["value"] = ramUsage
    diskBar["value"] = diskUsage
    cpuHistory.append(cpuUsage)
    ramHistory.append(ramUsage)
    cpuLine.set_data(range(len(cpuHistory)), cpuHistory)
    ramLine.set_data(range(len(ramHistory)), ramHistory)
    monitorCPU = monitorProcess.cpu_percent(interval=None) / logicalCPUs
    monitorRAM = monitorProcess.memory_info().rss / (1024 ** 2)

    canvas.draw_idle()

    network = psutil.net_io_counters()
    currentNetworkTime = time.perf_counter()

    elapsedTime = currentNetworkTime - previousNetworkTime
    uploadSpeed = (network.bytes_sent - previousNetwork.bytes_sent) / elapsedTime /  1024
    downloadSpeed = (network.bytes_recv - previousNetwork.bytes_recv) / elapsedTime / 1024
    networkValue.config(
        text=f"Uplaod: {uploadSpeed:.2f} KiB/s | Download: {downloadSpeed:.2f} KiB/s"
    )

    diskIO = psutil.disk_io_counters()
    currentDiskTime = time.perf_counter()

    diskElapsedTime = currentDiskTime - previousDiskTime

    readSpeed = (diskIO.read_bytes - previousDiskIO.read_bytes) / diskElapsedTime / (1024 ** 2)

    writeSpeed = (diskIO.write_bytes - previousDiskIO.write_bytes) / diskElapsedTime / (1024 ** 2)

    diskActivityValue.config(
        text=f"Read: {readSpeed:.2f} MiB/s | Write: {writeSpeed:.2f} MiB/s"
    )

    previousDiskIO = diskIO
    previousDiskTime = currentDiskTime

    previousNetwork=network
    previousNetworkTime=currentNetworkTime

    processes = []

    for process in psutil.process_iter(
        ['pid', 'name', 'cpu_percent', 'memory_percent']
    ):
        if process.info['pid'] !=0:
            processes.append(process.info)

    if sortMode.get() == "CPU":
        sortKey = "cpu_percent"
    else:
        sortKey = "memory_percent"

    processes.sort(
        key=lambda process: process['cpu_percent'] or 0,
        reverse=True
    )

    processTitle.config(
        text=f"Top 5 Processes by {sortMode.get()} Usage"
        )


    for item in processTable.get_children():
        processTable.delete(item)

    for process in processes[:5]:
        cpu = (process['cpu_percent'] or 0) / logicalCPUs
        ram = process['memory_percent'] or 0

        processTable.insert("", "end", values=(
            process['name'], 
            process['pid'],
            f"{cpu:.2f}%",
            f"{ram:.2f}%"
        ))

    with logPath.open("a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow([
            datetime.now().isoformat(timespec="milliseconds"),
            round(cpuUsage, 2),
            round(ramUsage, 2),
            round(diskUsage, 2),
            round(uploadSpeed, 2),
            round(downloadSpeed, 2),
            round(readSpeed, 2),
            round(writeSpeed, 2),
            round(monitorCPU, 2),
            round(monitorRAM, 2),
            sampleInterval
            ])

    window.after(sampleInterval, updateResources)


psutil.cpu_percent(interval=None)

window.after(1000, updateResources)
window.mainloop()