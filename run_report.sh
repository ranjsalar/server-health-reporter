#!/bin/bash

echo "Running health report at $(date)"
python3 /home/ranja/server-health-reporter/health_report.py

if [ $? -eq 0 ]; then
    echo "Report completed successfully"
else
    echo "Report failed"
fi
