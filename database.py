import sqlite3
import os
from datetime import datetime

def init_db(db_path):
    conn = sqlite3.connect(db_path)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS sensor_data (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            level TEXT NOT NULL,
            value INTEGER NOT NULL,
            timestamp TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

def insert_sensor_data(level, value, timestamp):
    conn = sqlite3.connect('instance/sensor.db')
    c = conn.cursor()
    c.execute('''
        INSERT INTO sensor_data (level, value, timestamp)
        VALUES (?, ?, ?)
    ''', (level, value, timestamp))
    conn.commit()
    conn.close()

def get_latest_readings(limit=20):
    conn = sqlite3.connect('instance/sensor.db')
    conn.row_factory = sqlite3.Row
    c = conn.cursor()
    c.execute('''
        SELECT level, value, timestamp as time
        FROM sensor_data
        ORDER BY timestamp DESC
        LIMIT ?
    ''', (limit,))
    results = [dict(row) for row in c.fetchall()]
    conn.close()
    return results