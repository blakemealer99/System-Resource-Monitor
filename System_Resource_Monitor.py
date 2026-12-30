import psutil

print("System Resource Monitor")

while True:
    cpuUsage = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory()

    ramUsage = ram.percent
    ramTotal = ram.total / (1024 ** 3)
    ramUsed = ram.used / (1024 ** 3)
    ramAvailable = ram.available / (1024 ** 3)

    disk = psutil.disk_usage("c:/")

    diskUsage = disk.percent
    diskTotal = disk.total / (1024 ** 3)
    diskUsed = disk.used / (1024 ** 3)
    diskFree = disk.free / (1024 ** 3)

    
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