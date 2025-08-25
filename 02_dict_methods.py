marks ={
  "Shristi": 100,
  "Shree" : 60,
  "Roshan" : 39
}
# print(marks.items())
# print(marks.keys())
# print(marks.values())
# marks.update({"Shristi ":99, "Roshi":60})
# print(marks)

# print (marks.get("Shristi3")) #Output will be NONE
# print(marks["Shristi"]) # This will give an error as the item is not present in the Dictionary

# value = marks.pop #Removes the specified key and returns the correcponding value.('Shristi','100')
# print(value)

item = marks.popitem()
print(item) # Removes and returns pair from the dictionary in LIFO