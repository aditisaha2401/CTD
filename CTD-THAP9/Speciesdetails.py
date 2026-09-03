import requests
import time
from xml.etree import ElementTree as ET

# Function to fetch taxonomic data from NCBI API
def fetch_taxonomy_data(tax_id, retry_attempts=3):
    if not tax_id.isdigit():
        print(f"Invalid Tax ID: {tax_id}")
        return ["Not Found"] * 6
    
    url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&id={tax_id}&retmode=xml"
    
    for attempt in range(retry_attempts):
        try:
            response = requests.get(url)
            response.raise_for_status()
            xml_data = response.text
            
            # Extract required ranks
            ranks = []
            for rank_name in ["kingdom", "phylum", "class", "order", "family", "genus"]:
                ranks.append(extract_taxonomic_info(xml_data, rank_name))
            return ranks

        except requests.exceptions.RequestException as e:
            print(f"Error fetching data for Tax ID {tax_id}: {e}")
            time.sleep(2)
    
    print(f"Failed to fetch data for Tax ID {tax_id} after {retry_attempts} attempts.")
    return ["Not Found"] * 6

# Function to extract specific rank from XML
def extract_taxonomic_info(xml_data, rank_name):
    try:
        root = ET.fromstring(xml_data)
        for taxon in root.iter("Taxon"):
            rank = taxon.find("Rank")
            if rank is not None and rank.text.lower() == rank_name.lower():
                name = taxon.find("ScientificName")
                if name is not None:
                    return name.text.strip()
        return "Not Found"
    except Exception as e:
        print(f"Error parsing XML for {rank_name}: {e}")
        return "Not Found"

# Main function
def main():
    input_file = "formatted_output_accession_table.txt"   # format: Accession_ID \t Name \t Taxid
    
    # Prepare output files
    output_files = {
        "Kingdom": open("resolved_Kingdom.txt", "w"),
        "Phylum": open("resolved_Phylum.txt", "w"),
        "Class": open("resolved_Class.txt", "w"),
        "Order": open("resolved_Order.txt", "w"),
        "Family": open("resolved_Family.txt", "w"),
        "Genus": open("resolved_Genus.txt", "w"),
    }
    
    # Write headers
    for rank, f in output_files.items():
        f.write("Accession_ID\tExtracted_Info\n")
    
    # Process each line
    with open(input_file, "r") as infile:
        for line in infile:
            parts = line.strip().split("\t")
            if len(parts) < 3:
                continue
            accession_id, name, tax_id = parts[0], parts[1], parts[2]
            print(f"Fetching taxonomy for {accession_id} ({name}), TaxID: {tax_id}")
            
            kingdom, phylum, class_rank, order, family, genus = fetch_taxonomy_data(tax_id)
            
            output_files["Kingdom"].write(f"{accession_id}\t{kingdom}\n")
            output_files["Phylum"].write(f"{accession_id}\t{phylum}\n")
            output_files["Class"].write(f"{accession_id}\t{class_rank}\n")
            output_files["Order"].write(f"{accession_id}\t{order}\n")
            output_files["Family"].write(f"{accession_id}\t{family}\n")
            output_files["Genus"].write(f"{accession_id}\t{genus}\n")
    
    # Close files
    for f in output_files.values():
        f.close()

if __name__ == "__main__":
    main()