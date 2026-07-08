import psutil
from datetime import datetime

# Disk usage
disk = psutil.disk_usage('/')
disk_percent = disk.percent
disk_used_gb = disk.used / (1024 ** 3)
disk_total_gb = disk.total / (1024 ** 3)

# Memory usage
memory = psutil.virtual_memory()
mem_percent = memory.percent
mem_used_gb = memory.used / (1024 ** 3)
mem_total_gb = memory.total / (1024 ** 3)

# Process count
process_count = len(psutil.pids())

# Uptime
boot_time = psutil.boot_time()
uptime_seconds = datetime.now().timestamp() - boot_time
uptime_hours = uptime_seconds / 3600

# Timestamp for this report
timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

report = f"""
=== Server Health Report: {timestamp} ===
Disk: {disk_used_gb:.2f}GB / {disk_total_gb:.2f}GB ({disk_percent}%)
Memory: {mem_used_gb:.2f}GB / {mem_total_gb:.2f}GB ({mem_percent}%)
Running processes: {process_count}
Uptime: {uptime_hours:.2f} hours
"""

print(report)

with open("health_log.txt", "a") as f:
    f.write(report)
