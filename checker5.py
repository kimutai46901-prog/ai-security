THRESHOLD = 3
failures = {}   # key = (ip, minute), value = number of failures
critical = set()

with open("test_log.txt") as f:
    for line in f:
        if not line.strip():
            continue
        parts = line.split()
        date = parts[0]
        clock = parts[1]      # for example "10:01:22"
        result = parts[2]
        ip = parts[3]

        # clock[:5] keeps the first 5 characters: "10:01"
        minute = date + " " + clock[:5]
        key = (ip, minute)    # one counter per IP per minute

        if result == "FAIL":
            failures[key] = failures.get(key, 0) + 1
        elif result == "SUCCESS":
            if failures.get(key, 0) >= THRESHOLD:
                critical.add(key)

for (ip, minute), count in failures.items():
    if count >= THRESHOLD:
        print(f"ALERT: {ip} had {count} failed logins during {minute}")

for (ip, minute) in critical:
    print(f"CRITICAL: {ip} logged in after many failures during {minute}")
