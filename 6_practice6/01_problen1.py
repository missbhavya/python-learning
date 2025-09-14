# 1. Write a program to find the greatest of four numbers entered by the user. 
a = int(input("enter the first number:"))
b = int(input("enter the second number:"))
c = int(input("enter the third number:"))   
d = int(input("enter the fourth number:"))
if(a>b) and(a>c) and(a>d):
    print("a is graetest")
elif(b>a) and(b>c) and(b>d):
    print("b is greatest")
elif(c>a)and(c>b) and (c>d):
    print("c is greatest")
else:
    print("d is greatest")