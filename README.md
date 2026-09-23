# Fagskole.data-analyse.
My projects from data analysis 2-year education.

# Arbeidskrav 1 – Dataanalyse

## Om oppgaven

Dette prosjektet er en del av arbeidskrav 1 i dataanalyse. Formålet er å vise hvordan data kan struktureres i en relasjonsdatabase, og hvordan SQL kan brukes til å hente og koble sammen data fra flere tabeller.

Datasettet er hentet fra Statistisk sentralbyrå (SSB) og inneholder statistikk om alkohol, cannabis, røyking og snus i Norge.

## Datakilde

Dataene er hentet fra SSB sin statistikk om:

**Røyk, alkohol og andre rusmidler**

Datasettet inneholder prosentandeler for ulike indikatorer fordelt på kjønn og år.

Dataene som brukes i prosjektet gjelder 2024 og 2025 og inneholder følgende indikatorer:

* Drikker alkohol ukentlig
* Drikker seks eller flere alkoholenheter ved én anledning
* Brukt cannabis de siste 12 månedene
* Dagligrøykere
* Daglige brukere av snus

CSV-filen med de opprinnelige dataene ligger i mappen `data`.

## Databasestruktur

Databasen består av to tabeller:

### demographics

Tabellen inneholder informasjon om år og kjønn.

| Kolonne          | Datatype       | Beskrivelse  |
| ---------------- | -------------- | ------------ |
| `demographic_id` | INTEGER        | Primærnøkkel |
| `year`           | INTEGER        | År           |
| `gender`         | VARCHAR / TEXT | Kjønn        |

`demographic_id` er en unik ID for hver kombinasjon av år og kjønn.

### survey_results

Tabellen inneholder resultatene fra undersøkelsen.

| Kolonne          | Datatype       | Beskrivelse          |
| ---------------- | -------------- | -------------------- |
| `result_id`      | INTEGER        | Primærnøkkel         |
| `demographic_id` | INTEGER        | Fremmednøkkel        |
| `indicator`      | VARCHAR / TEXT | Statistisk indikator |
| `category`       | VARCHAR / TEXT | Kategori             |
| `percentage`     | DECIMAL / REAL | Prosentandel         |

## Relasjon mellom tabellene

Tabellene er koblet sammen gjennom `demographic_id`.

`demographics.demographic_id` er primærnøkkelen, mens `survey_results.demographic_id` er en fremmednøkkel som refererer til denne.

```text
demographics
-------------------------
PK  demographic_id
    year
    gender
          │
          │ FK demographic_id
          ▼
survey_results
-------------------------
PK  result_id
FK  demographic_id
    indicator
    category
    percentage
```

Diagrammet som viser relasjonen mellom tabellene ligger i mappen `diagram`.

## SQL

SQL-koden for opprettelse av tabellene, innlegging av data og JOIN-spørringene ligger i:

`sql/arbeidskrav1.sql`

Prosjektet inneholder blant annet:

* Opprettelse av tabeller
* Primærnøkler
* Fremmednøkkel
* Innlegging av data
* INNER JOIN
* LEFT OUTER JOIN

### INNER JOIN

INNER JOIN brukes for å hente data der det finnes en kobling mellom `demographics` og `survey_results`.

### LEFT OUTER JOIN

LEFT OUTER JOIN brukes for å beholde alle radene fra `demographics`, også dersom det ikke finnes et tilsvarende resultat i `survey_results`.

## Databaseverktøy

Prosjektet er laget og testet med:

* PostgreSQL
* pgAdmin 4
* SQLite
* DB Browser for SQLite

Både PostgreSQL og SQLite er brukt for å opprette tabellene, legge inn data og teste SQL-spørringene.

## Mappestruktur

```text
Fagskole.data-analysis
└── Arbeidskrav_1
    ├── data
    │   └── ssb_substance_use.csv
    │
    ├── sql
    │   └── arbeidskrav1.sql
    │
    ├── diagram
    │   ├── database_relationship.py
    │   └── database_relationship.png
    │
    ├── database
    │   └── fagskole_dataanalyse.db
    │
    └── README.md
```
