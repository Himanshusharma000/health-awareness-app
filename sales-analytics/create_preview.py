"""Create a portfolio-ready PNG preview from the real Sales Analytics workflow outputs."""
from pathlib import Path
import sys
import matplotlib.pyplot as plt
import numpy as np
from analyze import build_dataset

ROOT = Path(__file__).parent
OUT = ROOT / "docs" / "screenshots" / "sales-analytics-dashboard.png"

def main():
    df = build_dataset()
    monthly = df.groupby(df["date"].dt.month)["revenue"].sum()
    categories = df.groupby("category")["revenue"].sum().sort_values()
    stores = df.groupby("store")["revenue"].sum().sort_values(ascending=False)
    revenue = float(df["revenue"].sum())
    orders = len(df)
    units = int(df["quantity"].sum())
    aov = revenue / orders

    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9})
    fig = plt.figure(figsize=(6.95, 4.9), dpi=144, facecolor="#f3f6fb")
    fig.text(.055, .94, "HIMANSHU SHARMA  /  PROJECT PORTFOLIO", fontsize=7, weight="bold", color="#52657d")
    fig.text(.055, .885, "Retail Sales Analytics", fontsize=20, weight="bold", color="#172b4d")
    fig.text(.055, .845, "Executive KPIs · monthly trend · category and store performance", fontsize=8, color="#60738d")
    cards = [("REVENUE", f"${revenue:,.0f}"), ("ORDERS", f"{orders:,}"), ("UNITS SOLD", f"{units:,}"), ("AVG. ORDER VALUE", f"${aov:,.2f}")]
    for i, (label, value) in enumerate(cards):
        x = .055 + i * .23
        fig.text(x, .765, label, fontsize=6.5, weight="bold", color="#73839a")
        fig.text(x, .715, value, fontsize=15, weight="bold", color="#19385f")
    ax1 = fig.add_axes([.08, .16, .53, .43], facecolor="white")
    ax1.plot(monthly.index, monthly.values, marker="o", linewidth=2.4, color="#3478c8", markersize=3.5)
    ax1.fill_between(monthly.index, monthly.values, color="#8ab5ea", alpha=.2)
    ax1.set_title("Monthly revenue · 2025", loc="left", fontsize=9, weight="bold", color="#203653", pad=10)
    ax1.set_xticks(range(1, 13)); ax1.set_xticklabels(["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"], fontsize=6)
    ax1.tick_params(axis="y", labelsize=6); ax1.grid(axis="y", alpha=.18); ax1.spines[["top","right","left"]].set_visible(False)
    ax2 = fig.add_axes([.68, .36, .27, .23], facecolor="white")
    ax2.barh(categories.index, categories.values, color="#5792d6")
    ax2.set_title("Revenue by category", loc="left", fontsize=9, weight="bold", color="#203653", pad=10)
    ax2.tick_params(axis="both", labelsize=6); ax2.grid(axis="x", alpha=.15); ax2.spines[["top","right","left"]].set_visible(False)
    ax3 = fig.add_axes([.68, .14, .27, .15], facecolor="white")
    ax3.barh(stores.index, stores.values, color="#7da7d7")
    ax3.set_title("Revenue by store", loc="left", fontsize=9, weight="bold", color="#203653", pad=8)
    ax3.tick_params(axis="both", labelsize=6); ax3.grid(axis="x", alpha=.15); ax3.spines[["top","right","left"]].set_visible(False)
    fig.text(.055, .055, "Synthetic retail transactions generated with a fixed random seed. Not real company data.", fontsize=6.5, color="#7a8798")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT, dpi=144, facecolor=fig.get_facecolor(), bbox_inches="tight", pad_inches=.18)
    plt.close(fig)
    print(f"Created {OUT}")

if __name__ == "__main__":
    main()
