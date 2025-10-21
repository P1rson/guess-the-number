from random import *
import time

def gra():
    print("Welcome to the game - GUESS THE NUMBER !!")
    print("Difficulty levels:")
    print("Level: 1 EASY: 10 attempts - numbers 1-30")
    print("Level: 2 MEDIUM: 15 attempts - numbers 1-50")
    print("Level: 3 HARD: 22 attempts - numbers 1-100 !!!!")
    poziom= int(input("Choose difficulty level (1,2,3): ") )
    licznik=1
    if poziom==1:
        max_prob=11
        liczby=31
        print("----- You chose EASY level -----")
        print("-- You have got 10 attempts to guess the number --")
    elif poziom==2:
        max_prob=16
        liczby=51
        print("----- You chose MEDIUM level -----")
        print("-- You have got 15 attempts to guess the number --")
    elif poziom==3:
        max_prob=23
        liczby=101
        print("-----! You chose HARD level !-----")
        print("--- You have got 22 attempts to guess the number ---")
    else:
        print("This level does'nt exist, choose the corect one")
        time.sleep(1.5)
        gra()

    liczba=randrange(1,liczby)
    while licznik<max_prob:     
        try:
            a = int(input(" Enter the number: "))
        except ValueError:
            print(" It is not the number!")
            continue
        if a>liczby or a<1:
            print(f"This number is outside our range (1 -",liczby-1,")" )
            continue
        if liczba==a:
            print("Congratulations, It is our number")
            print(f"You did it, and it took you ", licznik, "tries")
            break
            
        elif liczba>a:
            print("My number is greater than the given one")
            licznik=licznik+1
        else:
            print("My number is lower than the given one")
            licznik=licznik+1

        if licznik== max_prob:
            print("GAME OVER... YOU HAVE BENN DEFEATED")
            print(f"The number is " , liczba)
    pytanie= input("Do you want play again? (yes/no): ")
    if pytanie.lower()=="yes":
        gra()
    else:
        print("Thank You for the game, see you soon")
        return
gra()
