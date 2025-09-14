marks = int(input("enter your marks:"))

if(marks<=100 and marks>=90):
    grade = "a"
elif(marks<=90 and marks>=80):
    grade = "b"
elif(marks<=80 and marks>=70):              
    grade = "c"
elif(marks<=70 and marks>=60):
    grade = "d"     
elif(marks<=60 and marks>=50):
    grade = "e"
else:
    grade = "f"

print(f"your grade is {grade}") # using f string
print("your grade is ",grade) # using comma operator
