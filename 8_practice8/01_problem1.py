# 1. Write a program using functions to find greatest of three numbers. 

def greater():
    a = int(input("enter a number: "))
    b = int(input("enter a number: "))
    c = int(input("enter a number: "))

    if(a>b and a>c):
        print(f"{a} is greater")
    elif(b>a and b>c):
        print(f"{b} is greater")
    elif(c>b and c>a):
        print(f"{c} is grater")
    else:
        print("a,b,c are equal")
        
greater()