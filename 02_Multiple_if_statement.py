a = int(input("Enter your age: " ))

#if statement 1
if(a%2 == 0):
   print("a is even number ")
#end of if statement 1

#if statement no 2

if(a>18):
  print("You are eligible to vote")
  print("Yo are good to go")

#end of if statement 2

elif(a<0):
   print("You are entering invalid age")
elif(a==0):
   print("You are entering 0 which is not a valid age")
else:
    print("You are not eligible to vote")

