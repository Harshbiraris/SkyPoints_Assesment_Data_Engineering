
import pandas as pd
import pytest
from pathlib import Path

from src import validate


def test_validate_members(monkeypatch, tmp_path):

    # Create temporary folders
    processed_folder = tmp_path / "processed"
    rejected_folder = tmp_path / "rejected"

    processed_folder.mkdir()
    rejected_folder.mkdir()

    # Create test dates
    today = pd.Timestamp.today().normalize()
    future_date = (today + pd.Timedelta(days=30)).strftime("%Y-%m-%d")

    # Prepare sample test data
    test_data = pd.DataFrame([
        {
            "Member_ID": 101,
            "Member_Name": "Alex",
            "DOB": "1995-05-10",
            "Enrollment_Date": "2022-01-01",
            "Flight_Date": "2022-02-01",
            "Tier_Code": "PLT",
            "Country": "USA",
            "Member_Type": "I"
        },
        {
            "Member_ID": 102,
            "Member_Name": "Alex",
            "DOB": "1990-06-15",
            "Enrollment_Date": "2022-01-01",
            "Flight_Date": "2022-02-01",
            "Tier_Code": "SLV",
            "Country": "IND",
            "Member_Type": "I"
        },
        {
            "Member_ID": None,
            "Member_Name": "John",
            "DOB": "1990-01-01",
            "Enrollment_Date": "2022-01-01",
            "Flight_Date": "2022-02-01",
            "Tier_Code": "GLD",
            "Country": "USA",
            "Member_Type": "C"
        },
        {
            "Member_ID": 104,
            "Member_Name": None,
            "DOB": "1990-01-01",
            "Enrollment_Date": "2022-01-01",
            "Flight_Date": "2022-02-01",
            "Tier_Code": "GLD",
            "Country": "USA",
            "Member_Type": "C"
        },
        {
            "Member_ID": 105,
            "Member_Name": "Sam",
            "DOB": "1990-01-01",
            "Enrollment_Date": None,
            "Flight_Date": "2022-02-01",
            "Tier_Code": "PLT",
            "Country": "USA",
            "Member_Type": "I"
        },
        {
            "Member_ID": 106,
            "Member_Name": "Mike",
            "DOB": "1990-01-01",
            "Enrollment_Date": future_date,
            "Flight_Date": future_date,
            "Tier_Code": "SLV",
            "Country": "IND",
            "Member_Type": "I"
        },
        {
            "Member_ID": 107,
            "Member_Name": "Rahul",
            "DOB": future_date,
            "Enrollment_Date": "2022-01-01",
            "Flight_Date": "2022-02-01",
            "Tier_Code": "GLD",
            "Country": "IND",
            "Member_Type": "C"
        },
        {
            "Member_ID": 108,
            "Member_Name": "Cristina",
            "DOB": "1990-01-01",
            "Enrollment_Date": "2022-05-01",
            "Flight_Date": "2022-04-01",
            "Tier_Code": "SLV",
            "Country": "AU",
            "Member_Type": "I"
        }
    ])

    # Save temporary input CSV
    input_file = processed_folder / "staging_members.csv"
    test_data.to_csv(input_file, index=False)

    # Redirect validation paths to temporary folders
    monkeypatch.setattr(validate, "INPUT_FILE", input_file)
    monkeypatch.setattr(validate, "OUTPUT_FOLDER", processed_folder)
    monkeypatch.setattr(validate, "REJECTED_FOLDER", rejected_folder)

    # Execute validation
    validate.validate_members()

    # Read generated output files
    valid_df = pd.read_csv(
        processed_folder / "validated_members.csv"
    )

    rejected_df = pd.read_csv(
        rejected_folder / "rejected_members.csv"
    )

    report_df = pd.read_csv(
        processed_folder / "validation_report.csv"
    )

    # Verify record counts
    assert len(test_data) == 8
    assert len(valid_df) == 2
    assert len(rejected_df) == 6

    # Verify rejected records contain errors
    assert rejected_df["Validation_Errors"].ne("").all()

    # Verify valid records contain no errors
    assert valid_df["Validation_Errors"].astype("string").fillna("").eq("").all()

    print("\nValidation Report:")
    print(report_df)

    print("\nStatus Counts:")
    print(report_df["Status"].value_counts(dropna=False))
    # Verify validation report
    assert (report_df["Status"] == "PASS").sum() == 1
    assert (report_df["Status"] == "FAIL").sum() == 6

    # Verify duplicate names are not rejected
    assert valid_df["Member_Name"].duplicated().sum() == 1

    print("All validation tests passed!")
