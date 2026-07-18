import os

from analyzer import (
    load_dataset,
    dataset_info,
    missing_values,
    duplicate_rows,
    statistical_summary
)

from report import generate_report

from visualization import (
    missing_value_chart,
    correlation_heatmap
)


def choose_dataset():

    folder = "sample_data"

    files = [f for f in os.listdir(folder) if f.endswith(".csv")]

    if not files:
        print("No CSV files found!")
        return None

    print("\nAvailable Datasets\n")

    for i, file in enumerate(files, start=1):
        print(f"{i}. {file}")

    choice = int(input("\nChoose dataset number: "))

    return os.path.join(folder, files[choice - 1])


def main():

    print("=" * 55)
    print("           CSV INSIGHT PRO")
    print("=" * 55)

    file_path = choose_dataset()

    if file_path is None:
        return

    df = load_dataset(file_path)

    if df is None:
        return

    print("\n✅ Dataset Loaded Successfully!")

    dataset_info(df)
    missing_values(df)
    duplicate_rows(df)
    statistical_summary(df)

    generate_report(df)

    missing_value_chart(df)
    correlation_heatmap(df)

    print("\n" + "=" * 55)
    print("✅ Analysis Completed Successfully!")
    print("📄 Report saved inside reports/")
    print("📊 Charts saved inside charts/")
    print("=" * 55)


if __name__ == "__main__":
    main()