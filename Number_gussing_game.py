import random

Random=random.randint(1,100)
count=0
while True:
 Select=int(input("guess the number (between 1 and 100) : "))
 count+=1
 if Select > Random :
  print("Too high ! Try again")
 elif Select < Random :
  print("Too low ! Try again")
 else :
  print(f"Congratulations you guessed the Number in {count} attempts")
  


