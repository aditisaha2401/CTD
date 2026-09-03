# File: extract_accessions_to_file.py

# Define input and output file names
input_file = "hmmoutputtabdelimit.tsv"
output_file = "accession_ids.txt"

# Use a set to collect unique accession IDs
accession_ids = set()

# Read the input file
with open(input_file, "r") as file:
    next(file)  # Skip header
    for line in file:
        columns = line.strip().split('\t')
        if len(columns) > 1:
            accession_ids.add(columns[1])  # Extract Target Accession (2nd column)

# Write the accession IDs to the output file
with open(output_file, "w") as outfile:
    for acc in sorted(accession_ids):
        outfile.write(acc + "\n")

print(f"Extracted {len(accession_ids)} unique accession IDs to '{output_file}'")
