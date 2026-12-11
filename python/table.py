print("Below, enter the no. you want tables from 1 to.")
i=int(input("Enter: "))
if i>20:
   print("The number you wrote is too big! Here are tables till 20...")
   print()
   i=0
   while i<20:
       i+=1
       print("Table of", i, ":")
       for x in range(1,11):
         print(i, "X", x, "=", i*x)
         print()
       print()
       print()
else:
 for i in range(1,i+1):
   print("Table of", i, ":")
   for x in range(1,11):
     print(i, "X", x, "=", i*x)
     print()
   print()