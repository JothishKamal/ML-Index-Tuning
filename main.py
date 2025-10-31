import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import random

# ---------------------------------------
# Simulated Query Performance Parameters
# ---------------------------------------
random.seed(42)
num_queries = 50

# Base performance (Manual)
manual_time = np.random.normal(loc=1200, scale=100, size=num_queries)
manual_storage = np.random.normal(loc=850, scale=30, size=num_queries)
manual_overhead = np.zeros(num_queries)

# SQL Advisor (optimized)
sql_time = manual_time * np.random.uniform(0.75, 0.85, num_queries)
sql_storage = manual_storage * np.random.uniform(0.85, 0.95, num_queries)
sql_overhead = np.random.uniform(4.0, 6.0, num_queries)

# ML Tuner (proposed system)
ml_time = manual_time * np.random.uniform(0.60, 0.70, num_queries)
ml_storage = manual_storage * np.random.uniform(0.80, 0.90, num_queries)
ml_overhead = np.random.uniform(3.0, 4.5, num_queries)

# ---------------------------------------
# Aggregate Results
# ---------------------------------------
results = pd.DataFrame({
    'Method': ['Manual (DBA)', 'SQL Advisor', 'Proposed ML Tuner'],
    'Avg. Query Time (ms)': [
        round(manual_time.mean(), 2),
        round(sql_time.mean(), 2),
        round(ml_time.mean(), 2)
    ],
    'Storage (MB)': [
        round(manual_storage.mean(), 2),
        round(sql_storage.mean(), 2),
        round(ml_storage.mean(), 2)
    ],
    'Update Overhead (%)': [
        round(manual_overhead.mean(), 2),
        round(sql_overhead.mean(), 2),
        round(ml_overhead.mean(), 2)
    ]
})

print("\n=== Synthetic Performance Results ===\n")
print(results)

results.to_csv("synthetic_results.csv", index=False)

# ---------------------------------------
# Visualization
# ---------------------------------------
labels = results['Method']
x = np.arange(len(labels))
width = 0.25

fig, ax1 = plt.subplots(figsize=(8,5))
bar1 = ax1.bar(x - width, results['Avg. Query Time (ms)'], width, label='Query Time (ms)')
bar2 = ax1.bar(x, results['Storage (MB)'], width, label='Storage (MB)')
bar3 = ax1.bar(x + width, results['Update Overhead (%)'], width, label='Update Overhead (%)')

ax1.set_ylabel('Metric Values')
ax1.set_title('Performance Comparison of Index Tuning Approaches')
ax1.set_xticks(x)
ax1.set_xticklabels(labels, rotation=10)
ax1.legend()

plt.tight_layout()
plt.savefig("results_chart.png", dpi=300)
plt.show()
