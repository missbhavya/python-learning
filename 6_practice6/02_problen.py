# Write a program to find out whether a student has passed or failed if it requires a 
# total of 40% and at least 33% in each subject to pass. Assume 3 subjects and 
# take marks as an input from the user.
marks1 = int(input("enter the marks of subject 1:"))
marks2 = int(input("enter the marks of subject 2:"))        
marks3 = int(input("enter the marks of subject 3:"))

# check for total persentage
total_marks = marks1 + marks2 + marks3
percentage = (total_marks / 300) * 100

if(marks1 >= 33 and marks2 >= 33 and marks3 >= 33):
    if(percentage >= 40):
        print("you are passed")
    else:
        print("you are failed due to less marks in one of the subjects")
else:
    print("you are failed due to less marks in one of the subjects")
