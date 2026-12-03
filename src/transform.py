
import pandas as pd
from pathlib import Path

# Project directory
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Input and output folders
RAW_FOLDER = PROJECT_DIR / "data" / "raw"
PROCESSED_FOLDER = PROJECT_DIR / "data" / "processed"

# Create output folder if it does not exist
PROCESSED_FOLDER.mkdir(parents=True, exist_ok=True)


def standardize_dates(series, country):
    """
    Convert source date formats into YYYY-MM-DD.
    """

    if country == "USA":

        # USA dates are stored like 6152022 or 12282021
        values = series.astype("string").str.strip()

        values = values.str.replace(r"\.0$", "", regex=True)
        values = values.str.zfill(8)

        return pd.to_datetime(
            values,
            format="%m%d%Y",
            errors="coerce"
        )

    else:

        # Australia and India use ISO-style dates
        return pd.to_datetime(
            series,
            errors="coerce"
        )


def transform_country_file(filename, country):

    file_path = RAW_FOLDER / filename

    print(f"\nTransforming {filename}")

    # Read source Excel file
    df = pd.read_excel(file_path)

    # Standardize column names
    df.columns = df.columns.str.strip()

    # Rename source columns into common names
    column_mapping = {
        "Unique ID": "Member_ID",
        "ID": "Member_ID",
        "Member Name": "Member_Name",
        "Name": "Member_Name",
        "Tier Type": "Tier_Code",
        "Tiercode": "Tier_Code",
        "TierCode": "Tier_Code",
        "Date of Birth": "DOB",
        "EnrollmentDate": "Enrollment_Date",
        "Date of Enrollment": "Enrollment_Date",
        "Date of Flight": "Flight_Date",
        "FlightDate": "Flight_Date",
        "Flight Date": "Flight_Date",
        "Individual or Corporate": "Member_Type"
    }

    df = df.rename(columns=column_mapping)

    # Add country from source filename
    df["Country"] = country

    # Add missing optional columns
    required_columns = [
        "Member_ID",
        "Member_Name",
        "Enrollment_Date",
        "Flight_Date",
        "Tier_Code",
        "DOB",
        "Country",
        "Member_Type"
    ]

    for column in required_columns:

        if column not in df.columns:
            df[column] = pd.NA

    # Convert member ID to string
    df["Member_ID"] = df["Member_ID"].astype("string").str.strip()

    # Standardize dates
    for column in ["Enrollment_Date", "Flight_Date", "DOB"]:

        df[column] = standardize_dates(
            df[column],
            country
        )

    # Keep common columns
    df = df[required_columns]

    # Save transformed data
    output_file = PROCESSED_FOLDER / f"{country.lower()}_cleaned.csv"

    df.to_csv(output_file, index=False)

    print("Records processed:", len(df))
    print("Output saved:", output_file)

    print("\nTransformed data:")
    print(df.to_string(index=False))

    return df


def main():

    countries = {
        "AUS.xlsx": "AU",
        "IND.xlsx": "IND",
        "USA.xlsx": "USA"
    }

    transformed_data = []

    for filename, country in countries.items():

        df = transform_country_file(filename, country)

        transformed_data.append(df)

    # Combine all country datasets
    final_df = pd.concat(
        transformed_data,
        ignore_index=True
    )

    # Save combined staging-ready dataset
    final_output = PROCESSED_FOLDER / "all_members.csv"

    final_df.to_csv(final_output, index=False)

    print("\n====================================")
    print("TRANSFORMATION COMPLETED")
    print("Total records:", len(final_df))
    print("Combined output:", final_output)
    print("====================================")


if __name__ == "__main__":
    main()
