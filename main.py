import requests
import json
import time

def download_lines(line):
  print("downloading lines")
  for i, line_id in enumerate(lines):
    url = "https://api.tfl.gov.uk/Line/" + line_id + "/Route"
    response = requests.get(url)
    data = response.json()

    with open("lines/" + line_id + ".json", "w") as f:
      json.dump(data, f)

    time.sleep(1.3)
    print(i)

def download_line_stops(lines):
  print("downloading line stops")
  for i, line_id in enumerate(lines):
    url = "https://api.tfl.gov.uk/Line/" + line_id + "/StopPoints"
    response = requests.get(url)
    data = response.json()

    with open("line_stops/" + line_id + ".json", "w") as f:
      json.dump(data, f)

    time.sleep(1.3)
    print(i)

def download_stops(lines):
  print("downloading stops")
  stop_ids = {}
  i = 0
  for line_id in lines:
    with open("line_stops/" + line_id + ".json", "r") as f:
      data = json.load(f)
      for stop in data:
          stop_id = stop["naptanId"]
          if stop_id in stop_ids:
            continue

          stop_ids[stop_id] = True
          url = "https://api.tfl.gov.uk/StopPoint/" + stop_id
          response = requests.get(url)
          stop_data = response.json()
          with open("stops/" + stop_id + ".json", "w") as g:
            json.dump(stop_data, g)

          time.sleep(1.3)
          print(i)
          i += 1

def download_arrivals(lines, count):  
  for i in range(count):
    for line_id in lines:
      url = "https://api.tfl.gov.uk/Line/" + line_id + "/Arrivals"
      response = requests.get(url)
      data = response.json()

      with open("arrivals/" + line_id + "/" + str(i) + ".json", "w") as f:
        json.dump(data, f)

    print(i)
    time.sleep(25)


lines = ["d7", "135", "277"]
#download_lines(lines)
#download_line_stops(lines)
#download_stops(lines)
download_arrivals(lines, 128)

