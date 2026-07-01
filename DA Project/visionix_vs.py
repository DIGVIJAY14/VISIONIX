# ==========================================================
# VISIONIX DASHBOARD
# ==========================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# ==========================================================
# CSV FILE
# ==========================================================

CSV_FILE = "updated data.csv"

# ==========================================================
# LOAD DATA
# ==========================================================

df = pd.read_csv(CSV_FILE)

# ==========================================================
# THEME
# ==========================================================

BG = "#07111F"
CARD = "#0F172A"
TEXT = "#FFFFFF"
GRID = "#334155"

BLUE = "#38BDF8"
GREEN = "#22C55E"
PURPLE = "#A855F7"
AMBER = "#F59E0B"
PINK = "#EC4899"

PALETTE = [BLUE, GREEN, PURPLE, AMBER, PINK]

plt.style.use("dark_background")

plt.rcParams["figure.facecolor"] = BG
plt.rcParams["axes.facecolor"] = CARD
plt.rcParams["savefig.facecolor"] = BG

# ==========================================================
# AXIS STYLE
# ==========================================================

def style_axis(ax, xlabel="", ylabel="", title=""):

    ax.set_title(
        title,
        fontsize=24,
        fontweight="bold",
        color="white",
        pad=15
    )

    ax.set_xlabel(
        xlabel,
        fontsize=18,
        fontweight="bold",
        color="white"
    )

    ax.set_ylabel(
        ylabel,
        fontsize=18,
        fontweight="bold",
        color="white"
    )

    ax.tick_params(
        axis="x",
        labelsize=15,
        colors="white",
        rotation=20
    )

    ax.tick_params(
        axis="y",
        labelsize=15,
        colors="white"
    )

    for label in ax.get_xticklabels():
        label.set_fontweight("bold")

    for label in ax.get_yticklabels():
        label.set_fontweight("bold")

    ax.grid(
        linestyle="--",
        alpha=0.4
    )

# ==========================================================
# 1. REVENUE BY PRODUCT CATEGORY
# ==========================================================

fig, ax = plt.subplots(figsize=(14,8))

revenue = (
    df.groupby("ProductCategory")["Revenue"]
    .sum()
)

bars = ax.bar(
    revenue.index,
    revenue.values,
    color=PALETTE[:len(revenue)]
)

style_axis(
    ax,
    "Product Category",
    "Revenue (₹)",
    "Revenue by Product Category"
)

ax.legend(
    ["Revenue"],
    loc="upper right"
)

plt.tight_layout()
plt.show()

# ==========================================================
# 2. REVENUE BY STATE
# ==========================================================

fig, ax = plt.subplots(figsize=(14,8))

state_rev = (
    df.groupby("State")["Revenue"]
    .sum()
    .sort_values()
)

ax.barh(
    state_rev.index,
    state_rev.values,
    color=BLUE
)

style_axis(
    ax,
    "Revenue (₹)",
    "State",
    "Revenue by State"
)

plt.tight_layout()
plt.show()

# ==========================================================
# 3. PIE CHART
# ==========================================================

fig, ax = plt.subplots(figsize=(9,9))

payment = df["PaymentMethod"].value_counts()

wedges, texts, autotexts = ax.pie(
    payment.values,
    labels=payment.index,
    autopct="%1.1f%%",
    colors=PALETTE,
    startangle=90
)

ax.legend(
    wedges,
    payment.index,
    title="Payment Method",
    bbox_to_anchor=(1.05,1)
)

plt.title("Payment Method Distribution")
plt.show()

# ==========================================================
# 4. DONUT CHART
# ==========================================================

fig, ax = plt.subplots(figsize=(10,10))

status = df["OrderStatus"].value_counts()

wedges, texts, autotexts = ax.pie(
    status.values,
    labels=status.index,
    autopct="%1.1f%%",
    startangle=90,
    colors=PALETTE,
    pctdistance=1.15,
    labeldistance=1.35,
    wedgeprops=dict(width=0.4)
)

centre = plt.Circle(
    (0,0),
    0.60,
    color=CARD
)

ax.add_artist(centre)

