import json

# Load metadata from JSON
with open('filtered_output-new.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Build a lookup dictionary: {Accession_ID: (Common_Name, Scientific_Name, Tax_ID)}
lookup = {}
for entry in data:
    acc_id = entry.get('primaryAccession', 'N/A')
    organism = entry.get('organism', {})
    common_name = organism.get('commonName', 'Unknown')
    scientific_name = organism.get('scientificName', 'Unknown')
    tax_id = organism.get('taxonId', 'N/A')
    lookup[acc_id] = (common_name, scientific_name, tax_id)

# Read the old .txt file and write a new one with updated formatting
with open('accession_id_table.txt', 'r', encoding='utf-8') as infile, open('formatted_output.txt', 'w', encoding='utf-8') as outfile:
    # Skip header in original file
    infile.readline()

    # Write new header
    outfile.write("Accession_ID\tName\tTax_ID\n")

    for line in infile:
        acc_id = line.strip().split('\t')[0]
        if acc_id in lookup:
            common_name, scientific_name, tax_id = lookup[acc_id]
            name = f"{common_name} ({scientific_name})"
            outfile.write(f"{acc_id}\t{name}\t{tax_id}\n")
        else:
            # Handle missing metadata
            outfile.write(f"{acc_id}\tUnknown (Unknown)\tN/A\n")

print("Formatted output written to 'formatted_output.txt'")
