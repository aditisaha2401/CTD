from Bio import AlignIO
from Bio.Align import MultipleSeqAlignment
from Bio.SeqRecord import SeqRecord
from Bio.Seq import Seq
import sys

def trim_alignment(input_file, output_file, gap_threshold=0.9):
    # Read the input alignment
    alignment = AlignIO.read(input_file, "fasta")
    n_sequences = len(alignment)
    aln_length = alignment.get_alignment_length()

    # Identify columns to keep (less than threshold % gaps)
    keep_columns = []
    for i in range(aln_length):
        gap_count = sum(1 for record in alignment if record.seq[i] == '-')
        if (gap_count / n_sequences) < gap_threshold:
            keep_columns.append(i)

    # Trim the alignment
    trimmed_records = []
    for record in alignment:
        trimmed_seq = ''.join(record.seq[i] for i in keep_columns)
        trimmed_records.append(SeqRecord(Seq(trimmed_seq), id=record.id, description=""))

    # Write the trimmed alignment
    trimmed_alignment = MultipleSeqAlignment(trimmed_records)
    AlignIO.write(trimmed_alignment, output_file, "fasta")
    print(f"Trimmed alignment written to {output_file}")

if __name__ == "__main__":
    # Example usage
    input_path = "data_for._hmm1.fa"  # replace with your actual file
    output_path = "trimmed_msa.fasta"
    trim_alignment(input_path, output_path, gap_threshold=0.9)
