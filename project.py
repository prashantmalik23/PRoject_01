import random
choices = ["snake", "water", "gun"]
computer = random.choice(choices)
youstr = input("Enter your choice: ").lower()
youdict = {'s': "snake", 'w':"water", 'g':"gun"}
you = youdict[youstr]
print("computer chose:",computer)
print("You chose:",you)
if you == computer:
    print("match draw!")
elif you == "snake" and computer == "water" or \
    you == "water" and computer == "gun" or \
    you == "gun" and computer == "snake" :
    print("You win!")
else:
    print("Computer win!")
    