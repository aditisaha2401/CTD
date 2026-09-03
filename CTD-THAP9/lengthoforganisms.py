# File paths
class_file = "resolved_class.txt"
fasta_file = "combined_sorted_by_taxonomy_for_msa.fasta"
output_file = "lengthof organism.txt"

# Step 1: Load accession ID -> class mapping
class_dict = {}

with open(class_file, "r") as f:
    next(f)  # skip header
    for line in f:
        parts = line.strip().split("\t")
        if len(parts) >= 2:
            acc_id = parts[0].strip()
            organism_class = parts[1].strip()
            class_dict[acc_id] = organism_class

# Step 2: Parse FASTA and write output
with open(fasta_file, "r") as f, open(output_file, "w") as out:
    
    # Write header
    out.write("Organism_Name\tClass\tSequence_Length\n")

    organism_name = ""
    accession_id = ""
    sequence = ""

    for line in f:
        line = line.strip()

        if line.startswith(">"):
            # Save previous entry
            if sequence:
                seq_length = len(sequence)
                org_class = class_dict.get(accession_id, "Not Found")
                out.write(f"{organism_name}\t{org_class}\t{seq_length}\n")

            # Reset sequence
            sequence = ""

            # Parse header
            header = line[1:]
            if "(" in header and ")" in header:
                organism_name = header.split("(")[0]
                accession_id = header.split("(")[1].replace(")", "")
            else:
                organism_name = header
                accession_id = "Unknown"

        else:
            sequence += line

    # Save last entry
    if sequence:
        seq_length = len(sequence)
        org_class = class_dict.get(accession_id, "Not Found")
        out.write(f"{organism_name}\t{org_class}\t{seq_length}\n")

print(f"Output written to {output_file}")