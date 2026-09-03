centroid_file = "unique_centroids.txt"
input_fasta   = "Final_sorted_sequences_Copy.fasta"
output_fasta  = "centroid_sequences.fasta"

# --------------------------------------------------
# STEP 1 — LOAD CENTROID NAMES
# --------------------------------------------------
centroids = set()

with open(centroid_file) as f:
    for line in f:
        name = line.strip()
        if name:
            centroids.add(name)

print("Centroids to extract:", len(centroids))


# --------------------------------------------------
# STEP 2 — PARSE FASTA AND EXTRACT MATCHES
# --------------------------------------------------
written = 0
missing = set(centroids)

with open(input_fasta) as f, open(output_fasta, "w") as out:
    header = None
    seq_lines = []

    for line in f:
        line = line.rstrip()

        if line.startswith(">"):
            # save previous entry if it matches
            if header:
                if header in centroids:
                    out.write(">" + header + "\n")
                    for i in range(0, len("".join(seq_lines)), 60):
                        out.write("".join(seq_lines)[i:i+60] + "\n")
                    written += 1
                    missing.discard(header)

            # start new sequence
            header = line[1:]  # remove ">"
            seq_lines = []
        else:
            seq_lines.append(line)

    # save last sequence
    if header and header in centroids:
        out.write(">" + header + "\n")
        seq = "".join(seq_lines)
        for i in range(0, len(seq), 60):
            out.write(seq[i:i+60] + "\n")
        written += 1
        missing.discard(header)

print("Sequences written:", written)
print("Centroids not found:", len(missing))

# optional debug list
with open("missing_centroids.txt", "w") as m:
    for x in sorted(missing):
        m.write(x + "\n")

print("Output FASTA created:", output_fasta)
