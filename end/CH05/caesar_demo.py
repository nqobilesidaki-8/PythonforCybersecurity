letter = "N"
shift = "3"

number = ord(letter)
shifted_number = number + int(shift)
encrypted_letter = chr(shifted_number)
print(encrypted_letter)
