from Bio import AlignIO
from Bio.Seq import Seq
from Bio.SeqRecord import SeqRecord

# Load the MSA (FASTA format)
alignment = AlignIO.read("msa-filtered-output.fa", "fasta")

# Define domain range (adjust as needed)
start = 2530  # column 2530
end = 4783    # column 4783

# Process sequences
trimmed_records = []
for record in alignment:
    domain_region = record.seq[start:end]
    # Remove gaps
    ungapped_seq = domain_region.replace("-", "")
    new_record = SeqRecord(Seq(ungapped_seq), id=record.id, description="")
    trimmed_records.append(new_record)

# Write clean sequences to FASTA
with open("domain_sequences.fasta", "w") as output_handle:
    for rec in trimmed_records:
        output_handle.write(f">{rec.id}\n{rec.seq}\n")

print(f"Saved ungapped domain sequences to 'domain_sequences.fasta'")
