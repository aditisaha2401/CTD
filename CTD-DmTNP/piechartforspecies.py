import pandas as pd
import matplotlib.pyplot as plt

# ===== Read merged file =====
file = "lengths_with_class.txt"

df = pd.read_csv(file, sep="\t")

# Remove missing classes if present
df = df[df["Class"] != "Not_Found"]

# ===== Count classes =====
class_counts = df["Class"].value_counts()
percentages = class_counts / class_counts.sum() * 100

threshold = 2   # % cutoff for Others

major_classes = class_counts[percentages >= threshold].copy()
minor_classes = class_counts[percentages < threshold].copy()

if len(minor_classes) > 0:
    major_classes["Others"] = minor_classes.sum()

# ===== Create figure with two panels =====
fig, axes = plt.subplots(1, 2, figsize=(16, 8))

# ================= Panel A =================
labels_main = [
    f"{cls} ({count})"
    for cls, count in major_classes.items()
]

wedges1, _, autotexts1 = axes[0].pie(
    major_classes.values,
    autopct='%1.1f%%',
    startangle=90,
    pctdistance=1.15
)

for t in autotexts1:
    t.set_fontsize(8)
    t.set_weight("bold")

axes[0].legend(
    wedges1,
    labels_main,
    title="Classes",
    loc="center left",
    bbox_to_anchor=(1, 0.8)
)

axes[0].set_title("A) Major Classes")

# ================= Panel B =================
if len(minor_classes) > 0:

    labels_minor = [
        f"{cls} ({count})"
        for cls, count in minor_classes.items()
    ]

    wedges2, _, autotexts2 = axes[1].pie(
        minor_classes.values,
        autopct='%1.1f%%',
        startangle=90,
        pctdistance=1.15
    )

    for t in autotexts2:
        t.set_fontsize(8)
        t.set_weight("bold")

    axes[1].legend(
        wedges2,
        labels_minor,
        title="Classes in Others",
        loc="center left",
        bbox_to_anchor=(0.9, 0.8)
    )

    axes[1].set_title("B) Breakdown of Others")

else:
    axes[1].axis("off")

# ===== Save figure =====
plt.tight_layout()
plt.savefig(
    "Figure_Class_Pie_Panel.png",
    dpi=1200,
    bbox_inches='tight'
)

plt.show()

print("Saved as Figure_Class_Pie_Panel.png")