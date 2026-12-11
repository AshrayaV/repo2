x=input("Whats your name?")
a=int(input("What's your age??"))
if a>18:
  print("You are indeed eligible to vote. You turned eligible", a-18,)
  if a-18==1: 
    print("year ago!")
  else:
    print("years ago!")
  print("GO and enjoy your voting rights", x, "!!!")
elif a==18:
 print("You are eligible to vote and...", "Congratulations, you turned eligible to vote the same year!!")
 print("GO and enjoy your voting rights", x, "!!!")
else: 
  print("Sorry, you are not eligible to vote!", x, "you have to wait for", 18-a,) 
  if 18-a==1:
      print("year before you vote!")
  else:
      print("years before you vote!")
print("Thanks for using the program!!!")