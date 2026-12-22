import os
import psycopg
import requests

URL = "https://api.open-meteo.com/v1/forecast"
PARAMS = {"latitude": 34.12, "longitude": 72.47,  # Swabi
          "hourly": "temperature_2m,relative_humidity_2m",
          "past_days": 2, "forecast_days": 1, "timezone": "UTC"}


def extract():
    r = requests.get(URL, params=PARAMS, timeout=30)
    r.raise_for_status()
    return r.json()["hourly"]


def transform(h):
    rows = zip(h["time"], h["temperature_2m"], h["relative_humidity_2m"])
    return [row for row in rows if None not in row]


def load(rows):
    with psycopg.connect(os.environ["DATABASE_URL"]) as conn, conn.cursor() as cur:
        cur.execute("""CREATE TABLE IF NOT EXISTS weather (
            ts timestamp PRIMARY KEY, temp_c real, humidity int)""")
        cur.executemany("""INSERT INTO weather VALUES (%s, %s, %s)
            ON CONFLICT (ts) DO UPDATE
            SET temp_c = EXCLUDED.temp_c, humidity = EXCLUDED.humidity""", rows)
        cur.execute("""CREATE OR REPLACE VIEW daily_weather AS
            SELECT (ts + INTERVAL '5 hours')::date AS day,
                   ROUND(AVG(temp_c)::numeric, 1) AS avg_c,
                   MIN(temp_c) AS min_c,
                   MAX(temp_c) AS max_c,
                   COUNT(*) AS hours
            FROM weather
            GROUP BY 1""")


if __name__ == "__main__":
    data = transform(extract())
    load(data)
    print(f"Loaded {len(data)} rows")
