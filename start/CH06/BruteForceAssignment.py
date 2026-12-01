import legacycrypt as crypt

hashed_password = "$6$G.DTW7g9s5U7KYf5$QFcHx0/J88HV/Q0ab653gfYQ1KyNGx5HRhDQYyai2ZUy7Aw4tyfJ6/kI6kllfXl0DyS.LuaUJvqnlIn2fVM5F0"
algorithm_salt = "$6$G.DTW7g9s5U7KYf5$"

found = False

for number in range(100000):
    guess = str(number)
    guessed_hash = crypt.crypt(guess, algorithm_salt)

    if guessed_hash == hashed_password:
        print("password found:", guess)
        found = True
        break

if not found:
    print("no match between 0 and 99999")