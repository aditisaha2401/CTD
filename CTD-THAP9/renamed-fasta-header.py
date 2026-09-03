# File: rename_fasta_headers.py

from Bio import SeqIO

# Input file names
fasta_file = "domain_sequences.fasta"
accession_table_file = "formatted_output_accession_table.txt"
output_fasta = "domain_sequence_renamed.fasta"

# Step 1: Parse the accession table
accession_dict = {}

with open(accession_table_file, "r") as table:
    next(table)  # Skip header line
    for line in table:
        parts = line.strip().split("\t")
        if len(parts) < 2:
            continue

        accession_id = parts[0].strip()
        name_field = parts[1].strip()

        # Split the name field into common name and scientific name
        if "(" in name_field and ")" in name_field:
            common_name = name_field.split("(")[0].strip()
            scientific_name = name_field.split("(")[1].replace(")", "").strip()
        else:
            common_name = name_field
            scientific_name = ""

        accession_dict[accession_id] = (common_name, scientific_name)

# Step 2: Read FASTA and replace headers
records = []
for record in SeqIO.parse(fasta_file, "fasta"):
    acc_id = record.id
    if acc_id in accession_dict:
        common_name, scientific_name = accession_dict[acc_id]
        # Use scientific name if common name is "Unknown"
        if common_name.lower() == "unknown":
            new_header = f"{scientific_name} ({acc_id})"
        else:
            new_header = f"{common_name} ({acc_id})"
        record.id = new_header
        record.description = ""  # Remove any extra description
    else:
        print(f"Warning: {acc_id} not found in table. Keeping original header.")
    records.append(record)

# Step 3: Write to new FASTA
SeqIO.write(records, output_fasta, "fasta")

print(f"✅ Headers replaced and saved to {output_fasta}")
