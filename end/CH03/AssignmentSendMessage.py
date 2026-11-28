def send_message():
    for i in range(10):
        print("Yeah, today is a good day!")

answer = input("is today a good day? y/n ")
if answer == "y":
    send_message()

else: 
    print("Oh, that's too bad. I hope tomorrow is better! Don't stress!")