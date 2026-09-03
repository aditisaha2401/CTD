import json

# Load the JSON data
with open("filtered_output-new.json", "r") as infile:
    data = json.load(infile)

# Prepare outputs
fasta_lines = []
accession_ids = []

# Iterate through entries
for entry in data:
    accession = entry.get("primaryAccession")
    sequence = entry.get("sequence", {}).get("value")

    if accession and sequence:
        accession_ids.append(accession)
        fasta_lines.append(f">{accession}\n{sequence}")

# Write FASTA file
with open("output_sequences_filtered.fasta", "w") as fasta_file:
    fasta_file.write("\n".join(fasta_lines))

# Write accession IDs file
with open("accession_ids_filtered.txt", "w") as txt_file:
    txt_file.write("\n".join(accession_ids))

print(f"Written {len(fasta_lines)} FASTA entries and {len(accession_ids)} accession IDs.")
