import requests
import os
import time
import csv
from xml.etree import ElementTree as ET

# Function to fetch taxonomic data from NCBI API
def fetch_taxonomy_data(tax_id, retry_attempts=3):
    # Check if tax_id is valid
    if not tax_id.isdigit():
        print(f"Invalid Tax ID: {tax_id}")
        return "Not Found", "Not Found", "Not Found", "Not Found", "Not Found", "Not Found"
    
    url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&id={tax_id}&retmode=xml"
    
    for attempt in range(retry_attempts):
        try:
            # Send request to NCBI API
            response = requests.get(url)
            response.raise_for_status()  # Raise error for bad HTTP responses
            xml_data = response.text
            
            # Parse the XML response to extract taxonomic details
            kingdom = extract_taxonomic_info(xml_data, "kingdom")
            phylum = extract_taxonomic_info(xml_data, "phylum")
            class_rank = extract_taxonomic_info(xml_data, "class")
            order = extract_taxonomic_info(xml_data, "order")
            family = extract_taxonomic_info(xml_data, "family")
            genus = extract_taxonomic_info(xml_data, "genus")

            # Return the extracted data
            return kingdom, phylum, class_rank, order, family, genus

        except requests.exceptions.RequestException as e:
            print(f"Error fetching data for Tax ID {tax_id}: {e}")
            time.sleep(2)  # Wait before retrying

    # If the retry limit is reached, return "Not Found"
    print(f"Failed to fetch data for Tax ID {tax_id} after {retry_attempts} attempts.")
    return "Not Found", "Not Found", "Not Found", "Not Found", "Not Found", "Not Found"

# Function to extract specific taxonomic rank from XML
def extract_taxonomic_info(xml_data, rank_name):
    try:
        root = ET.fromstring(xml_data)
        for taxon in root.iter("Taxon"):
            rank = taxon.find("Rank")
            if rank is not None and rank.text.lower() == rank_name.lower():
                scientific_name = taxon.find("ScientificName")
                if scientific_name is not None:
                    return scientific_name.text.strip()
        return "Not Found"
    except Exception as e:
        print(f"Error parsing XML for {rank_name}: {e}")
        return "Not Found"

# Main function to process files and create output
def main():
    tax_ids_file = "formatted_output_accession_table.txt"
    lengths_file = "lengths_of_all.txt"

    # Load Tax IDs and lengths into dictionaries
    tax_id_map = {}
    length_map = {}

    with open(tax_ids_file, "r") as tax_file:
        for line in tax_file:
            parts = line.strip().split("\t")
            if len(parts) == 3:
                accession_id, full_name, tax_id = parts
                tax_id_map[accession_id] = tax_id

    with open(lengths_file, "r") as lengths_file:
        for line in lengths_file:
            parts = line.strip().split("\t")
            if len(parts) == 3:
                accession_id, full_name, length = parts
                length_map[accession_id] = length

    # Prepare output files for each taxonomic rank
    output_files = {
        "Kingdom": open("resolved_Kingdom.txt", "w"),
        "Phylum": open("resolved_Phylum.txt", "w"),
        "Class": open("resolved_Class.txt", "w"),
        "Order": open("resolved_Order.txt", "w"),
        "Family": open("resolved_Family.txt", "w"),
        "Genus": open("resolved_Genus.txt", "w"),
    }

    # Write headers to output files
    for rank, file in output_files.items():
        file.write("Accession_ID\tExtracted_Info\tLength\n")

    # Process each Tax ID and fetch taxonomy details
    for accession_id, tax_id in tax_id_map.items():
        length = length_map.get(accession_id, "Not Found")
        print(f"Fetching data for Tax ID: {tax_id}")

        kingdom, phylum, class_rank, order, family, genus = fetch_taxonomy_data(tax_id)

        # Write to respective files
        output_files["Kingdom"].write(f"{accession_id}\t{kingdom}\t{length}\n")
        output_files["Phylum"].write(f"{accession_id}\t{phylum}\t{length}\n")
        output_files["Class"].write(f"{accession_id}\t{class_rank}\t{length}\n")
        output_files["Order"].write(f"{accession_id}\t{order}\t{length}\n")
        output_files["Family"].write(f"{accession_id}\t{family}\t{length}\n")
        output_files["Genus"].write(f"{accession_id}\t{genus}\t{length}\n")

    # Close all output files
    for file in output_files.values():
        file.close()

if __name__ == "__main__":
    main()