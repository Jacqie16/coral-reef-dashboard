import sqlite3

conn = sqlite3.connect("coral_data.db")

cursor = conn.cursor()

cursor.execute("""

CREATE TABLE IF NOT EXISTS coral_health (

    year INTEGER,
    coral_cover REAL,
    temperature REAL,
    salinity REAL,
    nitrate REAL,
    reef_health TEXT

)

""")

cursor.execute("""

INSERT INTO coral_health VALUES
(2020, 58, 28.5, 33, 0.7, 'Healthy'),

(2021, 54, 29.1, 34, 0.9, 'Moderate'),

(2022, 49, 30.0, 35, 1.2, 'Moderate'),

(2023, 45, 30.4, 35, 1.4, 'Damaged'),

(2024, 42, 31.0, 36, 1.6, 'Damaged')

""")

conn.commit()

conn.close()

print("Database created successfully!")