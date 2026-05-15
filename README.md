# ADAS Data Quality REST API

A REST API built with Flask and PostgreSQL for validating and storing ADAS sensor data.

## Tech Stack
- Python 3.13
- Flask
- PostgreSQL
- SQLAlchemy ORM

## API Endpoints
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /health | Health check |
| POST | /sensor/upload | Upload & validate sensor data |
| GET | /sensor/records | Get all records |
| GET | /sensor/report | Get data quality report |

## Setup
pip install -r requirements.txt
python app.py
