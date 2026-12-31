import tkinter as tk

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
window.mainloop()