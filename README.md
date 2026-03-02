# NYC Taxi dlt Pipeline - Data Engineering Zoomcamp 2026

## Setup
```bash
pip install -r requirements.txt
```

## Run Pipeline
```bash
python taxi_pipeline.py
```

## Inspect Pipeline
```bash
dlt pipeline taxi_pipeline show
```

## Example Queries (DuckDB)
```sql
SELECT MIN(pickup_datetime), MAX(pickup_datetime) FROM taxi_data.taxi_trips;

SELECT 
  100.0 * SUM(CASE WHEN payment_type = 1 THEN 1 ELSE 0 END) / COUNT(*) 
FROM taxi_data.taxi_trips;

SELECT SUM(tip_amount) FROM taxi_data.taxi_trips;
```
