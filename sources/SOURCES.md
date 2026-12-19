# Data sources and transformations

## Tasks 1 and 3 · AdventureWorks

The source is the [Microsoft AdventureWorks data warehouse sample](https://github.com/microsoft/sql-server-samples/tree/master/samples/databases/adventure-works/data-warehouse-install-script). The sample is fictional. The [original Microsoft MIT notice](Microsoft-MIT.txt) accompanies the extracts. All analysis relates to this sample company only.

The optional [preparation script](prepare_adventureworks.py) reads six pipe-delimited files from the linked directory. Download FactInternetSales.csv, DimProduct.csv, DimProductSubcategory.csv, DimProductCategory.csv, DimCustomer.csv and DimCurrency.csv into one folder. From the repository root run **python sources/prepare_adventureworks.py "path-to-original-files"**. This rewrites the Task 3 input files. Normal notebook use needs no download.

* Filter the currency label to USD and order dates to 2013. All 28,786 filtered rows have quantity one. No currency conversion is applied.
* Join the product, subcategory, category, customer and currency tables using many-to-one key checks. Keep only the fields in the data dictionary below. The lookup extracts come from this undamaged snapshot.
* Sort by line ID. Calculate the original file fingerprint before editing the data. The check in Task 3 uses the same field order, ISO dates, four decimal places and LF line endings.
* Add deliberate errors using seed 2701. Change 760 date formats, 830 gender labels, 390 category labels, 310 prices and 125 age formats. Remove 96 categories, 75 costs, 80 ages and 45 gender values. Set 22 ages to 209. Add 32 invalid rows and 140 duplicate rows, then shuffle. These are training conditions introduced by the script.
* Task 3 repairs this export. Task 1 includes a byte-identical copy of the clean table to allow separate execution. Running verify.py checks both.

| Column | Definition |
|---|---|
| line_id | Sales order number joined to a two-digit line number |
| order_id | Unique order number. Repeats across items in a basket |
| order_date | Date on which the purchase was placed |
| customer_id | Customer key, treated as text |
| age | Age at 31 December 2013, calculated from birth year |
| gender | Sample customer label, expanded from F or M |
| product | English product name including any size or colour |
| category | English product category |
| sales_usd | Recorded sales amount before tax and shipping |
| cost_usd | Total product cost on this line |

## Task 2 · Online Retail

Chen, D. (2015). [Online Retail](https://doi.org/10.24432/C5BW33) [Dataset]. UCI Machine Learning Repository. Licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [Dataset page and download](https://archive.ics.uci.edu/dataset/352/online+retail).

The compressed input retains 541,909 rows and eight fields. The workbook was exported to CSV with whole-number IDs, ISO-format timestamps and gzip compression. CSV conversion and all derived tables, figures and classifications are adaptations for this project. No endorsement by the original author is implied.

The source workbook SHA-256 is 43465a06f2ccf7c8b5bd2892bc7defb52f97487934fe93b16ae4c3936424676d. To regenerate the supplied input, install openpyxl in the project environment and run **python sources/prepare_uci.py "path-to-Online Retail.xlsx"**. This optional command overwrites the compressed input.

InvoiceNo identifies an invoice, StockCode an item and CustomerID an account. Quantity times UnitPrice gives gross line spend in pounds. InvoiceDate supplies the recency date. Description and Country are preserved for inspection. Currency and time window differ from AdventureWorks, so the two sources are never joined.
