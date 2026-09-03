import re
from collections import defaultdict

# ===== FILE PATH =====
fasta_file = "new_input_for_msa.fasta"
output_file = "duplicate_accession_report.txt"

# ===== STORE ACCESSION -> ENTRIES =====
accession_sequences = defaultdict(list)

header = ""
sequence = ""

# ===== READ FASTA =====
with open(fasta_file, "r") as f:
    for line in f:
        line = line.strip()

        if line.startswith(">"):

            # Save previous entry
            if header:
                # Extract accession inside parentheses
                match = re.search(r'\(([^)]+)\)', header)

                if match:
                    accession = match.group(1)
                else:
                    accession = "UNKNOWN"

                accession_sequences[accession].append(
                    (header, sequence)
                )

            header = line[1:]  # remove >
            sequence = ""

        else:
            sequence += line

    # Save last entry
    if header:
        match = re.search(r'\(([^)]+)\)', header)

        if match:
            accession = match.group(1)
        else:
            accession = "UNKNOWN"

        accession_sequences[accession].append(
            (header, sequence)
        )

# ===== CHECK DUPLICATES =====
duplicate_found = False

with open(output_file, "w") as out:

    for accession, entries in accession_sequences.items():

        # Only duplicated accession IDs
        if len(entries) > 1:
            duplicate_found = True

            out.write(f"Duplicate Accession ID: {accession}\n")
            out.write(f"Number of entries: {len(entries)}\n")

            # Extract sequences
            sequences = [seq for _, seq in entries]

            # Compare sequences
            if len(set(sequences)) == 1:
                status = "MATCH"
            else:
                status = "DO NOT MATCH"

            out.write(f"Sequence Status: {status}\n\n")

            # Write all entries
            for i, (hdr, seq) in enumerate(entries, 1):
                out.write(f"Entry {i}: >{hdr}\n")
                out.write(f"Length: {len(seq)} aa\n")
                out.write(f"Sequence:\n{seq}\n\n")

            out.write("=" * 70 + "\n\n")

# ===== FINAL MESSAGE =====
if duplicate_found:
    print(f"Duplicate accession IDs found!")
    print(f"Report saved to: {output_file}")
else:
    print("No duplicate accession IDs found.")