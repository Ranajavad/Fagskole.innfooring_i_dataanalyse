# Fagskole – Dataanalyse

## Arbeidskrav 1 – Dataanalyse

### Om prosjektet

Dette prosjektet er en del av arbeidskrav 1 i dataanalyse. Formålet er å vise hvordan data kan hentes fra en ekstern datakilde, lagres i en relasjonsdatabase og analyseres ved hjelp av Python, SQL og Pandas.

Datasettet er hentet fra Statistisk sentralbyrå (SSB) og inneholder statistikk om alkohol, cannabis, røyking og snus i Norge.

### Datakilde

Dataene er hentet fra SSB sin statistikk om **Røyk, alkohol og andre rusmidler**.

Prosjektet bruker data for 2024 og 2025, fordelt på kjønn, og inneholder følgende indikatorer:

- Drikker alkohol ukentlig
- Drikker seks eller flere alkoholenheter ved én anledning
- Brukt cannabis de siste 12 månedene
- Dagligrøykere
- Daglige brukere av snus

De opprinnelige CSV-filene fra SSB ligger i mappen `data`.

### Databasestruktur

Databasen er lagret i SQLite og består av to tabeller.

**demographics**

| Kolonne | Datatype | Beskrivelse |
|---|---|---|
| `demographic_id` | INTEGER | Primærnøkkel |
| `year` | INTEGER | År |
| `gender` | VARCHAR(50) | Kjønn |

**survey_results**

| Kolonne | Datatype | Beskrivelse |
|---|---|---|
| `result_id` | INTEGER | Primærnøkkel |
| `demographic_id` | INTEGER | Fremmednøkkel |
| `indicator` | VARCHAR(150) | Statistisk indikator |
| `category` | VARCHAR(100) | Kategori |
| `percentage` | DECIMAL(5,2) | Prosentandel |

Tabellene er koblet sammen gjennom `demographic_id`. Denne kolonnen er primærnøkkel i `demographics` og fremmednøkkel i `survey_results`.

### Python og dataimport

Python brukes til å hente, behandle og importere dataene til databasen.

Prosjektet har blant annet disse filene:

- `check_ssb_api.py` – kontrollerer og henter data fra SSB.
- `import_data.py` – leser CSV-filene og importerer data til SQLite-databasen.
- `check_database.py` – kontrollerer at databasen og tabellene inneholder data.
- `analyze_data.py` – henter data fra databasen og gjennomfører analyser med Pandas.

### SQL

SQL brukes til å opprette tabeller, organisere data og hente informasjon fra databasen.

SQL-koden ligger i mappen `sql`, i filen `arbeidskrav1.sql`.

Prosjektet inneholder blant annet:

- Opprettelse av tabeller
- Primærnøkler og fremmednøkler
- Innlegging av data
- INNER JOIN
- LEFT OUTER JOIN

INNER JOIN brukes til å hente rader som har en kobling mellom tabellene. LEFT OUTER JOIN brukes til å beholde alle radene fra den venstre tabellen, også når det ikke finnes en tilsvarende rad i den høyre tabellen.

### Analyse og visualisering

Pandas brukes til å behandle og analysere dataene som hentes fra databasen.

Analysen omfatter blant annet:

- Gjennomsnitt per indikator og år
- Sammenligning mellom kjønn
- Beskrivende statistikk
- Visualisering av resultatene med Matplotlib

Grafene lagres i mappen `analysis/visualisations`.

### Databaseverktøy

Prosjektet bruker SQLite som database for Python-importen og analysen. DB Browser for SQLite kan brukes til å undersøke databasen og tabellene.

PostgreSQL og pgAdmin 4 er også relevante verktøy som er brukt i arbeidet med SQL og relasjonsdatabaser.

### Slik kjøres prosjektet

Kommandoene kjøres fra prosjektets hovedmappe:

```bash
py Arbeidskrav_1/analysis/check_ssb_api.py
py Arbeidskrav_1/analysis/import_data.py
py Arbeidskrav_1/analysis/check_database.py
py Arbeidskrav_1/analysis/analyze_data.py
```

### Mappestruktur

```text
Fagskole.data-analysis
└── Arbeidskrav_1
    ├── data
    │   ├── ssb_substance_use.csv.csv
    │   └── ssb_api_raw
    │       ├── ssb_14448.csv
    │       ├── ssb_05307.csv
    │       └── ssb_07692.csv
    │
    ├── database
    │   └── fagskole_dataanalyse.db
    │
    ├── sql
    │   └── arbeidskrav1.sql
    │
    ├── diagram
    │   ├── database_relationship.py
    │   └── database_relationship.png
    │
    ├── analysis
    │   ├── check_ssb_api.py
    │   ├── import_data.py
    │   ├── check_database.py
    │   ├── analyze_data.py
    │   └── visualisations
    │
    ├── dokumentasjon_screenshots.docx
    └── README.md
```
