import requests
import sqlite3

conn = sqlite3.connect("buses.db")
cur = conn.cursor()

cur.execute("""
  SELECT DISTINCT stop_id FROM line_stops
  LEFT JOIN stops ON stops.id = line_stops.stop_id
  WHERE stops.id = NULL
""")

cur.execute("""
  SELECT DISTINCT stop_id FROM line_stops
""")
rows = cur.fetchall()
print(len(rows))

cur.execute("""
  SELECT DISTINCT id FROM stops
""")
rows = cur.fetchall()
print(len(rows))


conn.close()
