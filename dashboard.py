import altair as alt
import pandas as pd

# ---------- Data loading and cleaning ----------

# the six attributes the dropdown can switch between
ATTRIBUTES = [
    "Inflation (%)",
    "Jobless rate (%)",
    "Debt (% of GDP)",
    "Interest rate (%)",
    "GDP per person ($)",
    "GDP ($bn)",
]


def load_data():
    df = pd.read_csv("country_economics_data.csv")

    df = df.rename(columns={
        "Name": "Country",
        "Population_millions": "Population (millions)",
        "GDP_billionUSD": "GDP ($bn)",
        "Inflation Rate_percent": "Inflation (%)",
        "Jobless Rate_percent": "Jobless rate (%)",
        "Debt to GDP_percent": "Debt (% of GDP)",
        "Interest Rate_percent": "Interest rate (%)",
    })

    df["GDP per person ($)"] = (df["GDP ($bn)"] / df["Population (millions)"] * 1000).round(0)

    keep = ["Country", "ID", "Capital", "Currency", "Region", "Population (millions)"] + ATTRIBUTES
    return df[keep]


def print_summary(df):
    print(f"{len(df)} countries, {len(df.columns)} columns kept\n")

    print("Missing values per attribute:")
    print(df[ATTRIBUTES].isna().sum().to_string(), "\n")

    print("Countries with 3+ missing attributes:")
    gaps = df[df[ATTRIBUTES].isna().sum(axis=1) >= 3]
    print(", ".join(gaps["Country"]), "\n")

    for col in ATTRIBUTES:
        s = df.set_index("Country")[col].dropna().sort_values()
        print(f"{col}: min {s.iloc[0]:,.1f} ({s.index[0]}), "
              f"median {s.median():,.1f}, max {s.iloc[-1]:,.1f} ({s.index[-1]})")


df = load_data()
print_summary(df)
