from langchain_core.tools import tool
import pandas as pd
from pathlib import Path


def make_tools(df: pd.DataFrame, chart_dir: Path):

    # Separate financial transaction types
    income_df = df[df["Category"] == "Income"].copy()

    investment_df = df[
        df["Category"] == "Savings & Investments"
    ].copy()

    # Consumption expenses exclude income and investments
    expenses_df = df[
        ~df["Category"].isin(["Income", "Savings & Investments"])
    ].copy()

    total_income = income_df["Amount"].sum()
    total_expenses = expenses_df["Amount"].sum()
    total_investments = investment_df["Amount"].sum()

    total_outflow = total_expenses + total_investments
    net_cash_flow = total_income - total_outflow

    def format_inr(amount):
        return f"₹{amount:,.2f}"

    @tool
    def get_financial_summary() -> str:
        """
        Returns the overall financial summary, including income,
        consumption expenses, investments, total outflow and net cash flow.
        """

        savings_rate = (
            (net_cash_flow / total_income) * 100
            if total_income > 0 else 0
        )

        summary = f"""FinPilot Financial Summary:

- Date Range: {df['Date'].min().strftime('%Y-%m-%d')} to {df['Date'].max().strftime('%Y-%m-%d')}
- Total Transactions: {len(df)}
- Total Income: {format_inr(total_income)}
- Consumption Expenses: {format_inr(total_expenses)}
- Investment Contributions: {format_inr(total_investments)}
- Total Outflow: {format_inr(total_outflow)}
- Net Cash Flow: {format_inr(net_cash_flow)}
- Net Savings Rate: {savings_rate:.2f}%
"""
        return summary

    @tool
    def get_category_spending() -> str:
        """
        Returns category-wise consumption spending totals,
        transaction counts and percentages. Excludes income
        and investment contributions.
        """

        if expenses_df.empty:
            return "No consumption expense data available."

        expense_total = expenses_df["Amount"].sum()

        cat_summary = (
            expenses_df.groupby("Category")["Amount"]
            .agg(["sum", "count"])
            .sort_values(by="sum", ascending=False)
        )

        md = (
            "| Category | Total Spent | Transaction Count | % of Total |\n"
            "|---|---:|---:|---:|\n"
        )

        for cat, row in cat_summary.iterrows():
            pct = (
                row["sum"] / expense_total * 100
                if expense_total > 0 else 0
            )

            md += (
                f"| {cat} | {format_inr(row['sum'])} "
                f"| {int(row['count'])} | {pct:.1f}% |\n"
            )

        return md

    @tool
    def get_transactions_by_category(category: str) -> str:
        """
        Returns transactions belonging to a specified category.
        Supports all categories, including Income and Savings & Investments.
        """

        cat_df = df[
            df["Category"].str.lower() == category.strip().lower()
        ]

        if cat_df.empty:
            return f"No transactions found for category '{category}'."

        md = (
            "| Date | Description | Amount |\n"
            "|---|---|---:|\n"
        )

        for _, row in cat_df.head(50).iterrows():
            md += (
                f"| {row['Date'].strftime('%Y-%m-%d')} "
                f"| {row['Description']} "
                f"| {format_inr(row['Amount'])} |\n"
            )

        return md

    @tool
    def get_top_expenses(limit: int = 10) -> str:
        """
        Returns the largest consumption expense transactions.
        Excludes income and investment contributions.
        """

        limit = max(1, min(int(limit), 50))

        top = expenses_df.nlargest(limit, "Amount")

        if top.empty:
            return "No expense transactions available."

        md = (
            "| Date | Description | Category | Amount |\n"
            "|---|---|---|---:|\n"
        )

        for _, row in top.iterrows():
            md += (
                f"| {row['Date'].strftime('%Y-%m-%d')} "
                f"| {row['Description']} "
                f"| {row['Category']} "
                f"| {format_inr(row['Amount'])} |\n"
            )

        return md

    @tool
    def search_transactions(query: str) -> str:
        """
        Searches transaction descriptions using case-insensitive text matching.
        Searches all transaction types, including income and investments.
        """

        results = df[
            df["Description"].str.contains(
                query.strip(),
                case=False,
                na=False,
                regex=False
            )
        ]

        if results.empty:
            return f"No transactions matching '{query}' found."

        md = (
            "| Date | Description | Category | Amount |\n"
            "|---|---|---|---:|\n"
        )

        for _, row in results.head(30).iterrows():
            md += (
                f"| {row['Date'].strftime('%Y-%m-%d')} "
                f"| {row['Description']} "
                f"| {row['Category']} "
                f"| {format_inr(row['Amount'])} |\n"
            )

        return md

    return [
        get_financial_summary,
        get_category_spending,
        get_transactions_by_category,
        get_top_expenses,
        search_transactions
    ]















