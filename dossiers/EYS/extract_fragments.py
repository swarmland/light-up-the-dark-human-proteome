"""Extract EYS reference-sequence metadata from a slice of the AlphaFold v6 tar."""

import gzip
import json
import sys
import tarfile

fragments = []
with tarfile.open(sys.argv[1], "r:") as archive:
    for member in archive:
        if member.name.startswith("AF-Q5T1H1-") and member.name.endswith(".cif.gz"):
            with gzip.open(archive.extractfile(member), "rt") as stream:
                fields = {}
                for line in stream:
                    if line.startswith("_ma_target_ref_db_details."):
                        key, value = line.rstrip().split(maxsplit=1)
                        fields[key.split(".")[1]] = value
            fragments.append({
                "file": member.name,
                "accession": fields["db_accession"],
                "crc64": fields["seq_db_sequence_checksum"],
                "start": int(fields["seq_db_align_begin"]),
                "end": int(fields["seq_db_align_end"]),
            })
print(json.dumps(sorted(fragments, key=lambda row: row["start"]), indent=2))
