# FinStream NG 🇳🇬

### Nigerian Fintech Transaction Data Pipeline

**From Transactions to Insights.**

FinStream NG is a portfolio data engineering project that simulates how
a Nigerian fintech platform generates, ingests, stores, cleans,
validates and transforms transaction data into business-ready
information.

The project uses **Python, SQL and DuckDB** to demonstrate the
fundamental stages of a structured data pipeline.

> **Project status:** In development. FinStream NG is a simulated
> real-time-style pipeline, not a production streaming system.

------------------------------------------------------------------------

## Project Objectives

-   Build a structured transaction data pipeline.
-   Implement reliable, idempotent data ingestion.
-   Apply SQL-based data cleaning and transformation.
-   Introduce data quality and reconciliation checks.
-   Create analytical data marts for business reporting.
-   Develop an interactive Streamlit dashboard.

## Architecture

The architecture below reflects the current implementation and planned
components.

``` mermaid
flowchart LR
    A["Python + Faker<br/>Simulated Transaction Generation"] --> B["Python Ingestion<br/>Idempotent Loading"]
    B --> C[("DuckDB Database")]

    subgraph L["Data Processing Layers"]
        direction LR
        D["RAW<br/>raw_transactions"]
        E["STAGING<br/>stg_transactions<br/>Cleaning · Validation · Deduplication"]
        F["INTERMEDIATE<br/>int_transactions<br/>Business Logic · Derived Attributes"]
        D --> E --> F
    end

    C --> D
    F --> G["ANALYTICAL MARTS<br/>Planned"]
    G --> H["STREAMLIT DASHBOARD<br/>Planned"]

    Q["Cross-cutting improvements<br/>Automation · Logging · Error Handling<br/>Incremental Processing · Testing"] -.-> L
```

## Technology Stack

  Technology     Purpose
  -------------- --------------------------------------------
  Python         Transaction generation and ingestion
  Faker          Simulated transaction data
  SQL            Data cleaning, transformation and analysis
  DuckDB         Local analytical database
  Streamlit      Planned interactive dashboard
  Git & GitHub   Version control and project documentation

## Pipeline Layers

### 1. Raw Layer --- Completed

Stores ingested transaction records in `raw_transactions`. This layer
preserves the original transaction data received from the ingestion
process.

### 2. Staging Layer --- Completed

Transforms raw records into `stg_transactions`. SQL transformations
standardise text fields, handle blank failure reasons, validate records
and remove duplicate transaction IDs.

### 3. Intermediate Layer --- Completed

Creates `int_transactions` with business-oriented fields derived from
the staged records, including:

-   Transaction date
-   Transaction hour
-   Day of the week
-   Successful, failed and pending status flags
-   Transaction value split by status

### 4. Analytical Marts --- Planned

The next stage will create reporting-ready tables, including:

-   `mart_transaction_summary`
-   `mart_channel_performance`
-   `mart_daily_transactions`

### 5. Dashboard --- Planned

A Streamlit dashboard will make it easier to explore transaction
performance, channel activity, daily trends and transaction failures.

------------------------------------------------------------------------

## Current Development Results

The current development dataset contains **45 simulated transactions**.

  Metric                                           Result
  -------------------------------------- ----------------
  Total transactions                                   45
  Total transaction value                  ₦10,602,930.00
  Successful transactions                              36
  Failed transactions                                   6
  Pending transactions                                  3
  Success rate                                     80.00%
  Failure rate                                     13.33%
  Pending rate                                      6.67%
  Average successful transaction value        ₦217,578.53

### Data Quality and Reconciliation

Initial staging and intermediate validation checks reported:

-   No missing transaction IDs.
-   No missing customer IDs.
-   No duplicate transaction IDs.
-   No invalid transaction amounts detected.
-   No invalid transaction statuses detected.
-   No intermediate status-flag errors or amount mismatches.
-   Transaction values reconcile across successful, failed and pending
    statuses.

**Important:** Total transaction value includes successful, failed and
pending transactions. It should not be interpreted as revenue.

These figures describe the current development dataset and may change as
the pipeline is expanded.

## Roadmap

-   [x] Generate simulated Nigerian fintech transaction data.
-   [x] Create the DuckDB database.
-   [x] Implement raw transaction ingestion.
-   [x] Implement and test idempotent ingestion.
-   [x] Build staging transformations.
-   [x] Verify staging data quality.
-   [x] Build intermediate transformations.
-   [x] Verify intermediate data quality and reconciliation.
-   [ ] Build analytical data marts.
-   [ ] Automate pipeline execution.
-   [ ] Improve logging and error handling.
-   [ ] Add incremental processing.
-   [ ] Develop the Streamlit dashboard.
-   [ ] Expand automated testing and documentation.
-   [ ] Deploy the project.

## Project Motivation

FinStream NG is part of my journey into Data Engineering and Analytics
Engineering. The goal is to move beyond analysing prepared datasets and
gain practical experience with how data is generated, ingested, stored,
transformed, validated and prepared for decision-making.

The project is being developed incrementally, with technical decisions,
challenges and lessons documented along the way.

## Author

**Ayomide Adewoye**

-   **Portfolio:** https://adewoye-ayomide.vercel.app/
-   **LinkedIn:** https://www.linkedin.com/in/ayomide-adewoye-03b736323/

------------------------------------------------------------------------

*FinStream NG is an educational portfolio project built with simulated
data. It is not connected to a live fintech platform and does not
process real customer transactions.*
