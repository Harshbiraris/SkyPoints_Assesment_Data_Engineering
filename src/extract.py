
import pandas as pd
from pathlib import Path

# Get the project root directory
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Define the raw data folder
RAW_FOLDER = PROJECT_DIR / "data" / "raw"

# List of source Excel files
FILES = ["AUS.xlsx", "IND.xlsx", "USA.xlsx"]


def extract_excel_files():

    print("\n========== SKYPOINTS DATA EXTRACTION ==========\n")

    for file in FILES:

        file_path = RAW_FOLDER / file

        print(f"\nProcessing file: {file}")

        if not file_path.exists():
            print(f"ERROR: File not found: {file}")
            continue

        # Read Excel file
        df = pd.read_excel(file_path)

        print("\nNumber of rows:", df.shape[0])
        print("Number of columns:", df.shape[1])

        print("\nColumn names:")
        print(df.columns.tolist())

        print("\nFirst 5 records:")
        print(df.head())

        print("\nMissing values:")
        print(df.isnull().sum())

        print("\n----------------------------------------")

    print("\nExtraction completed!")


if __name__ == "__main__":
    extract_excel_files()
