import sqlite3
import json

conn = sqlite3.connect("buses.db")
cur = conn.cursor()


'''
  Initialize lines table
'''

cur.execute("""
DROP TABLE IF EXISTS lines
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS lines (
    id TEXT PRIMARY KEY,
    name TEXT
)
""")

cur.execute("INSERT INTO lines (id, name) VALUES (?, ?)", ("d7", "D7"))
cur.execute("INSERT INTO lines (id, name) VALUES (?, ?)", ("135", "135"))
cur.execute("INSERT INTO lines (id, name) VALUES (?, ?)", ("277", "277"))

'''
  Initialize stops table
'''

cur.execute("""
DROP TABLE IF EXISTS stops
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS stops (
    id TEXT PRIMARY KEY,
    name TEXT
)
""")

'''
  Initialize line_stops table
'''

cur.execute("""
DROP TABLE IF EXISTS line_stops
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS line_stops (
    line_id TEXT,
    stop_id TEXT,
    PRIMARY KEY(line_id, stop_id)
)
""")

line_ids = ["d7", "135", "277"]

for line_id in line_ids:
  with open(line_id + "_stop_points.txt", "r") as f:
    data = json.load(f)
    for stop in data:
      cur.execute("INSERT INTO line_stops (line_id, stop_id) VALUES (?, ?)", (line_id, stop["naptanId"]))


conn.commit()

conn.close()

