# 1. Fake log data. Each line = (ip_address, result)
logs = [
    ("192.168.1.5", "FAIL"),
    ("192.168.1.5", "FAIL"),
    ("10.0.0.2", "SUCCESS"),
    ("192.168.1.5", "FAIL"),
    ("10.0.0.2", "FAIL"),
]

# 2. A dictionary to count failures per IP
failures = {}

# 3. Go through every log line
for ip, result in logs:
    if result == "FAIL":
        # get(ip, 0) means: use 0 if we have not seen this IP yet
        failures[ip] = failures.get(ip, 0) + 1

# 4. Flag any IP with 3 or more failures
for ip, count in failures.items():
    if count >= 3:
        print(f"ALERT: {ip} had {count} failed logins (possible brute force)")