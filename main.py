
import subprocess
import sys

def run_script(script_name):
    print(f"\nStarting {script_name}...")

    result = subprocess.run(
        [sys.executable, f"src/{script_name}"],
        capture_output=False
    )

    if result.returncode != 0:
        print(f"ERROR: {script_name} failed!")
        sys.exit(1)

    print(f"Completed: {script_name}")


def main():

    print("================================")
    print(" SKYPOINTS ETL PIPELINE STARTED ")
    print("================================")

    scripts = [
        "extract.py",
        "transform.py",
        "staging.py",
        "validate.py",
        "load_data.py"
    ]

    for script in scripts:
        run_script(script)

    print("\n================================")
    print(" SKYPOINTS ETL PIPELINE COMPLETED ")
    print("================================")


if __name__ == "__main__":
    main()
