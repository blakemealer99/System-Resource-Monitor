import psutil
import time

print("System Resource Monitor")

previousNetwork = psutil.net_io_counters()
previousTime = time.perf_counter()

previousDiskIO = psutil.disk_io_counters()
previousDiskTime = time.perf_counter()

for process in psutil.process_iter(['cpu_percent']):
    pass


logicalCPUs = psutil.cpu_count(logical=True) or 1

while True:
    cpuUsage = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory()

    ramUsage = ram.percent
    ramTotal = ram.total / (1024 ** 3)
    ramUsed = ram.used / (1024 ** 3)
    ramAvailable = ram.available / (1024 ** 3)

    processes =[]

    for process in psutil.process_iter(['pid', 'name', 'memory_percent', 'cpu_percent']):
        if process.info['pid'] !=0:
            processes.append(process.info)

    disk = psutil.disk_usage("c:/")

    diskUsage = disk.percent
    diskTotal = disk.total / (1024 ** 3)
    diskUsed = disk.used / (1024 ** 3)
    diskFree = disk.free / (1024 ** 3)

    network = psutil.net_io_counters()
    currentTime = time.perf_counter()

    elapsedTime = currentTime - previousTime

    uploadSpeed = (network.bytes_sent - previousNetwork.bytes_sent) / elapsedTime / 1024
    downloadSpeed = (network.bytes_recv - previousNetwork.bytes_recv) / elapsedTime / 1024

    previousNetwork = network
    previousTime = currentTime

    diskIO = psutil.disk_io_counters()
    currentDiskTime = time.perf_counter()

    diskElapsedTime = currentDiskTime - previousDiskTime

    readSpeed = (diskIO.read_bytes - previousDiskIO.read_bytes) / diskElapsedTime / (1024 ** 2)
    writeSpeed = (diskIO.write_bytes - previousDiskIO.write_bytes) / diskElapsedTime / (1024 ** 2)

    processes.sort(
        key=lambda process: process['memory_percent'] or 0, reverse=True)

    print("Top 5 Processes by RAM Usage")

    for process in processes[:5]:
        memory = process['memory_percent'] or 0

        print(f"{process['name']} | PID: {process['pid']} | RAM: {memory:.2f}%")
    

    print(f"CPU Usage: {cpuUsage}%")
    print(f"RAM Usage: {ramUsage}%")
    print(f"Used Ram: {ramUsed:.2f} GiB")
    print(f"Available RAM: {ramAvailable:.2f} Gib")
    print("--------------------------------------")


    print(f"Disk Usage: {diskUsage}%")
    print(f"Total Disk: {diskTotal:.2f} GiB")
    print(f"Used Disk: {diskUsed:.2f} GiB")
    print(f"Free Disk: {diskFree:.2f} Gib")
    print("--------------------------------------")

    processes.sort(
        key=lambda process: process['cpu_percent'] or 0, 
        reverse=True
        )

    print("--------------------------------------")
    print("top 5 processes by SPU Usage")

    for process in processes[:5]:
        cpu =(process['cpu_percent'] or 0)  / logicalCPUs

        print(f"{process['name']} | PID: {process['pid']} | CPU: {cpu:.2f}%")

    print(f"Upload Speed: {uploadSpeed:.2f} KiB/s")
    print(f"Downlaod Speed: {downloadSpeed:.2f} Kib/s")
    print("--------------------------------------")

    print(f"Disk Read Speed: {readSpeed:.2f} MiB/s")
    print(f"Disk Write Speed: {writeSpeed:.2f} MiB/s")
    print("--------------------------------------")

   