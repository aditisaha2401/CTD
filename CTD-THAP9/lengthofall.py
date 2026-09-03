# ---------- STEP 1: READ CLASS FILE ----------
accession_to_class = {}

with open("resolved_Class.txt", "r") as class_file:
    next(class_file)  # Skip header

    for line in class_file:
        line = line.strip()

        if not line:
            continue

        parts = line.split("\t")

        if len(parts) >= 2:
            accession = parts[0].strip()
            tax_class = parts[1].strip()

            accession_to_class[accession] = tax_class


# ---------- STEP 2: PARSE FASTA ----------
with open("new_input_for_msa.fasta", "r") as fasta_file, \
     open("lengths_with_class.txt", "w") as output_file:

    # Write header
    output_file.write("Organism\tAccession_ID\tClass\tLength\n")

    organism = ""
    accession_id = ""
    sequence = ""

    for line in fasta_file:
        line = line.strip()

        if line.startswith(">"):

            # Save previous entry
            if organism and accession_id and sequence:

                length = len(sequence)

                tax_class = accession_to_class.get(
                    accession_id,
                    "Not_Found"
                )

                output_file.write(
                    f"{organism}\t{accession_id}\t"
                    f"{tax_class}\t{length}\n"
                )

            # Parse FASTA header
            header = line[1:]

            if "(" in header and ")" in header:
                organism = header.split("(")[0]
                accession_id = header.split("(")[1].replace(")", "")
            else:
                organism = header
                accession_id = "Unknown"

            sequence = ""

        else:
            sequence += line

    # Save last entry
    if organism and accession_id and sequence:

        length = len(sequence)

        tax_class = accession_to_class.get(
            accession_id,
            "Not_Found"
        )

        output_file.write(
            f"{organism}\t{accession_id}\t"
            f"{tax_class}\t{length}\n"
        )

print("File lengths_with_class.txt created successfully.")
