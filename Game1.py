computer=int(input("Enter computer choice: "))
youstr=input("Enter your choice: ")
youDict={"s":1,"w":-1,"g":0}
you=youDict[youstr]


if(computer == -1 and you ==1):
    print("You Win")
elif(computer == -1 and you==0):
    print("You lose")
if(computer == 1 and you ==-1):
    print("You lose!")
elif(computer == 1 and you == 0):
    print("You win!")
if(computer == 0 and  you ==-1):
    print("you lose!")
elif(computer == 0 and you ==-1):
    print("You win")
else:
    print("Something went wrong")