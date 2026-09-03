# File: fetch_uniprot_metadata.py

import requests
import json
import time

# Input and output file names
input_file = "accession_ids.txt"
output_file = "uniprot_metadata.json"

# UniProt API base URL
uniprot_api = "https://rest.uniprot.org/uniprotkb/{}.json"

# Read accession IDs
with open(input_file, "r") as f:
    accession_ids = [line.strip() for line in f if line.strip()]

# Container for all metadata
metadata_list = []

# Fetch metadata for each accession
for acc in accession_ids:
    try:
        url = uniprot_api.format(acc)
        response = requests.get(url)

        if response.status_code == 200:
            metadata_list.append(response.json())
        else:
            print(f"Failed to fetch {acc}: {response.status_code}")
        
        # Be polite with the API
        time.sleep(0.3)
        
    except Exception as e:
        print(f"Error fetching {acc}: {e}")

# Write all metadata to a single JSON file
with open(output_file, "w") as f:
    json.dump(metadata_list, f, indent=2)

print(f"Fetched metadata for {len(metadata_list)} accessions. Saved to '{output_file}'")
