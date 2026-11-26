# E-commerce Analytics Platform

End-to-end batch data platform built on the Olist Brazallian e-commerce dataset (~100k orders).

**Flow:** Postgres (Source OLTP) -> Python -> ingestion -> SeaweedFS data lake (Parquet, S3 API)
-> Postgres warehouse (dbt: staging -> marts) -> Metabase dashboards.
Orchestrated with Airflow. Everything runs with Docker Compose.

## Architecture
Source DB -> Python ingestion -> Data lake(raw Parquet) -> Warehouse (dbt) -> dashboards
Airflow orchestrates every step; data-quality tests run at each layer.

## Tech Stack
Docker Compose . PostgreSQL 16 . SeaweedFS (S3-compatible) . Apache AirFlow . dbt . Metabase . Python (uv)

## Prerequisites
Linux server with Docker + compose plugin, uv, make.

## Quick Start
    cp .env.example .env # set strong passwords and AIRFLOW_UID=$(id -u)
    make setup
    make up
    make bucket

## Services (bound to localhost; use an ssh tunnel from your laptop)
| Service     | Address               |
|-------------|-----------------------|
| Airflow     | http://localhost:8000 |
| SeaweedFS   | http://localhost:8888 |
| Metabase    | http://localhost:3000 |
| Source DB   | localhost:5433        |
| Warehouse   | localhost:5434        |

## Project Status
- [x] Phase 0: Environment setup
- [ ] Phase 1: Source System
- [ ] Phase 2: Ingestion
- [ ] Phase 3: dbt modeling
- [ ] Phase 4: Data Quality
- [ ] Phase 5: Orchestration
- [ ] Phase 6: Dashboards
- [ ] Phase 7: Production-readiness

