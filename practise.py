import random
 
Random=random.randint(1,100)
count=0
while True : 
    Guess=int(input("Guess the number (between 1 and 100):"))
    count+=1
    if  Guess < Random:
        print("Too low!! Try again")
    if  Guess > Random:
        print("Too high!! Try again")
    if  Guess ==Random :
        print(f"Congratulation you guessed the number in {count} attapt") 

