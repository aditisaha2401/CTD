# File: split_fasta_by_species.py

import os
from Bio import SeqIO

# Input FASTA file
input_fasta = "domain_sequence_renamed_active.fasta"
# Output folder
output_folder = "species_fastas_new"

# Create output folder if it doesn’t exist
os.makedirs(output_folder, exist_ok=True)

# Dictionary to group sequences by species/common name
species_records = {}

# Parse the FASTA file
for record in SeqIO.parse(input_fasta, "fasta"):
    header = record.id.strip()

    # Extract species/common name: everything before the last '('
    # Example: "Common tick (A0A090X8Q0)" → "Common tick"
    if "(" in header:
        species_name = header.rsplit("(", 1)[0].strip()
    else:
        species_name = header.strip()

    # Create a filesystem-safe version of species name
    safe_species_name = species_name.replace(" ", "_")

    # Group by species
    if safe_species_name not in species_records:
        species_records[safe_species_name] = []
    species_records[safe_species_name].append(record)

# Write grouped FASTA files
for species, records in species_records.items():
    output_path = os.path.join(output_folder, f"{species}.fasta")
    SeqIO.write(records, output_path, "fasta")
    print(f"✅ Saved {len(records)} sequence(s) to {output_path}")