# from langchain_core.tools import tool
# import pandas as pd
# import matplotlib.pyplot as plt
# import seaborn as sns
# from pathlib import Path
# from datetime import datetime

# def make_tools(df: pd.DataFrame, chart_dir: Path):
    
#     @tool
#     def get_financial_summary() -> str:
#         """
#         Returns a high-level summary of the user's financial dataset, including date range,
#         total transactions, total income, total expenses, and net savings.
#         """
#         expenses_df = df[df['Category'] != 'Income']
#         income_df = df[df['Category'] == 'Income']
#         total_expenses = expenses_df['Amount'].sum()
#         total_income = income_df['Amount'].sum()
#         net_savings = total_income - total_expenses
        
#         summary = f"""Financial Dataset Overview:
# - Date Range: {df['Date'].min().strftime('%Y-%m-%d')} to {df['Date'].max().strftime('%Y-%m-%d')}
# - Total Transactions: {len(df)}
# - Total Income: ${total_income:.2f}
# - Total Expenses: ${total_expenses:.2f}
# - Net Savings: ${net_savings:.2f}
# """
#         return summary

#     @tool
#     def get_category_spending() -> str:
#         """
#         Returns a markdown table of category-wise spending totals, counts, and percentages.
#         """
#         expenses_df = df[df['Category'] != 'Income']
#         if expenses_df.empty:
#             return "No expense data."
#         total_expenses = expenses_df['Amount'].sum()
#         cat_summary = expenses_df.groupby('Category')['Amount'].agg(['sum', 'count']).sort_values(by='sum', ascending=False)
        
#         md = "| Category | Total Spent | Transaction Count | % of Total |\n|---|---|---|---|\n"
#         for cat, row in cat_summary.iterrows():
#             pct = (row['sum'] / total_expenses * 100) if total_expenses > 0 else 0
#             md += f"| {cat} | ${row['sum']:.2f} | {row['count']} | {pct:.1f}% |\n"
#         return md

#     @tool
#     def get_transactions_by_category(category: str) -> str:
#         """
#         Returns a list of transactions belonging to a specific category (case-insensitive).
#         For example: category='Food & Dining' or category='Transport'.
#         """
#         cat_df = df[df['Category'].str.lower() == category.lower()]
#         if cat_df.empty:
#             return f"No transactions found for category '{category}'."
        
#         md = "| Date | Description | Amount |\n|---|---|---|\n"
#         for _, row in cat_df.head(50).iterrows():
#             md += f"| {row['Date'].strftime('%Y-%m-%d')} | {row['Description']} | ${row['Amount']:.2f} |\n"
#         return md

#     @tool
#     def get_top_expenses(limit: int = 10) -> str:
#         """
#         Returns the top largest expense transactions (outliers).
#         """
#         expenses_df = df[df['Category'] != 'Income']
#         top = expenses_df.nlargest(limit, 'Amount')
        
#         md = "| Date | Description | Category | Amount |\n|---|---|---|---|\n"
#         for _, row in top.iterrows():
#             md += f"| {row['Date'].strftime('%Y-%m-%d')} | {row['Description']} | {row['Category']} | ${row['Amount']:.2f} |\n"
#         return md

#     @tool
#     def search_transactions(query: str) -> str:
#         """
#         Search for transactions whose descriptions contain the search query (case-insensitive).
#         """
#         results = df[df['Description'].str.contains(query, case=False, na=False)]
#         if results.empty:
#             return f"No transactions matching '{query}' found."
        
#         md = "| Date | Description | Category | Amount |\n|---|---|---|---|\n"
#         for _, row in results.head(30).iterrows():
#             md += f"| {row['Date'].strftime('%Y-%m-%d')} | {row['Description']} | {row['Category']} | ${row['Amount']:.2f} |\n"
#         return md

#     return [get_financial_summary, get_category_spending, get_transactions_by_category, get_top_expenses, search_transactions]
