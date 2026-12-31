import random
comp=random.randint(0,2)

person=int(input("Enter Value ( 0 - stone | 1 - paper | 2 - seccisors ) : "))

if comp == person:
    print("It's Draw")

# Computer wins
elif comp == 2 and person == 1:
    print("You Lose")

elif comp == 0 and person == 2:
    print("You Lose")

elif comp == 1 and person == 0:
    print("You Lose")

# Player wins
elif person == 0 and comp == 2:
    print("You Win")

elif person == 1 and comp == 0:
    print("You Win")

elif person == 2 and comp == 1:
    print("You Win")
    
else:
    print("Invalid")