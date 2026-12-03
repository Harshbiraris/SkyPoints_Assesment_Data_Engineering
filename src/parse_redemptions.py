
import json
from pathlib import Path
from datetime import datetime

from src.db_connection import get_connection


def parse_redemptions():

    # Read JSON input
    project_dir = Path(__file__).resolve().parent.parent
    json_file = project_dir / "data" / "redemption_feed.json"

    with open(json_file, "r", encoding="utf-8") as file:
        data = json.load(file)

    # Flatten redemption transactions
    member_id = data["member_id"]
    feed_date = datetime.strptime(
        data["feed_date"], "%Y%m%d"
    ).date()

    records = []

    for redemption in data["redemptions"]:
        records.append((
            redemption["txn_id"],
            member_id,
            feed_date,
            datetime.strptime(
                redemption["txn_date"], "%Y%m%d"
            ).date(),
            redemption["partner"],
            redemption["miles_redeemed"],
            redemption["status"]
        ))

    # Insert into PostgreSQL
    conn = get_connection()

    if conn is None:
        raise Exception("Database connection failed")

    try:
        cursor = conn.cursor()

        query = """
            INSERT INTO redemption_transactions
            (txn_id, member_id, feed_date, txn_date,
             partner, miles_redeemed, status)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
            ON CONFLICT (txn_id) DO UPDATE SET
                member_id = EXCLUDED.member_id,
                feed_date = EXCLUDED.feed_date,
                txn_date = EXCLUDED.txn_date,
                partner = EXCLUDED.partner,
                miles_redeemed = EXCLUDED.miles_redeemed,
                status = EXCLUDED.status;
        """

        cursor.executemany(query, records)
        conn.commit()

        print("Redemption data loaded successfully!")
        print(f"Records processed: {len(records)}")

    except Exception:
        conn.rollback()
        raise

    finally:
        cursor.close()
        conn.close()


if __name__ == "__main__":
    parse_redemptions()
scripts = [
    "extract.py",
    "transform.py",
    "staging.py",
    "validate.py",
    "load_data.py",
    "parse_redemptions.py"
]