import os
import matplotlib.pyplot as plt
import seaborn as sns


def missing_value_chart(df):
    """
    Creates a bar chart of missing values.
    """

    missing = df.isnull().sum()
    missing = missing[missing > 0]
    
    print("\nMissing Values for Chart:")
    print(missing)

    if missing.empty:
        print("📊 No missing values found. Missing value chart was not generated.")
        return

    os.makedirs("charts", exist_ok=True)

    plt.figure(figsize=(14,7))
    missing.sort_values(ascending=False).plot(
       kind="bar",
       color="tomato"
    )

    plt.title("Missing Values")
    plt.xlabel("Columns")
    plt.ylabel("Count")

    plt.tight_layout()

    plt.savefig("charts/missing_values.png")
    plt.close()

    print("✅ Missing value chart saved.")


def correlation_heatmap(df):

    numeric_df = df.select_dtypes(include="number")

    if numeric_df.shape[1] < 2:
        return

    import os

    os.makedirs("charts", exist_ok=True)

    plt.figure(figsize=(16,12))

    sns.heatmap(
        numeric_df.corr(),
        cmap="coolwarm",
        square=True
    )

    plt.title("Correlation Heatmap")

    plt.tight_layout()

    plt.savefig("charts/correlation_heatmap.png")
    plt.close()

    print("✅ Correlation heatmap saved.")