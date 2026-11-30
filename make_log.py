import random   # lets us pick random things

ips = ["10.0.0.2", "10.0.0.7", "172.16.0.9", "192.168.1.20"]
attacker = "45.33.12.8"

lines = []

# 1. Normal traffic: 200 logins, mostly successful
for i in range(200):
    ip = random.choice(ips)                          # pick a random IP
    result = random.choice(["SUCCESS", "SUCCESS", "SUCCESS", "FAIL"])  # 75% success
    lines.append(f"2026-11-30 10:{i % 60:02d}:00 {result} {ip}")

# 2. The attacker: 15 failures, then one success
for i in range(15):
    lines.append(f"2026-11-30 11:00:{i:02d} FAIL {attacker}")
lines.append(f"2026-11-30 11:00:30 SUCCESS {attacker}")

# 3. Write everything to a file
with open("big_auth.log", "w") as f:
    f.write("\n".join(lines))

print("Created big_auth.log with", len(lines), "lines")
