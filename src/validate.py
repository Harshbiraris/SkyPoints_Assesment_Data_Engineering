
import pandas as pd
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = (
    PROJECT_DIR / "data" / "processed" / "staging_members.csv"
)

OUTPUT_FOLDER = PROJECT_DIR / "data" / "processed"

REJECTED_FOLDER = PROJECT_DIR / "data" / "rejected"

REJECTED_FOLDER.mkdir(parents=True, exist_ok=True)


def validate_members():

    print("\n========== DATA VALIDATION STARTED ==========\n")

    df = pd.read_csv(INPUT_FILE)

    # Normalize mandatory text fields
    for column in ["Member_ID", "Member_Name"]:
        df[column] = df[column].astype("string").str.strip()

    # Parse date columns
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

    today = pd.Timestamp.today().normalize()

    errors = [[] for _ in range(len(df))]

    report = []

    def add_check(name, failed_count):
        report.append({
            "Validation": name,
            "Failed_Records": failed_count,
            "Status": "PASS" if failed_count == 0 else "FAIL"
        })

    # 1. Mandatory Member ID
    missing_id = (
        df["Member_ID"].isna() |
        df["Member_ID"].eq("")
    )

    add_check("Mandatory Member_ID", int(missing_id.sum()))

    for i in df.index[missing_id]:
        errors[i].append("Missing Member_ID")

    # 2. Mandatory Member Name
    missing_name = (
        df["Member_Name"].isna() |
        df["Member_Name"].eq("")
    )

    add_check("Mandatory Member_Name", int(missing_name.sum()))

    for i in df.index[missing_name]:
        errors[i].append("Missing Member_Name")

    # 3. Mandatory Enrollment Date
    missing_enrollment = df["Enrollment_Date"].isna()

    add_check(
        "Mandatory Enrollment_Date",
        int(missing_enrollment.sum())
    )

    for i in df.index[missing_enrollment]:
        errors[i].append("Missing or invalid Enrollment_Date")

    
    # 4. Duplicate Member IDs within the same country

    duplicate_ids = (
    df["Member_ID"].notna()
    & df["Country"].notna()
    & df.duplicated(
        subset=["Member_ID", "Country"],
        keep=False
    )
)
    add_check(
    "Unique Member_ID within Country",
    int(duplicate_ids.sum())
)

    for i in df.index[duplicate_ids]:
     errors[i].append("Duplicate Member_ID within Country")

    # 5. Future enrollment dates
    future_enrollment = (
        df["Enrollment_Date"].notna() &
        (df["Enrollment_Date"] > today)
    )

    add_check(
        "Enrollment Date Not In Future",
        int(future_enrollment.sum())
    )

    for i in df.index[future_enrollment]:
        errors[i].append("Future Enrollment_Date")

    # 6. Future DOB
    future_dob = (
        df["DOB"].notna() &
        (df["DOB"] > today)
    )

    add_check(
        "DOB Not In Future",
        int(future_dob.sum())
    )

    for i in df.index[future_dob]:
        errors[i].append("Future DOB")

    # 7. Flight date should not precede enrollment
    invalid_flight = (
        df["Flight_Date"].notna() &
        df["Enrollment_Date"].notna() &
        (df["Flight_Date"] < df["Enrollment_Date"])
    )

    add_check(
        "Flight Date After Enrollment",
        int(invalid_flight.sum())
    )

    for i in df.index[invalid_flight]:
        errors[i].append("Flight_Date before Enrollment_Date")

    # Build validation results
    df["Validation_Errors"] = [
        "; ".join(row_errors) if row_errors else ""
        for row_errors in errors
    ]

    rejected = df[df["Validation_Errors"] != ""].copy()

    valid = df[df["Validation_Errors"] == ""].copy()

    # Save outputs
    rejected_file = REJECTED_FOLDER / "rejected_members.csv"

    valid_file = OUTPUT_FOLDER / "validated_members.csv"

    report_file = OUTPUT_FOLDER / "validation_report.csv"

    rejected.to_csv(rejected_file, index=False)

    valid.to_csv(valid_file, index=False)

    pd.DataFrame(report).to_csv(report_file, index=False)

    # Display results
    print(pd.DataFrame(report).to_string(index=False))

    print("\nTotal records:", len(df))
    print("Valid records:", len(valid))
    print("Rejected records:", len(rejected))

    print("\nValidated output:", valid_file)
    print("Rejected output:", rejected_file)
    print("Validation report:", report_file)

    print("\n========== DATA VALIDATION COMPLETED ==========")


if __name__ == "__main__":
    validate_members()
