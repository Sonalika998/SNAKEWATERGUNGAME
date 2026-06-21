user = input("Enter Snake, Water, or Gun: ").lower()
computer = input("Enter computer choice (snake/water/gun): ").lower()

if user == computer:
    print("Draw")

elif (user == "snake" and computer == "water") or \
     (user == "water" and computer == "gun") or \
     (user == "gun" and computer == "snake"):
    print("You Win!")

else:
    print("Computer Wins!")