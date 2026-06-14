import random

print("""winning rule of Rock paper scissors
if rock vs scissors - Rock wins
if rock vs paper - paper wins
if scissors vs paper - scissors wins""")

while True:
    
    print("1 for Rock\n2 for Paper\n3 for Scissors")

    choice = int(input("enter the choice you want to select"))

    while choice>3 or choice <1:
        choice = int(input("enter the choice"))

    if choice == 1:
        your_choice= 'rock'
    
    elif choice ==2:
        your_choice = 'paper'

    else:
        your_choice = 'scissor'

    print('your choice is ', your_choice)
    print('now computer turn')

    comp_choice = random.randint(1,3)

    if comp_choice == 1:
        comp_choice_name = 'rock'

    elif comp_choice ==2:
        comp_choice_name = 'paper'

    elif comp_choice ==3:
        comp_choice_name = 'scissor'

    print('computer choice is ',comp_choice_name)
    print(your_choice, 'vs', comp_choice_name)
    

    # Sirf yeh 3 elif fix kar — baaki sab theek hai ✅
    if your_choice == comp_choice_name:
        result = "Draw"
    elif (your_choice == 'rock' and comp_choice_name == 'paper') or \
        (your_choice == 'paper' and comp_choice_name == 'rock'):
        result = "paper"
    elif (your_choice == 'rock' and comp_choice_name == 'scissor') or \
        (your_choice == 'scissor' and comp_choice_name == 'rock'):
        result = "rock"
    elif (your_choice == 'paper' and comp_choice_name == 'scissor') or \
        (your_choice == 'scissor' and comp_choice_name == 'paper'):
        result = "scissor"
    
    print(f"DEBUG: your_choice='{your_choice}', result='{result}'")
    
    if result == 'Draw':
        print('it a tie match')
    elif result==your_choice:
        print("you are the winner")
    else:
        print("computer is winner")
    
    print("do you wnat to play again (y/n)")
    ans = input().lower()
    if ans == 'n':
        break

print(" Thanks fo the playing")



      



    
