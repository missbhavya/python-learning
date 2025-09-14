# 8. Write a python function to print multiplication table of a given number. 

def table(a):
    for i in range (1, 11):
        print(f"{a} X {i} = {a*i}")
table(6)
print("")
table(5)