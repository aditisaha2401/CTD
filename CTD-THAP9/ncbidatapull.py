import os
import csv
import requests
import time

# Input file
input_file = 'formatted_output_accession_table.txt'
output_dir = 'taxonomy_html'

# Create directory for HTML files
os.makedirs(output_dir, exist_ok=True)

# Read Tax_IDs and fetch individual HTML pages
with open(input_file, 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f, delimiter='\t')
    for row in reader:
        tax_id = row['Tax_ID']
        acc_id = row['Accession_ID']
        name = row['Name']

        url = f"https://www.ncbi.nlm.nih.gov/Taxonomy/Browser/wwwtax.cgi?id={tax_id}"
        output_file = os.path.join(output_dir, f"{tax_id}.html")

        if not os.path.exists(output_file):  # Avoid re-downloading
            try:
                print(f"Fetching TaxID {tax_id}...")
                response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
                response.raise_for_status()

                with open(output_file, 'w', encoding='utf-8') as out:
                    out.write(response.text)

                time.sleep(0.5)  # Be kind to NCBI servers

            except Exception as e:
                print(f"Failed to fetch TaxID {tax_id}: {e}")
        else:
            print(f"Already saved: {tax_id}")
