import tkinter as tk
import psutil


window = tk.Tk()

window.title("Mealer Interactive - System resource Monitor")
window.geometry("1000x700")
window.configure(bg="#131923")

header = tk.Label(
    window, 
    text="System Resource Monitor", 
    font=("Segoe UI", 24, "bold"), 
    bg="#131923", 
    fg="white"
)

header.pack(pady=20)

resourceFrame = tk.Frame(window, bg="#131923")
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

def updateResources():
    cpuUsage = psutil.cpu_percent(interval=None)
    ramUsage = psutil.virtual_memory().percent
    diskUsage = psutil.disk_usage("c:/").percent

    cpuValue.config(text=f"{cpuUsage:.1f}%")
    ramValue.config(text=f"{ramUsage:.1f}%")
    diskValue.config(text=f"{diskUsage:.1f}%")

    window.after(1000, updateResources)

psutil.cpu_percent(interval=None)

window.after(1000, updateResources)
window.mainloop()