import json
import re

# -------- FILE PATHS --------
msa_file = "msaafter5thcleaning.fasta"   # your MSA file
json_file = "uniprot_metadata.json"      # your JSON file
output_file = "protein_name_with_organism_name.txt"

# -------- STEP 1: PARSE JSON --------
# Build dictionary: accession -> protein name
accession_to_protein = {}

with open(json_file, "r") as jf:
    data = json.load(jf)

for entry in data:
    accession = entry.get("primaryAccession", "")

    # Try to get protein name safely
    protein_name = "NA"

    try:
        protein_name = entry["proteinDescription"]["recommendedName"]["fullName"]["value"]
    except KeyError:
        pass  # keep NA if not found

    accession_to_protein[accession] = protein_name


# -------- STEP 2: PARSE MSA --------
results = []

with open(msa_file, "r") as mf:
    for line in mf:
        if line.startswith(">"):
            # Example header:
            # >Clytia_hemisphaerica(A0A7M5UXG4)

            match = re.match(r'^>(.+)\((.+)\)', line.strip())

            if match:
                organism = match.group(1)
                accession = match.group(2)

                protein_name = accession_to_protein.get(accession, "Not Found")

                results.append((organism, accession, protein_name))


# -------- STEP 3: WRITE OUTPUT --------
with open(output_file, "w") as out:
    out.write("Organism\tAccession\tProtein_Name\n")

    for organism, accession, protein_name in results:
        out.write(f"{organism}\t{accession}\t{protein_name}\n")

print("Done! Output written to:", output_file)