import csv
import statistics

rows = []
with open("sample_data.csv", newline="", encoding="utf-8") as f:
  for row in csv.DictReader(f):
    rows.append((row["day"], float(row["value"])))

days = [d for d, _ in rows]
values = [v for _, v in rows]

total = sum(values)
average = statistics.mean(values)
limit = 50.0
spikes = [day for day, v in rows if v > limit]

print(f"Total: {total:.1f}")
print(f"Average: {average:.1f}")
print(f"Above {limit}: {', '.join(spikes) if spikes else 'None'}")

try:
  import matplotlib.pyplot as plt

  plt.figure(figsize=(8, 4.5))
  plt.plot(days, values, marker="o", label="Daily Usage")
  plt.axhline(
      limit, color="red", linestyle="--", label=f"Threshold ({limit:.0f})"
  )
  plt.title("Daily Usage Tracker")
  plt.xlabel("Day")
  plt.ylabel("Value")
  plt.legend()
  plt.tight_layout()
  plt.savefig("usage_chart.png", dpi=150)
  print("Saved chart to usage_chart.png")
except ModuleNotFoundError:
  print("matplotlib is not installed; skipped chart generation.")

