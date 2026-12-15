# Mini Project 2 : Guess The number Game
import random
computer = random.randint(1,100)

def less():    
    print("Bigger than this!! Guess it again>>" )
    my_num()
def more():
    print("Smaller than this!! Guess it agian>>")
    my_num()
def my_num():
    my_choice = int(input("Enter: "))
    if(my_choice == computer):
        print("Exaclty!! \n \t You Guess it..")
    else:
        if(my_choice<computer):
            less()
        else:
            more()  

my_num()