input_file = "final_clusters.tsv"
output_file = "unique_centroids.txt"

centroids = set()

with open(input_file) as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        
        # split by ANY whitespace (space or tab)
        first_column = line.split()[0]
        centroids.add(first_column)

print("Unique centroids:", len(centroids))

with open(output_file, "w") as out:
    for c in sorted(centroids):
        out.write(c + "\n")

print("Saved to:", output_file)
