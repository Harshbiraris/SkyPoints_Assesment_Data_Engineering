
import pandas as pd
from db_connection import get_connection

# Read validated CSV
file_path = "data/processed/validated_members.csv"
df = pd.read_csv(file_path)
# Convert date columns into proper date values
date_columns = ["Enrollment_Date", "Flight_Date", "DOB"]

for col in date_columns:
    df[col] = pd.to_datetime(
        df[col], errors="coerce"
    ).dt.date

# Replace missing values (NaN/NaT) with None
df = df.astype(object).where(pd.notna(df), None)
# Connect to PostgreSQL
conn = get_connection()

if conn:
    cursor = conn.cursor()

    insert_query = """
        INSERT INTO stg_member (
            member_id,
            member_name,
            enrollment_date,
            flight_date,
            tier_code,
            dob,
            country,
            member_type
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    """

    for _, row in df.iterrows():
        cursor.execute(insert_query, (
            int(row["Member_ID"]),
            row["Member_Name"],
            row["Enrollment_Date"],
            row["Flight_Date"],
            row["Tier_Code"],
            row["DOB"],
            row["Country"],
            row["Member_Type"]
        ))

    conn.commit()

    print("Data loaded successfully!")
    print("Records loaded:", len(df))

    cursor.close()
    conn.close()
