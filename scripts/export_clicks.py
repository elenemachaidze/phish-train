#!/usr/bin/env python3
import csv
from app.db import init_db, get_conn

OUTPUT = "clicks_export.csv"

def main():
    init_db()
    conn = get_conn()
    rows = conn.execute(
        """
        SELECT u.label, c.clicked_at, c.ip, c.user_agent
        FROM clicks c
        JOIN users u ON u.id = c.user_id
        ORDER BY c.clicked_at DESC
        """
    ).fetchall()
    conn.close()

    with open(OUTPUT, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["label", "clicked_at", "ip", "user_agent"])
        for r in rows:
            writer.writerow([r["label"], r["clicked_at"], r["ip"], r["user_agent"]])

    print(f"Wrote {OUTPUT} ({len(rows)} rows)")

if __name__ == "__main__":
    main()
