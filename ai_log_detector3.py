from sklearn.ensemble import IsolationForest

stats = {}   # key = ip, value = [failed, successes]

with open("big_auth2.log") as f:
    for line in f:
        if not line.strip():
            continue
        parts = line.split()
        result = parts[2]
        ip = parts[3]
        if ip not in stats:
            stats[ip] = [0, 0]
        if result == "FAIL":
            stats[ip][0] += 1
        else:
            stats[ip][1] += 1

ips = list(stats.keys())
rows = []
for ip in ips:
    failed, ok = stats[ip]
    ratio = failed / (failed + ok)      # share of logins that failed
    rows.append([failed, ok, ratio])

model = IsolationForest(contamination=0.03, random_state=1)
model.fit(rows)
scores = model.decision_function(rows)   # lower score = more strange

# pair each ip with its score and row, then sort so the strangest come first
ranked = sorted(zip(scores, ips, rows))

print("Top 8 most suspicious IPs:")
for score, ip, row in ranked[:8]:
    print(f"score={score:+.3f}  {ip:<15} failed={row[0]} successes={row[1]} fail_ratio={row[2]:.2f}")
