# OIBSIP · Data Analytics

**Prajwal Sunilkumar Mali** · Oasis Infobyte · Level 1

How should a retailer decide what to stock and which buyers to contact? These three notebooks cover data quality, retail exploration and customer segmentation.

| Task | Notebook | Result |
|---|---|---|
| 1 | [EDA on Retail Sales Data](DataAnalytics-L1-EDARetailSales/PrajwalSunilkumarMali_Task1.ipynb) | Accessories led by volume. Bikes generated 93.9% of sales. |
| 2 | [Customer Segmentation Analysis](DataAnalytics-L1-CustomerSegmentation/PrajwalSunilkumarMali_Task2.ipynb) | 752 high-value buyers contributed 68% of gross spend. |
| 3 | [Cleaning Data](DataAnalytics-L1-CleaningData/PrajwalSunilkumarMali_Task3.ipynb) | All 28,786 original sales lines were recovered and verified. |

**Read offline.** Extract the project and double-click START_HERE.html. All charts and code are embedded in the individual reports. Each folder also contains the original notebook, inputs, outputs and a project README.

**Follow the data.** Read Task 3 before Task 1 to trace the sales data. Task 1 has a copy of Task 3’s verified output so each project runs independently. Task 2 uses a different company, time period and currency.

## Run on Windows

Open PowerShell in the extracted OIBSIP folder. The first setup needs internet access to install the packages. This project was tested with Python 3.12. Use an isolated environment to avoid changing existing packages.

    py -3.12 -m venv .venv312
    .\.venv312\Scripts\python.exe -m pip install -r requirements.txt
    .\.venv312\Scripts\python.exe run_all.py

The runner executes each supplied notebook’s Python cells in order and refreshes the CSV and PNG files. It then checks the outputs. It does not overwrite the notebooks or HTML snapshots. To change an analysis, open JupyterLab and use Restart Kernel and Run All Cells. Save the notebook after reviewing the results.

    .\.venv312\Scripts\python.exe -m jupyterlab

On macOS or Linux, use python3 to create the environment and .venv/bin/python as the interpreter. To check the included results without installing packages, run **python verify.py**. The checks deliberately compare against the supplied input snapshots. Update the relevant checks if you change the inputs.

## Reproducibility

The original reference run used pandas 2.2.3, NumPy 2.3.5, Matplotlib 3.10.8, seaborn 0.13.2 and scikit-learn 1.8.0. The project was also checked with pandas 2.3.3 and NumPy 2.5.5 on Python 3.12. Small cluster differences can occur across versions. K-means uses 25 initialisations and seed 42. All datasets are included. See [sources and preparation](sources/SOURCES.md) for attribution, licensing, assumptions and optional extraction scripts.

Microsoft’s AdventureWorks sample is fictional. The cleaning exercise deliberately introduces corruptions. The UK purchases are historical. Suggested marketing actions are hypotheses to test. No campaign outcomes are claimed.

## Assistance

The initial code, explanations and verification checks were prepared with AI assistance. Data sources and transformations are documented so the work can be inspected and reproduced.
