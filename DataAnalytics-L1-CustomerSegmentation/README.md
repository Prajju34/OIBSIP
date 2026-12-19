# Customer Segmentation Analysis

Prajwal Sunilkumar Mali · Data Analytics · Level 1 · Task 2

[Open the executed notebook](PrajwalSunilkumarMali_Task2.ipynb) · [Browse the outputs](outputs) · [Input files](data) · [Data sources](../sources/SOURCES.md)

## Method

Start with 541,909 UCI lines. Remove anonymous transactions, cancellations, non-positive purchases, fees and adjustments. Retain positive repeated lines with no definitive line key. Measure the impact of dropping them separately. Aggregate by buyer, apply log1p and StandardScaler, then fit K-means from K = 1 to 9.

## Findings

The elbow identifies three groups. K = 2 scored higher on silhouette, so the third group is a business choice worth testing. 18,402 qualifying invoices represent GBP 8,761,066.65 in gross purchases. Historical spend is a limited customer-value proxy. Refunds, costs and future purchases are outside this calculation.

| Segment | Customers | Spend share | Proposed test |
|---|---:|---:|---|
| Lapsed / light | 1,873 | 7.70% | One reminder |
| Regular | 1,709 | 24.33% | Relevant add-on |
| High value | 752 | 67.97% | Early restock access |

![Segment sizes and gross spending shares](outputs/segment_size.png)

Chen, D. (2015), [Online Retail](https://doi.org/10.24432/C5BW33), UCI Machine Learning Repository, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Adapted to compressed CSV and aggregated into customer groups.

## Reproduce

Use the [setup instructions](../README.md) in the repository root. Open the notebook in JupyterLab and run all cells, or run **python run_all.py 2** from the root in the project environment. The CSV and PNG files go into this folder’s outputs directory. Open **PrajwalSunilkumarMali_Task2.html** locally to read the saved results offline and expand the Python code. The HTML is a snapshot.
