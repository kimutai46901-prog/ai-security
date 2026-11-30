import random
random.seed(8)

lines = []   # each item = (time in seconds, log text)

def stamp(seconds):
    h = seconds // 3600
    m = (seconds % 3600) // 60
    s = seconds % 60
    return f"2026-11-30 {h:02d}:{m:02d}:{s:02d}"

# 1. 100 normal users, each logs in 3 to 8 times between 08:00 and 12:00
for n in range(100):
    ip = f"10.0.{n // 50}.{n % 50 + 1}"
    for _ in range(random.randint(3, 8)):
        t = random.randint(8 * 3600, 12 * 3600)
        result = random.choice(["SUCCESS", "SUCCESS", "SUCCESS", "FAIL"])
        lines.append((t, f"{stamp(t)} {result} {ip}"))

# 2. Fast attacker: 15 failures in 15 seconds, then success
start = 10 * 3600
for i in range(15):
    lines.append((start + i, f"{stamp(start + i)} FAIL 45.33.12.8"))
lines.append((start + 30, f"{stamp(start + 30)} SUCCESS 45.33.12.8"))

# 3. Slow attacker: 1 failure per minute for 8 minutes
for i in range(8):
    t = 9 * 3600 + i * 60
    lines.append((t, f"{stamp(t)} FAIL 66.66.66.66"))

lines.sort()   # put everything in time order, like a real log
with open("big_auth2.log", "w") as f:
    f.write("\n".join(text for _, text in lines))

print("Created big_auth2.log with", len(lines), "lines")
