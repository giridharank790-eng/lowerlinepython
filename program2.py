from random import randint 
key = randint(1,6)
for i in range(6):
    guess = int (input("enter a key:"))
    if (guess == key):
        print("you win ")
        break
    else:
        print("wrong guess")
else:
    print("your chance is over try again:", key)
        
