import json

with open("d7_stop_points.txt", "r") as f:
  data = json.load(f)

for stop in data:
  print(stop['naptanId'])
