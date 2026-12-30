import os
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

from dotenv import load_dotenv
from agno.agent import Agent
from agno.models.google import Gemini

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "sales.csv"
OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_DIR.mkdir(exist_ok=True)

MODEL_ID = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")


def inspect_sales_data() -> str:
    """Read the sales CSV and return its structure and sample records."""
    df = pd.read_csv(DATA_FILE)

    return (
        f"Columns: {list(df.columns)}\n"
        f"Rows: {len(df)}\n"
        f"Data types:\n{df.dtypes.to_string()}\n\n"
        f"Sample records:\n{df.head(10).to_string(index=False)}"
    )


def calculate_sales_metrics() -> str:
    """Calculate total revenue, units, monthly revenue, and regional revenue."""
    df = pd.read_csv(DATA_FILE)

    total_revenue = df["revenue"].sum()
    total_units = df["units_sold"].sum()
    average_revenue = df["revenue"].mean()

    monthly = df.groupby("month")["revenue"].sum().sort_values(ascending=False)
    regional = df.groupby("region")["revenue"].sum().sort_values(ascending=False)

    return (
        f"Total revenue: {total_revenue:,.2f}\n"
        f"Total units sold: {total_units}\n"
        f"Average row revenue: {average_revenue:,.2f}\n\n"
        f"Revenue by month:\n{monthly.to_string()}\n\n"
        f"Revenue by region:\n{regional.to_string()}"
    )


def create_sales_chart() -> str:
    """Create a monthly revenue chart and save it in the output folder."""
    df = pd.read_csv(DATA_FILE)
    monthly = df.groupby("month")["revenue"].sum()

    month_order = [
        "January", "February", "March",
        "April", "May", "June",
    ]
    monthly = monthly.reindex(month_order)

    chart_path = OUTPUT_DIR / "monthly_revenue.png"

    plt.figure(figsize=(10, 5))
    monthly.plot(kind="bar")
    plt.title("Monthly Revenue")
    plt.xlabel("Month")
    plt.ylabel("Revenue")
    plt.xticks(rotation=30)
    plt.tight_layout()
    plt.savefig(chart_path)
    plt.close()

    return f"Chart created: {chart_path}"


def save_analysis_report(content: str) -> str:
    """Save the completed data analysis report as Markdown.

    Args:
        content: Complete Markdown report content.
    """
    report_path = OUTPUT_DIR / "sales_analysis_report.md"
    report_path.write_text(content, encoding="utf-8")
    return f"Report saved: {report_path}"


data_agent = Agent(
    name="Autonomous Data Analyst",
    model=Gemini(id=MODEL_ID),
    tools=[
        inspect_sales_data,
        calculate_sales_metrics,
        create_sales_chart,
        save_analysis_report,
    ],
    instructions=[
        "Act as a business data analyst.",
        "Inspect the CSV before drawing conclusions.",
        "Use the calculation tool for numerical results.",
        "Use the chart tool when a visual trend is useful.",
        "Do not invent data or calculations.",
        "Explain important trends in plain language.",
        "Mention that this is a demonstration dataset.",
        "Save the final report using save_analysis_report.",
        "Include an executive summary, key metrics, findings, and limitations.",
    ],
    markdown=True,
)


if __name__ == "__main__":
    data_agent.print_response(
        "Analyze the sales dataset. Find the strongest month and region, "
        "calculate key metrics, create a monthly revenue chart, and save "
        "a complete Markdown report.",
        stream=True, show_full_reasoning=True, stream_intermediate_steps=True,
    )
