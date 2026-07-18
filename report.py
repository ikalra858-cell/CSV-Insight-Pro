import os


def generate_report(df):
    """
    Generates a text report containing dataset analysis.
    """

    os.makedirs("reports", exist_ok=True)

    report_path = os.path.join("reports", "analysis_report.txt")

    with open(report_path, "w", encoding="utf-8") as file:

        file.write("=" * 50 + "\n")
        file.write("CSV INSIGHT PRO - ANALYSIS REPORT\n")
        file.write("=" * 50 + "\n\n")

        file.write(f"Rows: {df.shape[0]}\n")
        file.write(f"Columns: {df.shape[1]}\n\n")

        file.write("COLUMN NAMES\n")
        file.write("-" * 50 + "\n")

        for column in df.columns:
            file.write(f"{column}\n")

        file.write("\nDATA TYPES\n")
        file.write("-" * 50 + "\n")

        for column, dtype in df.dtypes.items():
            file.write(f"{column:<25} {dtype}\n")

        file.write("\nMISSING VALUES\n")
        file.write("-" * 50 + "\n")

        missing = df.isnull().sum()
        missing = missing[missing > 0]

        if missing.empty:
            file.write("No missing values found.\n")
        else:
            file.write(missing.sort_values(ascending=False).to_string())

        file.write("\n\nDUPLICATE ROWS\n")
        file.write("-" * 50 + "\n")

        file.write(f"{df.duplicated().sum()}\n")

        file.write("\nSTATISTICAL SUMMARY\n")
        file.write("-" * 50 + "\n")

        file.write(df.describe().round(2).to_string())

    print("\n📄 Report saved successfully!")
    print(f"Location: {report_path}")