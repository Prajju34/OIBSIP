# Cleaning Data

Prajwal Sunilkumar Mali · Data Analytics · Level 1 · Task 3

[Open the executed notebook](PrajwalSunilkumarMali_Task3.ipynb) · [Browse the outputs](outputs) · [Input files](data) · [Data sources](../sources/SOURCES.md)

## Method

Use a deliberately damaged training copy of AdventureWorks with reference tables for buyers and products. Standardise dates, ages, currency strings and labels. Remove exact copies, record rejected lines, repair gaps from verified keys and inspect IQR outliers. Compare the recovered output with the undamaged source using SHA-256.

## Results

| Measure | Before | After |
|---|---:|---:|
| Rows | 28,958 | 28,786 |
| Missing cells | 312 | 0 |
| Duplicate rows | 140 | 0 |
| Fields with correct types | 5/10 | 10/10 |

The [quarantine](outputs/quarantine.csv) accounts for the other 32 rejected lines. The [clean export](outputs/cleaned_sales.csv) matches the original sample. Comparing within product categories reduced price flags from 5,414 to 295. Legitimate high-priced bikes were retained.

![Item price ranges](outputs/price_ranges.png)

All defects were introduced for this exercise. The independent reference values are specific to this snapshot.

## Reproduce

Use the [setup instructions](../README.md) in the repository root. Open the notebook in JupyterLab and run all cells, or run **python run_all.py 3** from the root in the project environment. The CSV and PNG files go into this folder’s outputs directory. Open **PrajwalSunilkumarMali_Task3.html** locally to read the saved results offline and expand the Python code. The HTML is a snapshot.
