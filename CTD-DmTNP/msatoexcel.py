from Bio import SeqIO
import pandas as pd

# Input and output files
fasta_file = "msaaftersequenceremoval.fasta"
excel_file = "msa_excel_dmtnp.xlsx"

records = list(SeqIO.parse(fasta_file, "fasta"))

# Check alignment length consistency
seq_lengths = {len(rec.seq) for rec in records}
if len(seq_lengths) != 1:
    raise ValueError("FASTA file is not a proper MSA (unequal sequence lengths).")

alignment_length = seq_lengths.pop()

# Create column names
columns = ["Seq_ID"] + [f"Pos_{i+1}" for i in range(alignment_length)]

data = []

for rec in records:
    row = [rec.id] + list(str(rec.seq))
    data.append(row)

df = pd.DataFrame(data, columns=columns)

# Write to Excel
df.to_excel(excel_file, index=False)

print(f"Excel file written successfully: {excel_file}")