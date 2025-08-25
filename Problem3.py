# Spam Comment Detection

p1 = "Hello"
p2 = "click this "
p3 = "love you "
p4 = "why"

message = input("Enter your comment: ")

if((p1 in message) or (p2 in message) or (p3 in message ) or (p4 in message)):
  print("This messsage is a spam")

else:
  print("This comment is not a spam")