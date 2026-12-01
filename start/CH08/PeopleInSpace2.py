#!/usr/bin/env python3
# Script that tells us how many people there are in space

import json
from urllib.request import urlopen

url = "http://api.open-notify.org/astros.json"

with urlopen(url) as response:
    data = json.load(response)

print(f"People in space: {data['number']}")
for person in data["people"]:
    print(person["name"])
