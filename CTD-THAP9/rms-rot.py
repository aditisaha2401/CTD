import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# =====================================================
# INPUT FILE
# =====================================================

rms_file = "THAP9_CTD_Mustang.rms_rot"

# =====================================================
# PARSE RMSD MATRIX
# =====================================================

rows = []

with open(rms_file) as f:

    capture = False

    for line in f:

        if "RMSD matrix" in line:
            capture = True
            continue

        if not capture:
            continue

        if "|" not in line:
            continue

        _, values = line.split("|", 1)

        row = []

        for x in values.split():

            if x == "---":
                row.append(0.0)

            else:
                try:
                    row.append(float(x))
                except:
                    pass

        rows.append(row)

# =====================================================
# CREATE DATAFRAME
# =====================================================

n = len(rows)

labels = [str(i+1) for i in range(n)]

df = pd.DataFrame(
    rows,
    index=labels,
    columns=labels
)

# =====================================================
# SAVE CSV
# =====================================================

df.to_csv("CTD_RMSD_matrix.csv")

print("Saved: CTD_RMSD_matrix.csv")

# =====================================================
# HEATMAP
# =====================================================

plt.figure(figsize=(12,10))


sns.heatmap(
    df,
    cmap="viridis",
    square=True,
    xticklabels=df.columns,
    yticklabels=df.index,
    cbar_kws={"label": "RMSD (Å)"}
)

plt.xticks(rotation=90, fontsize=6)
plt.yticks(fontsize=6)

plt.title("MUSTANG CTD Pairwise RMSD Heatmap")

plt.tight_layout()

plt.savefig(
    "CTD_RMSD_heatmap.png",
    dpi=600,
    bbox_inches="tight"
)

plt.show()

print("Saved: CTD_RMSD_heatmap.png")