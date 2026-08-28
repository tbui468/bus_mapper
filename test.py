import requests
import sqlite3

conn = sqlite3.connect("buses.db")
cur = conn.cursor()

cur.execute("""
  SELECT id, name FROM stops
""")
rows = cur.fetchall()
for row in rows:
  print(row)



conn.close()
