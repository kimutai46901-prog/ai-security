from datetime import datetime   # lets us do math with dates and times

WINDOW = 60        # look back 60 seconds
THRESHOLD = 3
fail_times = {}    # key = ip, value = list of times it failed
alerted = set()
critical = set()

with open("test_log.txt") as f:
    for line in f:
        if not line.strip():
            continue
        parts = line.split()
        # turn the text into a real time we can subtract
        when = datetime.strptime(parts[0] + " " + parts[1], "%Y-%m-%d %H:%M:%S")
        result = parts[2]
        ip = parts[3]

        # keep only the failures that happened within the last WINDOW seconds
        recent = [t for t in fail_times.get(ip, [])
                  if 0 <= (when - t).total_seconds() <= WINDOW]

        if result == "FAIL":
            recent.append(when)
            if len(recent) >= THRESHOLD:
                alerted.add(ip)
        elif result == "SUCCESS":
            if len(recent) >= THRESHOLD:
                critical.add(ip)

        fail_times[ip] = recent

for ip in alerted:
    print(f"ALERT: {ip} had {THRESHOLD}+ failed logins within {WINDOW} seconds")
for ip in critical:
    print(f"CRITICAL: {ip} logged in after many failures")
