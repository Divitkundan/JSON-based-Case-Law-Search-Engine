# Made By Divit Kundan
claim = float(input("Enter claim amount: "))

states = {
    "delhi": 0.01,
    "maharashtra": 0.015,
    "up": 0.02
}

state = input("Enter state: ").lower()

if state in states:
    fee = claim * states[state]
    print("Court Fee:", round(fee, 2))
else:
    print("State not found.")
