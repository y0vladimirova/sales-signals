"""Rebuild the compact inputs from the two versioned source ZIP files."""

import argparse
from pathlib import Path
from zipfile import ZipFile

import pandas as pd

ROOT = Path(__file__).resolve().parent
POSTING_FIELDS = ["job_id", "company_id", "company_name", "title", "original_listed_time"]


def prepare(posts_zip, onet_zip):
    with ZipFile(posts_zip) as archive, archive.open("postings.csv") as handle:
        postings = pd.read_csv(handle, usecols=POSTING_FIELDS, dtype={"company_id": "Int64"})
    date = pd.to_datetime(postings.pop("original_listed_time"), unit="ms", utc=True)
    postings["posted_date"] = date.dt.strftime("%Y-%m-%d")
    april = postings["posted_date"].between("2024-04-01", "2024-04-21")
    postings.loc[april].to_csv(
        ROOT / "data/postings_apr_2024.csv.gz", index=False,
        compression={"method": "gzip", "mtime": 0},
    )

    with ZipFile(onet_zip) as archive:
        with archive.open("db_28_3_text/Alternate Titles.txt") as handle:
            aliases = pd.read_csv(handle, sep="\t", usecols=["O*NET-SOC Code", "Alternate Title"])
        with archive.open("db_28_3_text/Occupation Data.txt") as handle:
            occupations = pd.read_csv(handle, sep="\t", usecols=["O*NET-SOC Code", "Title"])
    aliases = aliases.merge(occupations, on="O*NET-SOC Code", validate="many_to_one")
    aliases.to_csv(
        ROOT / "data/onet_titles_28_3.csv.gz", index=False,
        compression={"method": "gzip", "mtime": 0},
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("posts_zip", type=Path)
    parser.add_argument("onet_zip", type=Path)
    args = parser.parse_args()
    prepare(args.posts_zip, args.onet_zip)
