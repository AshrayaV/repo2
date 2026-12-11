a=int(input("Enter first number: "))
b=int(input("Enter second number: "))
operation=input('''"Enter whatever operation you want"
sum/diff/mltply/dvd/power/remainder:
''')
if operation==sum:
 print("Sum:", a+b)
elif operation=="diff":
 c=a-b
 c*=c
 print("Diff:", c**0.5)
elif operation=="mltply":
 print("Product:", a*b)
elif operation=="dvd":
 c=a/b
 if c>1:
  print("Division:", c)
 else:
   print("Division:", 1/c)
elif operation=="power":
  c=a**b 
  if c<999999999:
   print("Power:", c)
  else:
    print("999999999+")
elif operation=="remainder":
  if a>b:
   print("Remainder:", b%a)
  else:
   print("Remainder:", a%b)
else:
  print("Please enter any of the given operations, as it is!!")
if  operation=="sum" or operation=="diff" or operation=="dvd" or operation=="mltply" or operation=="remainder":
  if a<1000 or a%10==0 or b<1000 or b%10==0:
   print('''SUCH EASY CALCULATIONS!!!!
    .
    .
    .
    .
    .
    (jugdemental stare)''')
  else:
   print("You be doing some real calculations!!")
elif operation=="power":
 print("We're the same bro!! We both struggle with power related questions")
else:
 print("Any one from sum/diff/mltply/dvd/power/remainder")