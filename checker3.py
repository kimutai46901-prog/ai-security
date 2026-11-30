THRESHOLD = 3
failures = {}
critical = set()   # a set stores unique items, no duplicates

with open("big_auth.log") as f:
    for line in f:
        if not line.strip():
            continue
        parts = line.split()
        result = parts[2]
        ip = parts[3]

        if result == "FAIL":
            failures[ip] = failures.get(ip, 0) + 1
        elif result == "SUCCESS":
            if failures.get(ip, 0) >= THRESHOLD:
                critical.add(ip)

# print the normal alerts
for ip, count in failures.items():
    if count >= THRESHOLD:
        print(f"ALERT: {ip} had {count} failed logins")

# print the critical alerts
for ip in critical:
    print(f"CRITICAL: {ip} logged in after many failures")