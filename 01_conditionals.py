a = int(input("Enter your age: " ))

# if else statement

if(a>18):
  print("You are eligible to vote")
  print("Yo are good to go")

else:
    print("You are not eligible to vote")

#if elif else ladder

if(a>18):
  print("You are eligible to vote")
  print("Yo are good to go")

elif(a<0):
   print("You are entering invalid age")
elif(a==0):
   print("You are entering 0 which is not a valid age")
else:
    print("You are not eligible to vote")

