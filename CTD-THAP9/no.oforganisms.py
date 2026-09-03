import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load data
df = pd.read_csv("lengths_with_class.txt", sep="\t")

# Count organisms per class
class_counts = df["Class"].value_counts().sort_values(ascending=False)

# Clean style (NO GRID)
sns.set_theme(style="white")

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.size": 12,
    "axes.titlesize": 14,
    "axes.labelsize": 12
})

# Create figure
plt.figure(figsize=(8, 5))
ax = sns.barplot(
    x=class_counts.index,
    y=class_counts.values,
    palette="viridis",
    edgecolor="black"
)

# Labels
plt.xlabel("Class")
plt.ylabel("Number of Organisms")
plt.title("Distribution of hTHAP9 CTDs Across Classes")

# Add values on bars
for i, value in enumerate(class_counts.values):
    ax.text(i, value + max(class_counts)*0.01,
            str(value),
            ha='center', va='bottom', fontsize=11)

# Remove top/right spines
sns.despine()

# Rotate x labels if needed
plt.xticks(rotation=45, ha="right")

plt.tight_layout()

# Save outputs
plt.savefig("class_distribution.png", dpi=300)
plt.savefig("class_distribution.pdf")
plt.savefig("class_distribution.svg")

plt.show()