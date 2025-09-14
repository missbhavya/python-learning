# Create an empty dictionary. Allow 4 friends to enter their favorite language as 
# value and use key as their names. Assume that the names are unique.
d = {}
name = input("Enter friend's name: ")
language = input("Enter your favorite language: ")
d.update({name:language})
name = input("Enter friend's name: ")
language = input("Enter your favorite language: ")

d.update({name:language})
name = input("Enter friend's name: ")
language = input("Enter your favorite language: ")

d.update({name:language})
name = input("Enter friend's name: ")
language = input("Enter your favorite language: ")

d.update({name:language})

print(d)

# If the names of 2 friends are same; what will happen to the program in problem 6
 
# ansdwer: the language was updated by the new language when the same name occure

# If languages of two friends are same; what will happen to the program in problem 6

# answer: the value can be same of two differen key ,means two different frinds can have the same language
