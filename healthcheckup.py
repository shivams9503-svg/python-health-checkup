print("Hey computer, I'm a system doctor!")
import psutil
from datetime import datetime
import time

# Warning Alert
def check(name, value):
    if value > 85:
        print(f"Danger:{name} {value}%")
    else:
        print(f"Safe:{name} {value}%")

# Finding errors
errors = 0
with open(__file__, "r", encoding="utf-8") as file:
    for line in file:
        if "ERROR" in line:
            errors += 1
print(f"Total Errors: {errors}")

# Looping concept
while True:
    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory().percent
    disk = psutil.disk_usage("C:\\").percent

    print(f"CPU: {cpu}% | RAM: {ram}% | Disk: {disk}%")
    check("CPU", cpu)
    check("RAM", ram)
    check("Disk", disk)

    now = datetime.now()
    with open("report.txt", "a", encoding="utf-8") as report:
        report.write(f"{now} | CPU: {cpu}% | RAM: {ram}% | Disk: {disk}%\n")
    print("Report saved to report.txt")

    time.sleep(10)
