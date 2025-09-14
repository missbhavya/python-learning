d = {} # empty dictionary
marks = {
    "bhavya":100,
    "shubham":54,
    "rohan":34
}
print(marks.items())
print(marks.keys())
print(marks.values())
print(marks.get("bhavya"))

print(marks.get("bhavya2")) # returns None if key not found
# print(marks.["bhavya"]) # throws error if key not found

print(marks.update({"bhavya": 99}))
 # updates the value of key "bhavya" to 99 bcz dictionary is mutable
print(marks)