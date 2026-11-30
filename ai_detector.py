import random
from sklearn.ensemble import IsolationForest

random.seed(1)   # makes the random numbers the same every run

# Each row = one IP during one minute: [failed_logins, total_logins]
# 1. Make 300 rows of NORMAL behavior
normal = []
for _ in range(300):
    failed = random.randint(0, 2)             # normal people fail 0 to 2 times
    total = failed + random.randint(1, 5)     # and log in a few times
    normal.append([failed, total])

# 2. Create the model and teach it ONLY what normal looks like
model = IsolationForest(contamination=0.01, random_state=1)
model.fit(normal)

# 3. New minutes the model has never seen
tests = [
    [0, 3],    # quiet user
    [1, 4],    # one typo
    [2, 5],    # two typos
    [20, 20],  # 20 failures in one minute
    [25, 26],  # 25 failures in one minute
    [3, 6],    # borderline case
]

# 4. Ask the model: normal (1) or strange (-1)?
predictions = model.predict(tests)

for row, p in zip(tests, predictions):
    label = "STRANGE" if p == -1 else "normal"
    print(f"failed={row[0]:>2}  total={row[1]:>2}  ->  {label}")
