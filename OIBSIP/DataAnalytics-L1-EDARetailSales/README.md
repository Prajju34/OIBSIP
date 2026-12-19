# EDA on Retail Sales Data

Prajwal Sunilkumar Mali · Data Analytics · Level 1 · Task 1

[Open the executed notebook](PrajwalSunilkumarMali_Task1.ipynb) · [Browse the outputs](outputs) · [Input files](data) · [Data sources](../sources/SOURCES.md)

## Method

Use one unit per verified sales line for product ranking and a unique customer table for age and gender counts. Reconcile monthly and quarterly revenue against the full 2013 USD total. Measure attachment by checking which orders contain both a bike and an accessory.

## Findings

* 11,415 orders produced USD 8,802,690.07 of revenue. Q4 contributed 33.8%.
* The 30 oz. water bottle led with 2,272 units. Bikes made up 18.4% of units and 93.9% of revenue.
* 1,278 of 5,295 bike orders lacked an accessory. Test an optional prompt and track gross profit per eligible shopper.

![Category sales and quantities](outputs/category_mix.png)

The input is a verified copy of Task 3’s output. One year and one currency limit any inference about seasonality or the wider market.

## Reproduce

Use the [setup instructions](../README.md) in the repository root. Open the notebook in JupyterLab and run all cells, or run **python run_all.py 1** from the root in the project environment. The CSV and PNG files go into this folder’s outputs directory. Open **PrajwalSunilkumarMali_Task1.html** locally to read the saved results offline and expand the Python code. The HTML is a snapshot.