ax.legend(
    wedges,
    status.index,
    title="Order Status",
    bbox_to_anchor=(1.05,1)
)

plt.title("Order Status Distribution")
plt.show()

# ==========================================================
# 5. HISTOGRAM
# ==========================================================

fig, ax = plt.subplots(figsize=(14,8))

sns.histplot(
    df["Price"],
    bins=15,
    kde=True,
    color=AMBER,
    ax=ax
)

style_axis(
    ax,
    "Price Range",
    "Orders",
    "Price Distribution"
)

plt.tight_layout()
plt.show()

# ==========================================================
# 6. SCATTER
# ==========================================================

fig, ax = plt.subplots(figsize=(14,8))

sns.scatterplot(
    data=df,
    x="Price",
    y="Revenue",
    hue="Rating",
    size="Quantity",
    palette="viridis",
    ax=ax
)

style_axis(
    ax,
    "Price (₹)",
    "Revenue (₹)",
    "Price vs Revenue"
)

plt.tight_layout()
plt.show()

# ==========================================================
# 7. BOXPLOT
# ==========================================================

fig, ax = plt.subplots(figsize=(14,8))

sns.boxplot(
    data=df,
    x="ProductCategory",
    y="Revenue",
    palette="Set2",
    ax=ax
)

style_axis(
    ax,
    "Product Category",
    "Revenue",
    "Revenue Spread"
)

plt.tight_layout()
plt.show()

# ==========================================================
# 8. HEATMAP
# ==========================================================

cols = [
    c for c in
    ["Price","Quantity","Revenue","Rating","DeliveryDays"]
    if c in df.columns
]

fig, ax = plt.subplots(figsize=(10,8))

sns.heatmap(
    df[cols].corr(),
    annot=True,
    cmap="mako",
    linewidths=1
)

plt.title("Correlation Heatmap")
plt.show()

# ==========================================================
# 9. RADAR CHART
# ==========================================================

if "Rating" in df.columns:

    rating = (
        df.groupby("ProductCategory")["Rating"]
        .mean()
    )

    labels = rating.index.tolist()

    values = rating.values.tolist()
    values += values[:1]

    angles = np.linspace(
        0,
        2*np.pi,
        len(labels),
        endpoint=False
    ).tolist()

    angles += angles[:1]

    fig = plt.figure(figsize=(9,9))

    ax = plt.subplot(
        111,
        polar=True
    )

    ax.plot(
        angles,
        values,
        color=BLUE,
        linewidth=3
    )

    ax.fill(
        angles,
        values,
        color=BLUE,
        alpha=0.3
    )

    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(labels)

    plt.title("Average Rating by Category")
    plt.show()

# ==========================================================
# 10. LINE CHART
# ==========================================================

if "MonthName" in df.columns:

    monthly = (
        df.groupby("MonthName")["Revenue"]
        .sum()
    )

    fig, ax = plt.subplots(figsize=(14,8))

    ax.plot(
        monthly.index,
        monthly.values,
        marker="o",
        linewidth=3,
        color=BLUE
    )

    style_axis(
        ax,
        "Month",
        "Revenue",
        "Monthly Revenue Trend"
    )

    plt.tight_layout()
    plt.show()

# ==========================================================
# 11. BUBBLE CHART
# ==========================================================

fig, ax = plt.subplots(figsize=(14,8))

bubble = ax.scatter(
    df["Price"],
    df["Rating"],
    s=df["Quantity"]*100,
    c=df["Revenue"],
    cmap="plasma",
    alpha=0.7
)

style_axis(
    ax,
    "Price",
    "Rating",
    "Price vs Rating Bubble Chart"
)

cbar = plt.colorbar(bubble)
cbar.set_label("Revenue")

plt.tight_layout()
plt.show()


fig, ax = plt.subplots(figsize=(14,8))

funnel = (
    df["OrderStatus"]
    .value_counts()
    .sort_values()
)

ax.barh(
    funnel.index,
    funnel.values,
    color=PURPLE
)

style_axis(
    ax,
    "Orders",
    "Order Status",
    "Order Status Funnel"
)

plt.tight_layout()
plt.show()

print("\\nDashboard Generated Successfully")