#!/usr/bin/env python3
import csv
import secrets
import sys
from pathlib import Path

from app.db import init_db, get_conn

USAGE = """Usage:
  python3 scripts/generate_links.py BASE_URL users.csv

CSV format:
  label
  Alice
  Bob

It will print tokenized links to stdout and store tokens in SQLite.
"""

def main():
    if len(sys.argv) != 3:
        print(USAGE)
        raise SystemExit(2)

    base_url = sys.argv[1].rstrip("/")
    csv_path = Path(sys.argv[2])
    if not csv_path.exists():
        raise SystemExit(f"Missing {csv_path}")

    init_db()
    conn = get_conn()

    with csv_path.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        if "label" not in reader.fieldnames:
            raise SystemExit("CSV must include a 'label' column")

        for row in reader:
            label = row["label"].strip()
            if not label:
                continue
            token = secrets.token_urlsafe(18)
            conn.execute("INSERT INTO users (label, token) VALUES (?, ?)", (label, token))
            print(f"{label}, {base_url}/t/{token}")

    conn.commit()
    conn.close()

if __name__ == "__main__":
    main()
