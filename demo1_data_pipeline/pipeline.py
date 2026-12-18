"""Demo 1: messy CSV -> cleaned Excel + summary + charts (portfolio sample).

Usage:
    python pipeline.py --input messy_sales.csv --outdir out
"""
import argparse
import os
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def clean(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    # normalise column names
    df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]
    # drop exact duplicate rows
    df = df.drop_duplicates()
    # dates
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    # numbers with currency symbols / commas
    for col in ["units", "unit_price"]:
        df[col] = (
            df[col]
            .astype(str)
            .str.replace(r"[$,]", "", regex=True)
            .replace({"nan": None, "": None})
        )
        df[col] = pd.to_numeric(df[col], errors="coerce")
    # fill missing units with median per product, missing price with median
    df["units"] = df["units"].fillna(df.groupby("product")["units"].transform("median"))
    df["units"] = df["units"].fillna(df["units"].median()).astype(int)
    df["unit_price"] = df["unit_price"].fillna(df["unit_price"].median())
    # text cleanup
    df["region"] = df["region"].fillna("Unknown").str.strip().str.title()
    df["product"] = df["product"].fillna("Unknown").str.strip()
    df["revenue"] = (df["units"] * df["unit_price"]).round(2)
    df["month"] = df["date"].dt.to_period("M").astype(str)
    return df.dropna(subset=["date"])


def build_report(df: pd.DataFrame, outdir: str) -> None:
    os.makedirs(os.path.join(outdir, "charts"), exist_ok=True)

    monthly = df.groupby("month")["revenue"].sum().reset_index()
    by_region = df.groupby("region")["revenue"].sum().sort_values(ascending=False).reset_index()
    top_products = df.groupby("product")["revenue"].sum().sort_values(ascending=False).head(5).reset_index()

    xlsx = os.path.join(outdir, "cleaned_report.xlsx")
    with pd.ExcelWriter(xlsx, engine="openpyxl") as xl:
        df.to_excel(xl, sheet_name="cleaned_data", index=False)
        monthly.to_excel(xl, sheet_name="monthly", index=False)
        by_region.to_excel(xl, sheet_name="by_region", index=False)
        top_products.to_excel(xl, sheet_name="top_products", index=False)

    plt.figure(figsize=(8, 4))
    plt.plot(monthly["month"], monthly["revenue"], marker="o")
    plt.title("Monthly revenue")
    plt.ylabel("Revenue ($)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(os.path.join(outdir, "charts", "monthly_revenue.png"), dpi=140)
    plt.close()

    plt.figure(figsize=(8, 4))
    plt.bar(by_region["region"], by_region["revenue"])
    plt.title("Revenue by region")
    plt.ylabel("Revenue ($)")
    plt.tight_layout()
    plt.savefig(os.path.join(outdir, "charts", "revenue_by_region.png"), dpi=140)
    plt.close()

    print(f"Rows after cleaning: {len(df)}")
    print(f"Total revenue: ${df['revenue'].sum():,.2f}")
    print(f"Report written to: {xlsx}")
    print("Charts:", os.listdir(os.path.join(outdir, "charts")))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True)
    ap.add_argument("--outdir", default="out")
    args = ap.parse_args()
    df = pd.read_csv(args.input)
    clean(df).pipe(build_report, args.outdir)


if __name__ == "__main__":
    main()
