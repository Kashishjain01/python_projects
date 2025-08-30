a=input("do you wanna play ROCK PAPER SCISSOR game (yes or no ): ")
if a=="yes":
    us=0
    co=0
    for i in range(0,3):
        b=input("enter rock paper or scissor: ")
        import random as r
        l=["rock","paper","scissor"]
        c=r.choice(l)
        print(c)
        if b=="rock" and c=="scissor":
            print("user wins ")
            us+=1
        elif b=="scissor" and c=="paper":
            print("user wins ")
            us+=1
        elif b=="paper" and c=="rock":
            print("user wins")
            us+=1
        elif b=="rock"  and c=="rock":
            print("tie ")
        elif b=="scissor" and c=="scissor":
            print("tie ")
        elif b=="paper" and c=="paper":
            print("tie ")
        elif b=="paper" and c=="scissor":
            print("computer wins ")
            co+=1
        elif b=="rock" and c=="paper":
            print("computer wins ")
            co+=1
        elif b=="scissor" and c=="rock":
            print("computer wins")
            co+=1
    if us>co:
        print("user wins the match ")
    elif us<co:
        print("computer wins the match")
    else:
        print("match tie")
else:
    print(" thank you ")