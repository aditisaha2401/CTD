#!/usr/bin/env python3
import os
import re
import requests
import json
import time


############################################
# EDIT THIS → your FASTA filename
FASTA_INPUT = "domain_sequence_renamed.fasta"
############################################


def parse_fasta(file):
    """Yield (header, sequence)."""
    with open(file) as f:
        header = None
        seq = []
        for line in f:
            line = line.rstrip()
            if line.startswith(">"):
                if header:
                    yield header, "".join(seq)
                header = line
                seq = []
            else:
                seq.append(line)
        if header:
            yield header, "".join(seq)


def extract_accession(header):
    """Get accession inside parentheses."""
    m = re.search(r"\(([^)]+)\)", header)
    return m.group(1) if m else None


def query_uniprot(acc):
    """
    Query UniProtKB and return:
    - ("active", jsondata)
    - ("inactive", jsondata)
    - ("error", None)
    """
    url = f"https://rest.uniprot.org/uniprotkb/{acc}.json"
    try:
        r = requests.get(url)
    except:
        return "error", None

    # Active entries → return type is full UniProt metadata
    if r.status_code == 200:
        data = r.json()
        # Active entries do NOT contain "entryType": "Inactive"
        if data.get("entryType") == "Inactive":
            return "inactive", data
        else:
            return "active", data

    # Inactive entries return a JSON with entryType=Inactive
    if r.status_code == 404:
        try:
            data = r.json()
            if data.get("entryType") == "Inactive":
                return "inactive", data
        except:
            pass
        return "error", None

    return "error", None


def main():
    fasta = FASTA_INPUT
    base = os.path.splitext(fasta)[0]

    out_kept = f"{base}_active.fasta"
    out_removed = f"{base}_removed.fasta"
    log_file = f"{base}_removed_log.txt"

    removed_entries = []
    kept_count = 0
    removed_count = 0

    print(f"\nInput: {fasta}")
    print(f"Active →   {out_kept}")
    print(f"Removed →  {out_removed}")
    print(f"Log file → {log_file}\n")

    with open(out_kept, "w") as ok, open(out_removed, "w") as orf:

        for header, seq in parse_fasta(fasta):
            acc = extract_accession(header)
            if not acc:
                print(f"[WARN] No accession in header: {header}")
                # treat unknown as removed
                orf.write(f"{header}\n{seq}\n")
                removed_entries.append((header, "Could not extract accession"))
                removed_count += 1
                continue

            print(f"Checking {acc} ... ", end="")
            status, data = query_uniprot(acc)

            if status == "active":
                print("ACTIVE")
                ok.write(f"{header}\n{seq}\n")
                kept_count += 1

            elif status == "inactive":
                print("REMOVED")
                orf.write(f"{header}\n{seq}\n")

                # extract metadata
                reason_type = data.get("inactiveReason", {}).get("inactiveReasonType", "UNKNOWN")
                reason_detail = data.get("inactiveReason", {}).get("deletedReason", "UNKNOWN")
                uniparc_id = data.get("extraAttributes", {}).get("uniParcId", "N/A")

                removed_entries.append(
                    (header, acc, reason_type, reason_detail, uniparc_id)
                )
                removed_count += 1

            else:
                print("ERROR / UNKNOWN → Removing")
                orf.write(f"{header}\n{seq}\n")
                removed_entries.append((header, acc, "Error", "Query failed", "N/A"))
                removed_count += 1

            time.sleep(0.2)

    # Write log file
    with open(log_file, "w") as log:
        log.write("Entries removed from UniProtKB:\n\n")
        for entry in removed_entries:
            log.write(
                f"Header: {entry[0]}\n"
                f"Accession: {entry[1] if len(entry)>1 else 'UNKNOWN'}\n"
                f"Inactive Reason: {entry[2] if len(entry)>2 else ''}\n"
                f"Detail: {entry[3] if len(entry)>3 else ''}\n"
                f"UniParc ID: {entry[4] if len(entry)>4 else ''}\n"
                "-------------------------------------------\n"
            )

        log.write(f"\nTotal removed: {removed_count}\n")
        log.write(f"Total kept: {kept_count}\n")

    print("\nDone.\nSummary:")
    print(f"  Active entries kept:   {kept_count}")
    print(f"  Removed entries found: {removed_count}")
    print(f"  Log written to: {log_file}\n")


if __name__ == "__main__":
    main()