import requests

url = "https://icanhazdadjoke.com/"
headers = {"Accept": "application/json"}

response = requests.get(url, headers=headers, timeout=10)
response.raise_for_status()

data = response.json()
print(data["joke"])
