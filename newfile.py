'''
def multiply():
   print(5*4)
   
multiply()


def multiply(a,b):
    return a*b
result=multiply (7,9)
print( result)


def make_a_tea():
    print("1st take water on on pot")
    print("after water take sugar")
    print("then after take chahpatti")
    print("then burn fire")
    print("after that tea is prepared")
make_a_tea()

def module(a,b):
    return a%b
result=module(16,7)
print(result)

def module(a,b):
    return a%b
result=module(16,7)
print(result)
      
def divide(a,b):
    return a/b
result=divide(9,3)
print(f"the result of divide is",result) '''

import random

computer= random.choice ([1,-1,0])
yourstr=input("enter your number ")
youdict={"s": 1,"w": -1,"g": 0}
reverse_dict={1:"snake", -1: "water", 0: "gun"}
you=youdict[yourstr]

print(f"you chose {reverse_dict[you]}/ncomputer chose{reverse_dict[computer]}")

if computer==you:
    print("match drawn")
elif computer==1 and you==-1:
    print("computer win")
elif computer==-1 and you==1:
    print("you win")
elif computer==1 and you ==0:
    print("you win")
elif computer==0 and you==1:
    print("computer win")
elif computer==-1 and you==0:
    print("computer win")
elif computer==0 and you==-1:
    print("you  win")
else:
    print("something wrong")





