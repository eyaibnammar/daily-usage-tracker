# Daily Usage Tracker

A simple Python tool to track and analyze daily consumption data.

## What It Does
Reads a CSV of daily readings, calculates the total and average, flags days above a custom threshold, and generates a chart (`usage_chart.png`).

## Use Cases
This pattern can be adapted to track:
- **Personal habits:** daily study hours, screen time, or steps.
- **Utilities & bills:** daily electricity, water, or mobile data usage.
- **Tech & operations:** traffic spikes, API requests, or sensor readings crossing a threshold.

## Stack
- Python (`csv`, `statistics`, `matplotlib`)
- Git / GitHub

## How to Run
```bash
pip install matplotlib
python tracker.py
```

## Output Example
![Daily Usage Chart](usage_chart.png)
