
import requests
from pathlib import Path

# Finn prosjektmappen
PROJECT_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = PROJECT_DIR / "data" / "ssb_api_raw"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# SSB-tabellene
TABLE_IDS = ["14448", "05307", "07692"]

BASE_URL = "https://data.ssb.no/api/v0/no/table/"


def download_ssb_data(table_id):

    url = BASE_URL + table_id + "/"

    print(f"\nHenter data fra SSB-tabell {table_id}...")

    # Hent metadata
    metadata_response = requests.get(url, timeout=30)
    metadata_response.raise_for_status()

    metadata = metadata_response.json()

    # Bygg API-spørringen
    query = []

    for variable in metadata["variables"]:

        query.append({
            "code": variable["code"],
            "selection": {
                "filter": "item",
                "values": variable["values"]
            }
        })

    # Send POST direkte til tabelladressen
    response = requests.post(
        url,
        json={
            "query": query,
            "response": {"format": "csv2"}
        },
        timeout=60
    )

    if response.status_code != 200:
        print("Feil fra SSB API:")
        print(response.text)
        response.raise_for_status()

    # Lagre CSV-filen
    file_path = OUTPUT_DIR / f"ssb_{table_id}.csv"

    file_path.write_bytes(response.content)

    print(f"Data lagret: {file_path}")
    print(f"Filstorrelse: {file_path.stat().st_size} bytes")


def main():

    print("STARTER SSB API-INNHENTING")
    print("=" * 40)

    for table_id in TABLE_IDS:
        download_ssb_data(table_id)

    print("\nALLE SSB-TABELLENE ER HENTET!")


if __name__ == "__main__":
    main()
