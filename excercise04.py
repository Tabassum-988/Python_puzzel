count=0
for even_number in range(1,10):
     if even_number % 2 == 0: 
      count+=1
      print(even_number)
      
print(f"we have {count} even number")