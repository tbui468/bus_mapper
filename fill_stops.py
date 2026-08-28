import requests
import sqlite3
import time

conn = sqlite3.connect("buses.db")
cur = conn.cursor()

cur.execute("SELECT DISTINCT stop_id FROM line_stops")
rows = cur.fetchall()
for i, r in enumerate(rows):
  print(i)
  url = "https://api.tfl.gov.uk/StopPoint/" + r[0]
  response = requests.get(url)
  data = response.json()
  if "commonName" in data:
    cur.execute("INSERT INTO stops (id, name) VALUES (?, ?)", (r[0], data["commonName"]))
  else:
    print("too fast")
    break
  time.sleep(1.3)


conn.commit()
conn.close()
