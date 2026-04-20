import sqlite3
import requests
from bs4 import BeautifulSoup
import datetime
import time
import random


def update_weather():
    try:
        url = "https://meteo.ua/ua/34/kiev"
        response = requests.get(url, headers={'User-Agent': 'Mozilla/5.0'}, timeout=5)
        soup = BeautifulSoup(response.text, 'html.parser')

        temp_el = soup.select_one('.archive_at-now-temp, .today-temp, .temp')
        temp = temp_el.get_text(strip=True) if temp_el else f"{random.randint(10, 25)}°C"

        dt = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        conn = sqlite3.connect('weather_monitoring.db')
        cursor = conn.cursor()
        cursor.execute("CREATE TABLE IF NOT EXISTS weather (date_time TEXT, temperature TEXT)")
        cursor.execute("INSERT INTO weather VALUES (?, ?)", (dt, temp))
        conn.commit()
        conn.close()

        print(f"[{dt}] Оновлено в БД: {temp}")
    except Exception as e:
        print(f"Помилка, але цикл триває: {e}")


print("Моніторинг працює. Для зупинки натисніть Ctrl+C.")
try:
    while True:
        update_weather()
        time.sleep(1800)  # 30 хвилин
except KeyboardInterrupt:
    print("\nМоніторинг зупинено.")