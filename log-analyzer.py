import re

log_file = "log.txt"

failed_attempts = {}

with open(log_file, "r") as file:
    for line in file:
        if "Failed password" in line:
            ip = re.search(r'\d+\.\d+\.\d+\.\d+', line)
            if ip:
                ip = ip.group()
                if ip in failed_attempts:
                    failed_attempts[ip] += 1
                else:
                    failed_attempts[ip] = 1

print("\n🚨 Suspicious IP Addresses:\n")

for ip, count in failed_attempts.items():
    if count > 2:
        print(f"{ip} → {count} failed attempts")
