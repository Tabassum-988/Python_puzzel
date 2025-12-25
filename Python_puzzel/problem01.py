name=input("Enter your name: ")
print(name)

#use split method
x,y,z=input("Enter three value: ").split()
print("number of x: ",x)
print("number of y: ",y)
print("number of z: ",z)

#conditional statement
age=input("Enter your age: ")
age=int(age)
if age<0:
    print("please enter a valid age")
elif age<18 and age>0:
    print("you are not eligible to vote")
elif age>=18 and age<60:
    print("you are eligible to vote")
else:
    print("you are senior citizen")