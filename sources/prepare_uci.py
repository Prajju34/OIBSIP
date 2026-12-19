"""Optional conversion. Run with the path to UCI's original Online Retail.xlsx."""
from pathlib import Path
import sys
import pandas as pd

if __name__ == "__main__":
    folder = Path(__file__).resolve().parents[1] / "DataAnalytics-L1-CustomerSegmentation" / "data"
    frame = pd.read_excel(sys.argv[1], engine="openpyxl")
    assert frame.shape == (541909, 8)
    frame["CustomerID"] = frame["CustomerID"].astype("Int64")
    frame.to_csv(folder / "online_retail.csv.gz", index=False, lineterminator="\n",
                 date_format="%Y-%m-%d %H:%M:%S", compression={"method": "gzip", "mtime": 0})
