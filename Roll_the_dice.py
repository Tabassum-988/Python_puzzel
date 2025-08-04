import random  

count=0
while True:
    choice = input("Do you want to roll the dice? (y/n): ").lower()
    if choice == 'y':
        dice = int(input("Please enter the number of dice you want to roll: "))
        for i in range(dice):
            result = f"dice {i+1}: {random.randint(1, 6)}"
            count+=1
            print(result)
        print(f"number of dice rolling so far {count}")
    elif choice == 'n':
        print("Thanks for playing!")
        break
    else:
        print("Enter a valid input")

     

