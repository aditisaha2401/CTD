import json
input_file = "TNP_uniprot_metadata.json"
output_file = "converted_uniprot_metadata.json"

with open(input_file, 'r') as f:
    data = json.load(f)

#convert dictionary of dictionary to list of dictionary
new_data = [
    data[ID] for ID in data.keys()
]

with open(output_file, 'w') as f:
    json.dump(new_data, f, indent=2)

print(f"Data converted")