import pandas as pd
from pathlib import Path

# -------------------------------------------------
# 1. Load the original dataset
# -------------------------------------------------

INPUT_FILE = Path("finpilot_synthetic_transactions_2026.csv")
OUTPUT_FILE = Path("finpilot_realistic_transactions_2026.csv")

if not INPUT_FILE.exists():
    raise FileNotFoundError(f"Could not find {INPUT_FILE}")

df = pd.read_csv(INPUT_FILE)
original = df.copy()

required_columns = {"Date", "Description", "Amount", "Category"}

if not required_columns.issubset(df.columns):
    raise ValueError("The CSV does not contain all required columns.")

df["Date"] = pd.to_datetime(df["Date"], errors="raise")
df["Amount"] = pd.to_numeric(df["Amount"], errors="raise")
df["Description"] = df["Description"].fillna("").astype(str)

if (df["Amount"] <= 0).any():
    raise ValueError("The original dataset contains zero or negative amounts.")

# -------------------------------------------------
# 2. Identify the five unusual transactions
# -------------------------------------------------

special_descriptions = [
    "emergency home appliance repair",
    "unexpected medical procedure",
    "laptop replacement purchase",
    "urgent family travel booking",
    "large annual insurance payment",
]

description_lower = df["Description"].str.lower()

special_mask = pd.Series(False, index=df.index)

for description in special_descriptions:
    matches = description_lower.str.contains(description, regex=False)

    if matches.sum() != 1:
        raise ValueError(
            f"Expected exactly one transaction matching '{description}', "
            f"but found {matches.sum()}. No output file was created."
        )

    special_mask |= matches

# -------------------------------------------------
# 3. Preserve important recurring transactions
# -------------------------------------------------

income_mask = df["Category"].str.strip().str.lower().eq("income")

fixed_mask = (
    df["Category"].str.strip().str.lower().isin(
        ["housing", "savings & investments"]
    )
    | description_lower.str.contains(
        "monthly health insurance premium",
        regex=False
    )
)

# Income, fixed transactions and unusual transactions
# must remain unchanged.
protected_mask = income_mask | fixed_mask | special_mask

# -------------------------------------------------
# 4. Set a realistic monthly spending target
# -------------------------------------------------

df["Month"] = df["Date"].dt.to_period("M")

monthly_income = (
    df.loc[income_mask]
    .groupby("Month")["Amount"]
    .sum()
)

for month in df["Month"].unique():

    month_mask = df["Month"].eq(month)

    income = monthly_income.get(month, 0)

    if income <= 0:
        raise ValueError(f"No income found for {month}.")

    fixed_expenses = df.loc[
        month_mask & fixed_mask, "Amount"
    ].sum()

    # Aim to keep ordinary spending, rent, investments
    # and recurring insurance within 80% of income.
    monthly_target = (0.80 * income) - fixed_expenses

    if monthly_target <= 0:
        raise ValueError(
            f"Invalid ordinary spending budget for {month}."
        )

    eligible_mask = (
        month_mask
        & ~protected_mask
    )

    current_spending = df.loc[
        eligible_mask, "Amount"
    ].sum()

    if current_spending <= 0:
        continue

    # Preserve the relative spending pattern while
    # reducing ordinary spending proportionally.
    factor = monthly_target / current_spending

    df.loc[eligible_mask, "Amount"] = (
        df.loc[eligible_mask, "Amount"] * factor
    ).round(2)

    # Correct any rounding difference.
    adjusted_total = df.loc[
        eligible_mask, "Amount"
    ].sum()

    difference = round(monthly_target - adjusted_total, 2)

    largest_index = df.loc[
        eligible_mask, "Amount"
    ].idxmax()

    df.loc[largest_index, "Amount"] = round(
        df.loc[largest_index, "Amount"] + difference, 2
    )

# -------------------------------------------------
# 5. Remove temporary column and save new CSV
# -------------------------------------------------

df.drop(columns=["Month"], inplace=True)

if len(df) != len(original):
    raise ValueError("Transaction count changed unexpectedly.")

if not df["Category"].value_counts().equals(
    original["Category"].value_counts()
):
    raise ValueError("Category counts changed unexpectedly.")

if not df.loc[protected_mask, "Amount"].equals(
    original.loc[protected_mask, "Amount"]
):
    raise ValueError("A protected transaction was modified.")

if df["Amount"].isna().any() or (df["Amount"] <= 0).any():
    raise ValueError("Invalid amounts found in the new dataset.")

df.to_csv(OUTPUT_FILE, index=False, float_format="%.2f")

# -------------------------------------------------
# 6. Print validation report
# -------------------------------------------------

income_total = df.loc[income_mask, "Amount"].sum()

investment_total = df.loc[
    df["Category"].eq("Savings & Investments"), "Amount"
].sum()

expense_total = df.loc[
    ~income_mask & ~df["Category"].eq("Savings & Investments"),
    "Amount"
].sum()

total_outflow = df.loc[~income_mask, "Amount"].sum()

print("\n" + "=" * 55)
print("       FINPILOT DATASET IMPROVEMENT REPORT")
print("=" * 55)

print(f"Original transactions : {len(original)}")
print(f"New transactions      : {len(df)}")
print(f"Number of categories  : {df['Category'].nunique()}")

print(f"\nTotal income          : ₹{income_total:,.2f}")
print(f"Consumption expenses  : ₹{expense_total:,.2f}")
print(f"Investment contributions: ₹{investment_total:,.2f}")
print(f"Total outflow         : ₹{total_outflow:,.2f}")
print(f"Net cash flow         : ₹{income_total - total_outflow:,.2f}")

print("\nMonthly financial summary:")

report = df.assign(
    Month=pd.to_datetime(df["Date"]).dt.to_period("M")
)

monthly_report = report.groupby("Month").apply(
    lambda group: pd.Series({
        "Income": group.loc[
            group["Category"].eq("Income"), "Amount"
        ].sum(),
        "Outflow": group.loc[
            ~group["Category"].eq("Income"), "Amount"
        ].sum(),
    }),
    include_groups=False
)

monthly_report["Net Cash Flow"] = (
    monthly_report["Income"] - monthly_report["Outflow"]
)

print(monthly_report.round(2).to_string())

print("\nUnusual transactions preserved:")
print(
    df.loc[special_mask, ["Date", "Description", "Amount", "Category"]]
    .to_string(index=False)
)

print("\nSUCCESS! New dataset saved as:")
print(OUTPUT_FILE)
print("=" * 55)