import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns

# ===== LOAD YOUR DATA =====
df = pd.read_csv("lengths_with_class.txt", sep="\t")

# ===== AGGREGATE BY CLASS =====
stats = df.groupby("Class")["Length"].agg(
    Average="mean",
    Min="min",
    Max="max",
    Count="count"
).reset_index()

# ===== SORT CLASSES (optional) =====
stats = stats.sort_values("Average", ascending=False).reset_index(drop=True)

# ===== PLOT SETUP =====
sns.set_theme(style="white")
fig, ax = plt.subplots(figsize=(12, 7))  # slightly taller figure

x_pos = np.arange(len(stats))
bar_width = 0.6

# ===== PLOT BARS =====
bars = ax.bar(
    x_pos,
    stats["Average"],
    width=bar_width,
    color=sns.color_palette("magma", len(stats)),
    edgecolor="black"
)

# ===== EXTRA SPACE ABOVE LABELS =====
max_avg = max(stats["Average"])

# Add extra vertical room above tallest annotation
ax.set_ylim(0, max_avg * 1.45)

# ===== ADD TEXT LABELS =====
for i, row in stats.iterrows():
    ax.text(
        i,
        row["Average"] + max_avg * 0.02,
        f"Avg: {row['Average']:.1f}",
        ha="center",
        va="bottom",
        fontsize=10,
        fontweight='bold'
    )

    ax.text(
        i,
        row["Average"] + max_avg * 0.07,
        f"Max: {int(row['Max'])}",
        ha="center",
        va="bottom",
        fontsize=10
    )

    ax.text(
        i,
        row["Average"] + max_avg * 0.12,
        f"Min: {int(row['Min'])}",
        ha="center",
        va="bottom",
        fontsize=10
    )

# ===== X-AXIS LABELS WITH COUNTS =====
x_labels = [
    f"{cls} ({cnt})"
    for cls, cnt in zip(stats["Class"], stats["Count"])
]

ax.set_xticks(x_pos)
ax.set_xticklabels(
    x_labels,
    rotation=45,
    ha="right",
    fontsize=9
)

# ===== AXIS LABELS & TITLE =====
ax.set_ylabel("Average Sequence Length", fontsize=12)
ax.set_xlabel("Class", fontsize=12)

# Increased spacing between title and graph
ax.set_title(
    "Average Length of DmTNP CTDs by Class",
    fontsize=14,
    fontweight='bold',
    pad=6  # <-- increase spacing here
)

sns.despine()

# More top margin
plt.subplots_adjust(top=0.88)

plt.tight_layout()

# ===== SAVE FIGURE =====
plt.savefig(
    "average_sequence_length_per_class_no_grid.png",
    dpi=1200,
    bbox_inches='tight'
)
plt.savefig("average_sequence_length_per_class_no_grid.pdf")
plt.savefig("average_sequence_length_per_class_no_grid.svg")

plt.show()