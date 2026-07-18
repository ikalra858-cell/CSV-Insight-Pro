import pandas as pd


def load_dataset(file_path):
    """
    Loads a CSV file and returns a DataFrame.
    """

    try:
        df = pd.read_csv(file_path)
        return df

    except FileNotFoundError:
        print("\nError: File not found.")

    except pd.errors.EmptyDataError:
        print("\nError: The CSV file is empty.")

    except Exception as e:
        print(f"\nUnexpected Error: {e}")

    return None

def dataset_info(df):
    """
    Displays basic information about the dataset.
    """

    print("\n" + "=" * 50)
    print("DATASET OVERVIEW")
    print("=" * 50)

    print(f"Rows    : {df.shape[0]}")
    print(f"Columns : {df.shape[1]}")

    print("\nColumn Names:")
    for column in df.columns:
        print(f"- {column}")

    print("\nData Types:")
    for column, dtype in df.dtypes.items():
        print(f"{column:<20} : {dtype}")

    memory = df.memory_usage(deep=True).sum() / 1024
    print(f"\nMemory Usage: {memory:.2f} KB")
    
    
def missing_values(df):
    """
    Displays missing values in the dataset.
    """

    missing = df.isnull().sum()

    missing = missing[missing > 0]

    print("\n" + "=" * 50)
    print("MISSING VALUE ANALYSIS")
    print("=" * 50)

    if missing.empty:
        print("No missing values found.")
    else:
        print(missing.sort_values(ascending=False))
        
        
def duplicate_rows(df):
    """
    Displays the number of duplicate rows in the dataset.
    """

    duplicates = df.duplicated().sum()

    print("\n" + "=" * 50)
    print("DUPLICATE ROW ANALYSIS")
    print("=" * 50)

    print(f"Duplicate Rows : {duplicates}")
    
    
def statistical_summary(df):
    """
    Displays statistical summary of numerical columns.
    """

    print("\n" + "=" * 50)
    print("STATISTICAL SUMMARY")
    print("=" * 50)

    print(df.describe().round(2))