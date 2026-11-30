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
predictions = model.predict(rows)

for ip, row, p in zip(ips, rows, predictions):
    if p == -1:
        print(f"STRANGE: {ip}  failed={row[0]} successes={row[1]} fail_ratio={row[2]:.2f}")
