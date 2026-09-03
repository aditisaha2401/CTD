import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns

# ==========================
# LOAD DATA
# ==========================
df = pd.read_csv("lengths_with_class.txt", sep="\t")

# ==========================
# CALCULATE STATISTICS
# ==========================
stats = (
    df.groupby("Class")["Length"]
      .agg(
          Mean="mean",
          SD="std",
          Min="min",
          Max="max",
          Count="count"
      )
      .reset_index()
)

# Replace NaN SD (classes with one sequence)
stats["SD"] = stats["SD"].fillna(0)

# Sort by mean length
stats = stats.sort_values("Mean", ascending=False).reset_index(drop=True)

# ==========================
# PLOT SETTINGS
# ==========================
sns.set_theme(style="white")

fig, ax = plt.subplots(figsize=(13,7))

x = np.arange(len(stats))
bar_width = 0.6

# ==========================
# BAR PLOT WITH SD ERROR BARS
# ==========================
bars = ax.bar(
    x,
    stats["Mean"],
    width=bar_width,
    color=sns.color_palette("viridis", len(stats)),
    edgecolor="black",
    linewidth=1,
    yerr=stats["SD"],
    capsize=5,
    ecolor="black",
    error_kw={
        "elinewidth":1.5,
        "capthick":1.5
    },
    zorder=2
)

# ==========================
# INDIVIDUAL DATA POINTS
# ==========================
np.random.seed(42)

for i, cls in enumerate(stats["Class"]):

    values = df[df["Class"] == cls]["Length"].values

    jitter = np.random.uniform(-0.12, 0.12, len(values))

    ax.scatter(
        np.full(len(values), i) + jitter,
        values,
        color="black",
        s=24,
        alpha=0.75,
        zorder=3
    )

# ==========================
# X-AXIS LABELS
# ==========================
labels = [
    f"{cls}\n(n={cnt})"
    for cls, cnt in zip(stats["Class"], stats["Count"])
]

ax.set_xticks(x)
ax.set_xticklabels(
    labels,
    rotation=45,
    ha="right",
    fontsize=9
)

# ==========================
# AXES LABELS
# ==========================
ax.set_ylabel("CTD Length (amino acids)", fontsize=12)
ax.set_xlabel("Class", fontsize=12)

ax.set_title(
    "Average Length of hTHAP9 CTDs Across Different Classes",
    fontsize=13,
    fontweight="bold",
    pad=12
)

# ==========================
# REMOVE TOP & RIGHT SPINES
# ==========================
sns.despine()

# ==========================
# ADD SOME SPACE ABOVE PLOT
# ==========================
ax.set_ylim(0, stats["Max"].max()*1.10)

plt.tight_layout()

# ==========================
# SAVE FIGURES
# ==========================
plt.savefig(
    "Average_CTD_Length_SD.png",
    dpi=1200,
    bbox_inches="tight"
)

plt.savefig(
    "Average_CTD_Length_SD.pdf",
    bbox_inches="tight"
)

plt.savefig(
    "Average_CTD_Length_SD.svg",
    bbox_inches="tight"
)

plt.show()