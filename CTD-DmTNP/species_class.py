import re
import pandas as pd
from Bio import SeqIO

# Input files
fasta_file = "msaaftersequenceremoval.fasta"
class_file = "resolved_Class.txt"
output_excel = "species_class.xlsx"

# -----------------------------------
# Read accession → class mapping
# -----------------------------------
acc_to_class = {}

with open(class_file) as f:
    for line in f:
        line = line.strip()
        if not line:
            continue

        # Skip headers
        if line.startswith("Accession_ID"):
            continue

        parts = line.split("\t")
        if len(parts) != 2:
            continue

        accession, class_name = parts

        if class_name == "Not Found":
            continue

        acc_to_class[accession] = class_name

# -----------------------------------
# Parse FASTA and extract accession
# -----------------------------------
rows = []

for record in SeqIO.parse(fasta_file, "fasta"):
    header = record.description

    # Extract species and accession from:
    # African_annual_killifish(A0A1A8BX73)
    match = re.match(r"(.+?)\(([^)]+)\)", header)
    if not match:
        continue

    species = match.group(1)
    accession = match.group(2)

    # Required output format
    formatted_species = f"{species}_{accession}_"

    class_name = acc_to_class.get(accession, "NA")

    rows.append([formatted_species, class_name])

# -----------------------------------
# Write Excel
# -----------------------------------
df = pd.DataFrame(rows, columns=["Species", "Class"])
df.to_excel(output_excel, index=False)

print("Excel file created:", output_excel)
