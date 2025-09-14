a = int(input("enter your age:"))

if(a>=18):
    print("you are an adult")
    print("you can vote")

elif(a<0):
    print("you have not been born yet")

elif(a==0):
    print("you are a newborn baby")
        
else:
    print("you are a minor")
    print("you cannot vote")   

print("thank you")     