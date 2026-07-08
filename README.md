# Server Health Reporter

A Python + Bash tool that monitors basic system health (disk usage, memory, running processes, uptime) and logs the results automatically on a schedule using cron.

## What it does

- Collects disk usage, memory usage, running process count, and system uptime using `psutil`
- Formats the data into a readable, timestamped report
- Appends each report to a growing log file (`health_log.txt`)
- Runs automatically every hour via a cron job, triggered through a Bash wrapper script

## Files

- `health_report.py` — the Python script that collects and logs system stats
- `run_report.sh` — a Bash wrapper that runs the Python script and logs execution success/failure
- `health_log.txt` — the growing log of health reports (generated when the script runs)
- `cron.log` — logs when cron triggers the script (generated automatically)

## How to run it

Manually:
```bash
python3 health_report.py
```

Or via the wrapper (adds execution logging):
```bash
./run_report.sh
```

## Scheduling with cron

To run this automatically every hour, add this line via `crontab -e`:
