
import sqlite3
from pathlib import Path
import pandas as pd


# Prosjektmapper
PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_DIR / "data" / "ssb_api_raw"
DB_PATH = PROJECT_DIR / "database" / "fagskole_dataanalyse.db"


# Oversett kjønn fra SSB til databasen
GENDER_CODES = {
    "Begge kjønn": "Both sexes",
    "Menn": "Males",
    "Kvinner": "Females"
}


# SSB-indikatorer og navnene vi bruker i databasen
INDICATORS = {
    "14448": {
        "drikker alkohol en gang per uke eller oftere": (
            "Drinks alcohol weekly",
            "Alcohol and other drugs"
        ),
        "drukket seks eller flere alkoholenheter ved en og samme anledning ukentlig": (
            "Drinks six or more alcohol units on one occasion",
            "Alcohol and other drugs"
        ),
        "brukt cannabis siste 12 måneder": (
            "Used cannabis last 12 months",
            "Alcohol and other drugs"
        )
    },
    "05307": {
        "andel dagligrøykere (prosent)": (
            "Daily smokers",
            "Tobacco and snus"
        )
    },
    "07692": {
        "bruker snus daglig (prosent)": (
            "Daily users of snus",
            "Tobacco and snus"
        )
    }
}


def read_ssb_file(table_id):

    file_path = DATA_DIR / f"ssb_{table_id}.csv"

    if not file_path.exists():
        raise FileNotFoundError(f"Fant ikke filen: {file_path}")

    return pd.read_csv(file_path, encoding="cp1252")


def collect_data():

    observations = []

    for table_id, indicators in INDICATORS.items():

        df = read_ssb_file(table_id)

        # Velg kun totalbefolkningen og årene 2024 og 2025
        df = df[
            (df["alder"].astype(str).str.strip() == "I alt")
            & (df["år"].astype(str).isin(["2024", "2025"]))
        ]

        value_column = df.columns[-1]

        for _, row in df.iterrows():

            gender_code = str(row["kjønn"]).strip()

            if gender_code not in GENDER_CODES:
                continue

            gender = GENDER_CODES[gender_code]
            year = int(row["år"])

            statistic = str(row["statistikkvariabel"]).strip().lower()

            for search_text, details in indicators.items():

                if search_text in statistic:

                    indicator_name, category = details

                    percentage = pd.to_numeric(
                        row[value_column],
                        errors="coerce"
                    )

                    if pd.isna(percentage):
                        raise ValueError(
                            f"Mangler verdi for {indicator_name}, "
                            f"{gender}, {year}"
                        )

                    observations.append({
                        "year": year,
                        "gender": gender,
                        "indicator": indicator_name,
                        "category": category,
                        "percentage": float(percentage)
                    })

    return observations


def import_ssb_data():

    print("LESER DATA FRA SSB")
    print("=" * 40)

    observations = collect_data()

    print(f"Antall observasjoner hentet: {len(observations)}")

    # Kontroller at vi har akkurat 30 observasjoner
    if len(observations) != 30:
        raise ValueError(
            f"Forventet 30 observasjoner, men fant "
            f"{len(observations)}. Databasen endres ikke."
        )

    # Kontroller at ingen observasjoner er duplisert
    keys = [
        (item["year"], item["gender"], item["indicator"])
        for item in observations
    ]

    if len(set(keys)) != 30:
        raise ValueError(
            "Fant dupliserte observasjoner. Databasen endres ikke."
        )

    # Kontroller at databasen finnes
    if not DB_PATH.exists():
        raise FileNotFoundError(f"Fant ikke databasen: {DB_PATH}")

    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    updated = 0

    try:

        cursor.execute("SELECT COUNT(*) FROM demographics")
        demographic_count = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM survey_results")
        result_count = cursor.fetchone()[0]

        if demographic_count != 6 or result_count != 30:
            raise ValueError(
                "Databasen har ikke forventet innhold. "
                "Avbryter importen for å beskytte dataene."
            )

        for item in observations:

            cursor.execute("""
                SELECT demographic_id
                FROM demographics
                WHERE year = ? AND gender = ?
            """, (item["year"], item["gender"]))

            demographic = cursor.fetchone()

            if demographic is None:
                raise ValueError(
                    f"Fant ikke demografien: "
                    f"{item['year']} {item['gender']}"
                )

            demographic_id = demographic[0]

            cursor.execute("""
                SELECT result_id
                FROM survey_results
                WHERE demographic_id = ?
                AND indicator = ?
            """, (
                demographic_id,
                item["indicator"]
            ))

            existing = cursor.fetchall()

            if len(existing) != 1:
                raise ValueError(
                    f"Forventet én eksisterende rad for "
                    f"{item['indicator']}, men fant {len(existing)}."
                )

            cursor.execute("""
                UPDATE survey_results
                SET percentage = ?, category = ?
                WHERE result_id = ?
            """, (
                item["percentage"],
                item["category"],
                existing[0][0]
            ))

            updated += 1

        connection.commit()

        print("\nIMPORT FULLFØRT")
        print("=" * 40)
        print(f"Oppdaterte observasjoner: {updated}")
        print("Nye observasjoner: 0")

        cursor.execute("SELECT COUNT(*) FROM survey_results")
        print(f"Totalt antall observasjoner: {cursor.fetchone()[0]}")

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


if __name__ == "__main__":
    import_ssb_data()
