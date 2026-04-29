import requests
import sqlite3
import os
from datetime import datetime 
from filtre_motoru import filter_turkey_planes

def write_database():
    turish_planes = filter_turkey_planes()

    os.makedirs("veri", exist_ok=True)
    conn = sqlite3.connect("veri/Turkiye_Ucaklari.db")
    cursor = conn.cursor()

    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS flight_journey
        ( 
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            time TEXT,
            plane_code TEXT,
            country TEXT,
            height REAL,
            speed REAL,
            lon REAL,
            lat REAL             
        )
    """)

    time_now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    print(f"💾 Veriler {time_now} zaman damgasıyla günlüğe yazılıyor...")

    query = """
        INSERT INTO flight_journey (time, plane_code, country, height, speed, lon, lat)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """

    for u in turish_planes:
        cursor.execute(query, (
            time_now,
            u["plane_code"],
            u["origin_country"],
            u["height"],
            u["speed_kmh"],
            u["longitude"],
            u["latitude"]
        ))
    
    conn.commit() # Veritabanına kaydet
    conn.close()  # Bağlantıyı kapat 
    print(f"Veritabanı güncellendi! ({len(turish_planes)} uçuş kaydı)")

if __name__ == "__main__":
    write_database()
    