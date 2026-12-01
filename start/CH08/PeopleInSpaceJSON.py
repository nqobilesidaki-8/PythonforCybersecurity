import json
import requests

request_uri = "http://api.open-notify.org/astros.json"
r = requests.get(request_uri, timeout=10)
print("Status:", r.status_code)

astronauts = r.json()

print(json.dumps(astronauts, indent=2))
print("Number in space:", astronauts["number"])

for person in astronauts["people"]:
    print(person["name"], "aboard the", person["craft"])
