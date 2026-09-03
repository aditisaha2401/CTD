import json

# Path to your input JSON file
input_file = 'filtered_output-new.json'

# Path to your output TXT file
output_file = 'accession_id_table.txt'

# Load the JSON data
with open(input_file, 'r', encoding='utf-8') as f:
    data = json.load(f)

# Open the output TXT file for writing
with open(output_file, 'w', encoding='utf-8') as f:
    # Write header
    f.write("Accession_ID\tName\tTax_ID\n")

    # Loop through each entry in the JSON list
    for entry in data:
        accession = entry.get('primaryAccession', 'N/A')
        name = entry.get('uniProtkbId', 'N/A')
        tax_id = entry.get('organism', {}).get('taxonId', 'N/A')

        # Write a line with tab-separated values
        f.write(f"{accession}\t{name}\t{tax_id}\n")

print(f"Metadata successfully written to {output_file}")