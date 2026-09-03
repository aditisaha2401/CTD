import matplotlib.pyplot as plt
import itertools

# Setup files
input_file = "msa_afterremovingoldids2.result"

# Dictionary to hold data: {protein_id: ([positions], [scores])}
protein_data = {}
protein_count = 0
current_protein = None
last_pos = 999999  # Used to detect when position resets to 1

with open(input_file, "r") as f:
    for line in f:
        line = line.strip()

        # Skip blank lines and headers
        if not line or line.startswith("#") or line.startswith(">"):
            continue

        parts = line.split()

        if len(parts) >= 3:
            try:
                pos = int(parts[0])
                score = float(parts[2])

                # Detect the start of a new protein
                if pos == 1 or pos < last_pos:
                    protein_count += 1
                    current_protein = f"Protein {protein_count}"
                    protein_data[current_protein] = ([], [])

                protein_data[current_protein][0].append(pos)
                protein_data[current_protein][1].append(score)

                last_pos = pos

            except (ValueError, IndexError):
                continue

# ---------------- Plot ----------------
plt.figure(figsize=(14, 8))

# Automatically cycle through colours
colors = itertools.cycle(plt.cm.tab20.colors)

# Plot each protein
for protein_name, (positions, scores) in protein_data.items():
    if positions:
        plt.plot(
            positions,
            scores,
            color=next(colors),
            label=protein_name,
            alpha=0.7,
            linewidth=1
        )

# Disorder threshold
plt.axhline(
    y=0.5,
    color="black",
    linestyle="--",
    linewidth=1.5,
    label="Disorder Threshold"
)

# Labels
plt.xlabel("Amino Acid Position", fontsize=12)
plt.ylabel("IUPred Score", fontsize=12)
plt.title("IUPred Disorder Scores per Protein", fontsize=14)

plt.ylim(0, 1.05)

# Legend at the bottom in multiple rows
plt.legend(
    loc="upper center",
    bbox_to_anchor=(0.5, -0.18),  # Position below the plot
    ncol=10,                      # Change to 8, 10, 12, etc.
    fontsize=7,
    frameon=True,
    columnspacing=1.0,
    handlelength=1.5
)

# Leave room for the legend
plt.subplots_adjust(bottom=0.32)

# Save the figure
plt.savefig(
    "iupred_all_proteins_plot.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print(f"Success! Separated {protein_count} proteins and saved plot as 'iupred_all_proteins_plot.png'")