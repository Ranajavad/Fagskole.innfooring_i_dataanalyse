
import sqlite3
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent

DB_PATH = PROJECT_DIR / "database" / "fagskole_dataanalyse.db"

print("Kontrollerer databasen...\n")

if not DB_PATH.exists():
    print(f"Fant ikke databasen: {DB_PATH}")

else:
    print("Database:", DB_PATH)
    print("Filstorrelse:", DB_PATH.stat().st_size, "bytes")

    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type = 'table'
    """)

    tables = cursor.fetchall()
    print("\nTabeller:", tables)

    for table in tables:
        table_name = table[0]

        cursor.execute(f'SELECT COUNT(*) FROM "{table_name}"')
        row_count = cursor.fetchone()[0]

        print(f"Antall rader i {table_name}: {row_count}")

    connection.close()

print("\nKontroll ferdig.")
