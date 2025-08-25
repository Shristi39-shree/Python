# whether the student is passed or failed if it requires total 40% and at least 33% in each subject to pass

s1 = int(input("Enter the marks of your 1st subject:"))
s2 = int(input("Enter the marks of your 2nd subject:"))
s3 = int(input("Enter the marks of your 3rd subject:"))
s4 = int(input("Enter the marks of your 4th subject:"))
s5 = int(input("Enter the marks of your 5th subject:"))

total_percentage = ((s1+s2+s3+s4+s5)*100)/300


if(total_percentage >=40 and s1>=33 and s2>=33 and s3>=33 and s4>=33 and s5>=33):
  print("You are passed !")
else:
  print("You are fail!")