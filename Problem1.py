#Greatest of four numbers entered by the user
a = int(input("Enter the 1st number "))
b = int(input("Enter the 2nd number "))
c = int(input("Enter the 3rd number "))
d = int(input("Enter the 4th number "))

if(a>b and a>c and a>d):
  print("a is the greatest ")

elif(b>a and b>c and b>d):
  print("b is greatest")

elif(c>a and c>b and c>d):
  print("c is greatest")

else:
  print("d is greatest")