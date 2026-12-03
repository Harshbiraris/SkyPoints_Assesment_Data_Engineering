
import pandas as pd
from pathlib import Path

# Project directory
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Input and output locations
INPUT_FILE = PROJECT_DIR / "data" / "processed" / "all_members.csv"
OUTPUT_FILE = PROJECT_DIR / "data" / "processed" / "staging_members.csv"


def calculate_age(dob, today):

    if pd.isna(dob):
        return pd.NA

    age = today.year - dob.year

    # Check whether birthday has occurred this year
    if (today.month, today.day) < (dob.month, dob.day):
        age -= 1

    return age


def create_staging_table():

    print("\n========== STAGING PROCESS STARTED ==========\n")

    # Read combined data
    df = pd.read_csv(INPUT_FILE)

    # Convert date columns
    date_columns = [
        "DOB",
        "Enrollment_Date",
        "Flight_Date"
    ]

    for column in date_columns:
        df[column] = pd.to_datetime(
            df[column],
            errors="coerce"
        )

    # Capture processing date once for consistent calculations
    today = pd.Timestamp.today().normalize()

    # Calculate Age
    df["Age"] = df["DOB"].apply(
        lambda dob: calculate_age(dob, today)
    ).astype("Int64")

    # Calculate days since last flight
    days_since_flight = (
        today - df["Flight_Date"]
    ).dt.days

    # Stale if last flight was more than 90 days ago
    df["Stale_Member"] = days_since_flight.gt(90).astype("boolean")

    # Missing flight dates should have an unknown stale status
    df.loc[
        df["Flight_Date"].isna(),
        "Stale_Member"
    ] = pd.NA

    # Add processing date for audit purposes
    df["Processing_Date"] = today

    # Save staging data
    df.to_csv(OUTPUT_FILE, index=False)

    print("Total staging records:", len(df))

    print("\nStaging data:")
    print(df.to_string(index=False))

    print("\nAge calculation completed.")

    print("\nStale member counts:")
    print(df["Stale_Member"].value_counts(dropna=False))

    print("\nStaging output saved to:")
    print(OUTPUT_FILE)

    print("\n========== STAGING PROCESS COMPLETED ==========")


if __name__ == "__main__":
    create_staging_table()
