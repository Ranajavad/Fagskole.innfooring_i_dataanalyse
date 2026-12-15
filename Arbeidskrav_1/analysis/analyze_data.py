
import sqlite3
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt


# Finn prosjektmapper og database
PROJECT_DIR = Path(__file__).resolve().parent.parent
DB_PATH = PROJECT_DIR / "database" / "fagskole_dataanalyse.db"

# Lagre analyser og grafer i visualisations-mappen
OUTPUT_DIR = Path(__file__).resolve().parent / "visualisations"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def load_data():

    if not DB_PATH.exists():
        raise FileNotFoundError(f"Fant ikke databasen: {DB_PATH}")

    connection = sqlite3.connect(DB_PATH)

    query = """
        SELECT
            d.year,
            d.gender,
            s.indicator,
            s.category,
            s.percentage
        FROM demographics AS d
        INNER JOIN survey_results AS s
            ON d.demographic_id = s.demographic_id
        ORDER BY d.year, d.gender, s.indicator
    """

    df = pd.read_sql_query(query, connection)
    connection.close()

    return df


def analyze_data(df):

    print("\nDATAANALYSE MED PANDAS")
    print("=" * 50)

    print("\nDe første observasjonene:")
    print(df.head(10))

    print("\nInformasjon om datasettet:")
    print(df.info())

    print("\nBeskrivende statistikk:")
    print(df["percentage"].describe())

    print("\nGjennomsnitt per indikator og år:")
    summary = (
        df.groupby(["indicator", "year"])["percentage"]
        .mean()
        .round(2)
        .unstack()
    )

    print(summary)

    summary.to_csv(
        OUTPUT_DIR / "summary_by_indicator_and_year.csv"
    )

    print("\nGjennomsnitt per kjønn og år:")
    gender_summary = (
        df.groupby(["year", "gender"])["percentage"]
        .mean()
        .round(2)
    )

    print(gender_summary)

    return summary


def create_visualizations(df, summary):

    print("\nLAGER GRAFER")
    print("=" * 50)

    # Graf 1: Gjennomsnitt per indikator og år
    summary.plot(
        kind="bar",
        figsize=(12, 7)
    )

    plt.title("Average percentage by indicator and year")
    plt.xlabel("Indicator")
    plt.ylabel("Percentage (%)")
    plt.xticks(rotation=30, ha="right")
    plt.legend(title="Year")
    plt.tight_layout()

    plt.savefig(
        OUTPUT_DIR / "average_by_indicator.png",
        dpi=300
    )
    plt.close()

    # Graf 2: Utvikling per kjønn for hver indikator
    for indicator in df["indicator"].unique():

        indicator_data = df[df["indicator"] == indicator]

        pivot = indicator_data.pivot(
            index="year",
            columns="gender",
            values="percentage"
        )

        pivot.plot(
            kind="line",
            marker="o",
            figsize=(8, 5)
        )

        plt.title(f"Development over time: {indicator}")
        plt.xlabel("Year")
        plt.ylabel("Percentage (%)")
        plt.xticks([2024, 2025])
        plt.legend(title="Gender")
        plt.grid(True)
        plt.tight_layout()

        filename = (
            indicator.lower()
            .replace(" ", "_")
            .replace("/", "_")
            + ".png"
        )

        plt.savefig(
            OUTPUT_DIR / filename,
            dpi=300
        )
        plt.close()

    print(f"Grafer og analyser er lagret i: {OUTPUT_DIR}")


def main():

    df = load_data()

    print(f"\nAntall observasjoner hentet: {len(df)}")

    summary = analyze_data(df)

    create_visualizations(df, summary)

    print("\nANALYSEN ER FULLFØRT!")


if __name__ == "__main__":
    main()
