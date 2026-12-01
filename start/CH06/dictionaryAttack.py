#!/usr/bin/env python3
# Script that performs a dictionary attack against known password hashes
# Needs a dictionary file, suggested to use https://github.com/danielmiessler/SecLists/tree/master/Passwords/Common-Credentials
# By 

import os
import legacycrypt as crypt

def test_password(hashed_password, password):
    candidate_hash = crypt.crypt(password, hashed_password)
    return candidate_hash == hashed_password

def read_dictionary(filename):
    dictionary = []
    script_folder = os.path.dirname(os.path.abspath(__file__))
    dictionary_path = os.path.join(script_folder, filename)
    dictionary_file = open(dictionary_path, "r")

    for line in dictionary_file: 
        password = line.strip()
        if password:
          
            dictionary.append(password)
    dictionary_file.close()
    return dictionary

dictionary = read_dictionary("top1000.txt")
cracked_count = 0

script_folder = os.path.dirname(os.path.abspath(__file__))
shadow_path = os.path.join(script_folder, "shadow")
shadow_file = open(shadow_path, "r")


for line in shadow_file:
    fields = line.strip().split(":")

    if len(fields) >= 2:
        username = fields[0]
        hashed_password = fields[1]

        if hashed_password.startswith("$"):
            for password in dictionary:
                if test_password(hashed_password, password):
                    print("Match for {0}: {1}".format(username, password))
                    cracked_count += 1
                    break

shadow_file.close()
print("Total passwords matched: {0}".format(cracked_count))



