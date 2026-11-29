print("Here is someone to hack- information about them is below")

input_file = open("hackme.txt", "r")
information = input_file.read()
print(information)
input_file.close()
