age=22
message="Eligible"if age>=18 else "Not Eligible "
print(message)



high_salary=True
good_credit=True
student=False
if (high_salary or good_credit) and not student:
    print("Eligible")
else:
    print("Not Eligible")   




#chaining comparison operator
#age should be 18 and 65
age=17
if 18<=age<65:
    print("Eligible")
else:
    print("Not Eligible")



if 10=="10":
  print("a")
elif "bag" > "apple" and "bag" >"cat" :
  print("b")
else:
  print("c") 
  
   


for number in range (3):
  print("Attempt",number)

for number in range (1,10,2):
   print("attempt",number,(number)*".")   


 




