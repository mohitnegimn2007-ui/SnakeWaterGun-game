'''
1 for snake
-1 for water
0 for gun

'''

import random #it help us to choose a random number it is a module
computer =random.choice([1,-1,0])
yourchoice=input("Enter your choice:")

dicti={"s":1,"w":-1,"g":0}
reversedict={1:"Snake",-1:"Water",0:"Gun"}
a=dicti[yourchoice]
print("Your choice is:",reversedict[a])
print("Computer choice is:",reversedict[computer])


if (a==computer):
    print("It is a draw")

elif(computer==1 and a==-1):
    print("You lose")
elif(computer==1 and a==0):
    print("You won")
elif(computer==-1 and a==1):
    print("You won")
elif(computer==-1 and a==0):
    print("You lose")
elif(computer==0 and a==1):
    print("You won")
elif(computer==0 and a==-1):
    print("You won")

else:
    print("Sahi se khel le")


