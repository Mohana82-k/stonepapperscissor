import random
scissor='''
        ______
-------/______)_______
                 ______)
                  _____)
------- (_________)
        (________)
          '''
rock='''
       _______
------/_______)
       _________)
       __________)
------ ________)
      \ ______)'''
paper='''
      __________
-----/      ____)___
                ____)
                 ____)
------     ________)
      \________)                  '''
ch=int(input("enter your choice:\n0-rock\n1-paper\n2-scissor\n"))
com=random.randint(0,2) 
print("\nYour choice")
if ch==0:
    print(f"{rock}")
elif ch==1:
    print(f"{paper}")
else:
    print(f"{scissor}")        
print(f"\nComputer Choice:\n")
if com==0:
    print(f"{rock}")
elif com==1:
    print(f"{paper}")
else:
    print(f"{scissor}")
if com==2 and ch==0:
    print("you win!")
elif com>ch:
    print("you lose!")
elif com!=ch:
    print("you won!")
else:
    print("draw")             