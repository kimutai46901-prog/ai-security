THRESHOLD = 3          # change this number to make the checker stricter or looser
failures = {}

# open the file and read it one line at a time
with open("auth.log") as f:
    for line in f:
        if not line.strip():   # strip() removes spaces and newlines
            continue           # if nothing is left, skip this line
        parts = line.split()
        result = parts[2]
        ip = parts[3]

        if result == "FAIL":
            failures[ip] = failures.get(ip, 0) + 1

for ip, count in failures.items():
    if count >= THRESHOLD:
        print(f"ALERT: {ip} had {count} failed logins")