import json

# Load JSON data
with open("filtered_output-new.json", "r") as infile:
    data = json.load(infile)

# All accession IDs from JSON
all_ids = [entry.get("primaryAccession") for entry in data]

# Accession IDs with valid sequences
fasta_ids = [
    entry.get("primaryAccession")
    for entry in data
    if entry.get("sequence", {}).get("value")
]

# Find missing ones
missing_ids = set(all_ids) - set(fasta_ids)

# Save missing IDs
with open("missing_accession_ids.txt", "w") as outfile:
    outfile.write("\n".join(missing_ids))

print(f"Missing {len(missing_ids)} entries without sequences.")
