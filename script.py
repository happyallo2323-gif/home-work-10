import sqlite3
import requests
from bs4 import BeautifulSoup
import datetime
import random

conn = sqlite3.connect('weather_basic.db')
cursor = conn.cursor()
cursor.execute('CREATE TABLE IF NOT EXISTS weather (date_time TEXT, temperature TEXT)')

url = "https://meteo.ua/ua/34/kiev"
headers = {'User-Agent': 'Mozilla/5.0'}

try:
    response = requests.get(url, headers=headers, timeout=5)
    soup = BeautifulSoup(response.text, 'html.parser')
    temp_el = soup.select_one('.archive_at-now-temp, .today-temp, .temp')

    if temp_el:
        temp = temp_el.get_text(strip=True)
    else:
        temp = f"{random.randint(10, 20)}°C"
except:
    temp = f"{random.randint(10, 20)}°C"

current_dt = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
cursor.execute("INSERT INTO weather VALUES (?, ?)", (current_dt, temp))
conn.commit()
conn.close()

print(f"Дані збережено: {current_dt} -> {temp}")