# DBMS Case Study: Index Tuning Performance Comparison

This project simulates and compares the performance of three different database index tuning approaches: Manual DBA optimization, SQL Advisor, and a Proposed ML-based Tuner.

## Overview

The study evaluates three index tuning methodologies across key metrics:

- **Query Execution Time**: Average time taken to execute queries
- **Storage Requirements**: Space consumed by indexes
- **Update Overhead**: Performance impact during data modifications

## Project Structure

```text
dbms-case-study/
├── main.py                    # Main simulation script
├── pyproject.toml             # Project dependencies
├── synthetic_results.csv      # Generated performance results
├── results_chart.png          # Visualization of results
└── README.md                  # This file
```

## Results Summary

Based on synthetic data simulation with 50 queries:

| Method              | Avg. Query Time (ms) | Storage (MB) | Update Overhead (%) |
|---------------------|---------------------|--------------|---------------------|
| Manual (DBA)        | 1200.59             | 858.73       | 0.0                 |
| SQL Advisor         | 952.70              | 772.71       | 5.06                |
| Proposed ML Tuner   | 782.96              | 730.61       | 3.69                |

### Key Findings

1. **Query Performance**: The proposed ML Tuner achieves ~35% faster query times compared to manual DBA optimization
2. **Storage Efficiency**: ML Tuner reduces storage requirements by ~15% compared to manual approach
3. **Update Overhead**: ML Tuner introduces minimal overhead (3.69%) while maintaining better performance than SQL Advisor

## Requirements

- Python >= 3.12
- pandas >= 2.3.3
- matplotlib >= 3.10.7
- numpy

## Installation

Using pip:

```bash
pip install pandas matplotlib numpy
```

Or using uv (recommended):

```bash
uv sync
```

## Usage

Run the simulation:

```bash
python main.py
```

This will:

1. Generate synthetic performance data for 50 queries across three tuning methods
2. Save results to `synthetic_results.csv`
3. Create a visualization chart as `results_chart.png`
4. Display the results in the console

## Methodology

The simulation uses randomized data with realistic parameters:

- **Manual DBA**: Baseline performance (mean: 1200ms query time, 850MB storage)
- **SQL Advisor**: 15-25% improvement over manual, with 4-6% update overhead
- **ML Tuner**: 30-40% improvement over manual, with 3-4.5% update overhead

All metrics are normally distributed with appropriate variance to simulate real-world conditions.

## Output Files

- `synthetic_results.csv`: Tabular results with aggregate metrics
- `results_chart.png`: Bar chart comparing all three methods across all metrics

## License

This is an educational case study project.

## Contributing

Feel free to fork this repository and experiment with different parameters or add additional tuning methods for comparison.
