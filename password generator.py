a=int(input("enter the length of the password "))
b=input("enter the password ")
cap=0
low=0
num=0
sys=0
if len(b)==a:
    for i in b:
        if i.isupper():
            cap+=1
        elif i.islower():
            low+=1
        elif i.isdigit():
            num+=1
        else:
            sys+=1
if cap>=1 and low>=1 and num>=1 and sys>=1:
    print("PASSWORD ",b)                       
else:
    print("invalid password ")