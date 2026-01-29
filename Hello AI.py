print("Hello! I am an AI Bot. Enter your good name")

name = input()

print(f"Nice to meet you {name}")

answer = input("How are you feeling today (good/bad)")
mood = answer.lower()

if mood=="good":
    print("I'm glad to hear that. Have a good time ahead")

elif mood == "bad":
    print("I'm so sorry to hear that. Hope things get better soon.")

else:
    print("I understand. It's okay to not to put feelings into words")

print(f"It was nice chatting with you {name}. Goodbye!")