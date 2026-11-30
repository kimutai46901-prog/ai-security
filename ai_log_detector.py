from sklearn.ensemble import IsolationForest

counts = {}   # key = (ip, minute), value = [failed, total]

with open("big_auth.log") as f:
    for line in f:
        if not line.strip():
            continue
        parts = line.split()
        minute = parts[0] + " " + parts[1][:5]   # "2026-11-30 11:00"
        result = parts[2]
        ip = parts[3]

        key = (ip, minute)
        if key not in counts:
            counts[key] = [0, 0]       # start both counters at 0
        counts[key][1] += 1            # total logins +1
        if result == "FAIL":
            counts[key][0] += 1        # failed logins +1

keys = list(counts.keys())             # the (ip, minute) pairs
rows = [counts[k] for k in keys]       # the numbers the model will study

model = IsolationForest(contamination=0.02, random_state=1)
model.fit(rows)
predictions = model.predict(rows)

for key, row, p in zip(keys, rows, predictions):
    if p == -1:
        print(f"STRANGE: {key[0]} at {key[1]}  failed={row[0]} total={row[1]}")
