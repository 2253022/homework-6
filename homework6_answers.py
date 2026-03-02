import duckdb

# Path to your DuckDB file created by the pipeline
db_path = "taxi_pipeline.duckdb"

# Connect to DuckDB
con = duckdb.connect(database=db_path)

# 1️⃣ Dataset Start and End Dates
date_range = con.execute("""
SELECT 
    MIN(trip_pickup_date_time) AS start_date,
    MAX(trip_dropoff_date_time) AS end_date
FROM taxi_data.taxi_trips
""").fetchone()

print("1️⃣ Dataset Start and End Dates:")
print(f"Start Date: {date_range[0]}, End Date: {date_range[1]}\n")

# 2️⃣ Proportion of Trips Paid with Credit Card
credit_card_count = con.execute("""
SELECT COUNT(*) FROM taxi_data.taxi_trips
WHERE payment_type = 'Credit'
""").fetchone()[0]

total_count = con.execute("""
SELECT COUNT(*) FROM taxi_data.taxi_trips
""").fetchone()[0]

proportion = (credit_card_count / total_count) * 100
print("2️⃣ Proportion of Trips Paid with Credit Card:")
print(f"{proportion:.2f}%\n")

# 3️⃣ Total Amount of Tips
total_tips = con.execute("""
SELECT SUM(tip_amt) FROM taxi_data.taxi_trips
""").fetchone()[0]

print("3️⃣ Total Amount of Tips:")
print(f"${total_tips:,.2f}")
