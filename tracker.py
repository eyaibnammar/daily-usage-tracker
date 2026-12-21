import csv
import statistics

rows = []
with open("sample_data.csv", newline="", encoding="utf-8") as f:
  for row in csv.DictReader(f):
    rows.append((row["day"], float(row["value"])))

values = [v for _, v in rows]
print(f"Total: {sum(values):.1f}")
print(f"Average: {statistics.mean(values):.1f}")

limit = 50.0
spikes = [day for day, v in rows if v > limit]
print(f"Above {limit}: {', '.join(spikes) if spikes else 'None'}")
