<<<<<<< HEAD

# SkyPoints Data Engineering Project

## Project Overview
This project implements an ETL pipeline for the SkyPoints airline loyalty program.

The pipeline processes member profile data and redemption transaction feeds, validates records, transforms data, and loads country-specific member tables into PostgreSQL.

## Technologies Used
- Python
- PostgreSQL
- SQL
- Pandas
- Pytest
- JSON

## Key Features
1. Extract member data from source files.
2. Transform and clean member records.
3. Calculate derived member attributes.
4. Identify stale members.
5. Apply latest-record-wins logic.
6. Load country-specific member tables.
7. Parse JSON redemption transactions.
8. Perform data quality validations.
9. Integrate Python with PostgreSQL.

## Project Structure
Update this section to match the actual folder structure.

## Execution

Install dependencies:

pip install -r requirements.txt

Run the ETL pipeline:

python main.py

Run tests:

python -m pytest -v

## Database
PostgreSQL is used to store landing, staging, country-specific and redemption transaction data.

## Testing
Automated tests are implemented using Pytest.

## Author
Harshavardhan Biraris
=======
# SkyPoints_Assesment_Data_Engineering
Python and PostgreSQL based ETL pipeline for airline loyalty member data.
>>>>>>> 6c5ee07070e7133eb3514b4b983344c7309b9150
