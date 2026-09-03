from collections import defaultdict
import re

# ----------------------------
# FILE NAMES
# ----------------------------
fasta_file = "combined_species.fasta"

kingdom_file = "resolved_Kingdom.txt"
phylum_file  = "resolved_Phylum.txt"
class_file   = "resolved_Class.txt"
order_file   = "resolved_Order.txt"

output_fasta = "Final_sorted_sequences.fasta"

# ----------------------------
# TAXONOMIC HIERARCHY ORDER
# (lower number = more basal)
# ----------------------------
hierarchy = {
    # Kingdom / basal groups
    "Gammaproteobacteria": 1,

    # Porifera
    "Haplosclerida": 2,

    # Cnidaria
    "Anthoathecata": 3,
    "Actiniaria": 4,

    # Lophotrochozoa
    "Lingulida": 5,

    # Arthropoda
    "Siphonostomatoida": 6,
    "Geophilomorpha": 7,
    "Ixodida": 8,
    "Araneae": 9,
    "Thysanoptera": 10,
    "Hemiptera": 11,
    "Phasmatodea": 12,
    "Lepidoptera": 13,
    "Coleoptera": 14,
    "Diptera": 15,
    "Hymenoptera": 16,

    # Mollusca
    "Ostreida": 17,

    # Chordata
    "Amphioxiformes": 18,

    # Vertebrata
    "Cichliformes": 19,
}

DEFAULT_RANK = 9999

# ----------------------------
# FUNCTION TO READ TXT FILES
# ----------------------------
def read_mapping(filename):
    mapping = {}
    with open(filename) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("Accession"):
                continue
            parts = re.split(r"\s+", line, maxsplit=1)
            if len(parts) == 2:
                acc, value = parts
                mapping[acc] = value
    return mapping

# ----------------------------
# LOAD TAXONOMIC MAPPINGS
# ----------------------------
kingdom_map = read_mapping(kingdom_file)
phylum_map  = read_mapping(phylum_file)
class_map   = read_mapping(class_file)
order_map   = read_mapping(order_file)

# ----------------------------
# READ FASTA
# ----------------------------
sequences = []
with open(fasta_file) as f:
    header = None
    seq = []
    for line in f:
        line = line.rstrip()
        if line.startswith(">"):
            if header:
                sequences.append((header, "".join(seq)))
            header = line
            seq = []
        else:
            seq.append(line)
    if header:
        sequences.append((header, "".join(seq)))

# ----------------------------
# EXTRACT ACCESSION ID
# ----------------------------
def get_accession(header):
    match = re.search(r"\(([^)]+)\)", header)
    return match.group(1) if match else None

# ----------------------------
# ASSIGN SORT KEYS
# ----------------------------
def sort_key(entry):
    header, _ = entry
    acc = get_accession(header)

    order_name = order_map.get(acc)
    class_name = class_map.get(acc)
    phylum_name = phylum_map.get(acc)
    kingdom_name = kingdom_map.get(acc)

    rank = (
        hierarchy.get(order_name, DEFAULT_RANK),
        hierarchy.get(class_name, DEFAULT_RANK),
        hierarchy.get(phylum_name, DEFAULT_RANK),
        hierarchy.get(kingdom_name, DEFAULT_RANK),
        acc or ""
    )
    return rank

# ----------------------------
# SORT SEQUENCES
# ----------------------------
sorted_sequences = sorted(sequences, key=sort_key)

# ----------------------------
# WRITE OUTPUT FASTA
# ----------------------------
with open(output_fasta, "w") as out:
    for header, seq in sorted_sequences:
        out.write(header + "\n")
        for i in range(0, len(seq), 60):
            out.write(seq[i:i+60] + "\n")

print("FASTA file sorted successfully:", output_fasta)