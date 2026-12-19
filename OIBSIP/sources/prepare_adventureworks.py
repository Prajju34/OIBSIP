"""Optional. Supply the directory of the six original Microsoft CSV files."""
import hashlib
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / "DataAnalytics-L1-CleaningData" / "data"


def read_table(folder, table, selection):
    # The original files have no header. Read only the required fields.
    return pd.read_csv(folder / (table + ".csv"), sep="|", header=None,
                       usecols=list(selection), dtype=str, keep_default_na=False).rename(columns=selection)


def join_tables(folder):
    sales = read_table(folder, "FactInternetSales", {
        0: "item", 1: "date_key", 4: "customer_id", 6: "currency",
        8: "order_id", 9: "line", 11: "units", 17: "cost_usd", 18: "sales_usd",
    })
    currency = read_table(folder, "DimCurrency", {0: "currency", 1: "iso"})
    customers = read_table(folder, "DimCustomer", {0: "customer_id", 8: "birth", 11: "gender"})
    products = read_table(folder, "DimProduct", {0: "item", 2: "sub", 5: "product"})
    subs = read_table(folder, "DimProductSubcategory", {0: "sub", 5: "cat"})
    cats = read_table(folder, "DimProductCategory", {0: "cat", 2: "category"})
    df = sales.merge(currency, how="left", validate="many_to_one")
    df = df[df.date_key.str.startswith("2013") & df.iso.eq("USD")].copy()
    for lookup in (customers, products, subs, cats):
        df = df.merge(lookup, how="left", validate="many_to_one")
    assert df.units.eq("1").all() and len(df) == 28786
    df["order_date"] = pd.to_datetime(df.date_key, format="%Y%m%d").dt.strftime("%Y-%m-%d")
    df["age"] = 2013 - pd.to_datetime(df.birth).dt.year
    df["gender"] = df.gender.map({"F": "Female", "M": "Male"})
    df["line_id"] = df.order_id + "-" + df.line.str.zfill(2)
    df = df[["line_id", "order_id", "order_date", "customer_id", "age", "gender",
             "product", "category", "sales_usd", "cost_usd"]].copy()
    assert df.line_id.is_unique and df.notna().all().all()
    for col in ["sales_usd", "cost_usd"]:
        df[col] = df[col].astype(float)
    return df.sort_values("line_id").reset_index(drop=True)


def make_exercise(df):
    # Reproducible, non-overlapping training errors. The original sample is unchanged.
    x = df.astype(object)
    positions = iter(np.random.default_rng(2701).permutation(len(x)).tolist())

    def take(n):
        return [next(positions) for _ in range(n)]

    idx = take(760)
    x.loc[idx, "order_date"] = pd.to_datetime(df.loc[idx, "order_date"]).dt.strftime("%d/%m/%Y")
    idx = take(830)
    x.loc[idx, "gender"] = df.loc[idx, "gender"].str[0].str.lower()
    idx = take(390)
    x.loc[idx, "category"] = "  " + df.loc[idx, "category"].str.upper() + " "
    idx = take(310)
    x.loc[idx, "sales_usd"] = df.loc[idx, "sales_usd"].map(lambda v: "$" + format(v, ",.4f"))
    idx = take(125)
    x.loc[idx, "age"] = df.loc[idx, "age"].astype(str) + " yrs"
    for col, n in [("category", 96), ("cost_usd", 75), ("age", 80), ("gender", 45)]:
        x.loc[take(n), col] = None
    x.loc[take(22), "age"] = 209
    # Four kinds of extra records that need to be set aside for a human review.
    bad = x.loc[take(32)].copy().reset_index(drop=True)
    bad["line_id"] = [f"SO{90000+i}-01" for i in range(len(bad))]
    bad["order_id"] = bad.line_id.str[:7]
    bad.loc[:7, "order_date"] = "31/02/2013"
    bad.loc[8:15, "sales_usd"] = -5.0
    bad.loc[16:23, "customer_id"] = None
    bad.loc[24:, "sales_usd"] = None
    return (pd.concat([x, bad, x.loc[take(140)]], ignore_index=True)
            .sample(frac=1, random_state=101).reset_index(drop=True))


if __name__ == "__main__":
    base = join_tables(Path(sys.argv[1]))
    catalog = base[["product", "category", "cost_usd"]].drop_duplicates()
    buyers = base[["customer_id", "gender", "age"]].drop_duplicates()
    assert catalog["product"].is_unique and buyers["customer_id"].is_unique
    DEST.mkdir(exist_ok=True, parents=True)
    for name, data in [("sales_export", make_exercise(base)), ("catalogue", catalog), ("buyers", buyers)]:
        data.to_csv(DEST / (name + ".csv"), index=False, lineterminator="\n")
    baseline = base.to_csv(index=False, float_format="%.4f", lineterminator="\n").encode()
    print("Original sample SHA-256", hashlib.sha256(baseline).hexdigest())
