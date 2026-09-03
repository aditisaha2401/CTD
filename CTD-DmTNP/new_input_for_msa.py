import re

# -------- FILE PATHS --------
txt_file = "protein_name_with_organism_name - formsa.txt"
fasta_file = "combined_sorted_by_taxonomy_for_msa.fasta"

output_fasta = "new_input_for_msa.fasta"
missing_file = "missing_accessions.txt"
found_file = "found_accessions.txt"

# -------- CLEAN FUNCTION --------
def clean_acc(acc):
    acc = acc.strip()
    acc = acc.split('.')[0]   # remove version
    acc = acc.split('-')[0]   # remove isoform
    return acc

# -------- STEP 1: LOAD ACCESSIONS FROM TXT --------
accessions = set()

with open(txt_file, "r") as f:
    next(f)  # skip header
    for line in f:
        # remove empty columns caused by extra tabs
        parts = [p.strip() for p in line.strip().split("\t") if p.strip()]
       
        if len(parts) >= 2:
            acc = clean_acc(parts[1])
            accessions.add(acc)

print(f"\nTotal accessions loaded from TXT: {len(accessions)}")

# -------- STEP 2: FILTER FASTA --------
found_accessions = set()

with open(fasta_file, "r") as fin, open(output_fasta, "w") as fout:
    write_seq = False

    for line in fin:
        if line.startswith(">"):
            # extract accession from (ACC)
            match = re.search(r'\(([^)]+)\)', line)

            if match:
                acc = clean_acc(match.group(1))

                if acc in accessions:
                    write_seq = True
                    fout.write(line)
                    found_accessions.add(acc)
                else:
                    write_seq = False
            else:
                write_seq = False
        else:
            if write_seq:
                fout.write(line)

# -------- STEP 3: ANALYSIS --------
missing = accessions - found_accessions

# -------- WRITE OUTPUT FILES --------
with open(missing_file, "w") as f:
    for acc in sorted(missing):
        f.write(acc + "\n")

with open(found_file, "w") as f:
    for acc in sorted(found_accessions):
        f.write(acc + "\n")

# -------- STEP 4: REPORT --------
print("\n--- SUMMARY ---")
print(f"Sequences written to FASTA: {len(found_accessions)}")
print(f"Accessions missing from FASTA: {len(missing)}")

# show a few missing ones
if missing:
    print("\n⚠️ Possible missing/incorrect accessions:")
    for acc in list(missing)[:10]:
        print("  ", acc)

# -------- STEP 5: FLAG SUSPICIOUS IDS --------
print("\n--- Checking for suspicious accession formats ---")
for acc in accessions:
    if not re.match(r'^[A-Z0-9]+$', acc):
        print("⚠️ Suspicious accession:", acc)

# -------- FINAL MESSAGE --------
print("\nFiles generated:")
print("✔ Filtered FASTA:", output_fasta)
print("✔ Missing accessions:", missing_file)
print("✔ Found accessions:", found_file)

print("\nDone 🚀")