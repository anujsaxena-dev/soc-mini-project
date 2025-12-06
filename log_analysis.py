# Author: Anuj Saxena
# SOC Mini Project - Log Analysis

import re

# Sample log file
logs = [
    "2025-12-06 10:15:32 Failed login from 192.168.1.10",
    "2025-12-06 10:16:01 Successful login from 192.168.1.15",
    "2025-12-06 10:17:45 Failed login from 192.168.1.10",
    "2025-12-06 10:18:10 Failed login from 192.168.1.10"
]

# Pattern to detect failed logins
pattern = r"Failed login from (\d+\.\d+\.\d+\.\d+)"

# Count failed attempts per IP
failed_attempts = {}
for log in logs:
    match = re.search(pattern, log)
    if match:
        ip = match.group(1)
        failed_attempts[ip] = failed_attempts.get(ip, 0) + 1

# Print alerts
for ip, count in failed_attempts.items():
    if count >= 3:
        print(f"ALERT: {ip} has {count} failed login attempts!")


