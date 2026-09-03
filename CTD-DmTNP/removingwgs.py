import json

def contains_wgs(entry):
    """Recursively check if any value in the entry contains 'WGS' (case-insensitive)."""
    if isinstance(entry, dict):
        return any(contains_wgs(v) for v in entry.values())
    elif isinstance(entry, list):
        return any(contains_wgs(v) for v in entry)
    elif isinstance(entry, str):
        return 'wgs' in entry.lower()
    return False

# Load the JSON data
with open("converted_uniprot_metadata.json", "r") as infile:
    data = json.load(infile)

# Filter out entries that contain WGS
filtered_data = [entry for entry in data if not contains_wgs(entry)]

# Save the filtered data to a new file
with open("filtered_output-new.json", "w") as outfile:
    json.dump(filtered_data, outfile, indent=2)

print(f"Filtered {len(data) - len(filtered_data)} WGS entries. Remaining: {len(filtered_data)}")
