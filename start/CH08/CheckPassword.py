import hashlib
from sys import prefix
import requests

def check_password_hash(prefix):
    url = "https://api.pwnedpasswords.com/range/" + prefix
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    hash_counts = {}

    for line in response.text.splitlines():
        hash_suffix, count = line.split(':')
        hash_counts[hash_suffix] = int(count)
    return hash_counts

password = input("Enter a password to check: ")
hashed_password = hashlib.sha1(password.encode('utf-8')).hexdigest().upper()

prefix = hashed_password[:5]
suffix = hashed_password[5:]

hash_counts = check_password_hash(prefix)

if suffix in hash_counts:
    print("This password has been found in data breaches! It has been seen", hash_counts[suffix], "times." \
    "You should consider changing your password.")
else:
    print("This password has not been found in data breaches. It appears to be safe to use.")