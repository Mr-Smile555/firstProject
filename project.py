
print("welcome to my first game")

# enter your name and age
name = input("what is your name? ")
age = int(input("what is your age? "))

print(f"hello {name}, you are {age} years old!")

health = 0

# the game start here
if age >= 18:
    print("you are old enough to play this game!")
    wants_to_play = input("do you want to play? (yes/no) ").lower()

    if wants_to_play == "yes":

        # first you need to choose your level
        level = input("choose your level (easy/hard): ").lower()
        if level == "easy":
            health = 15
            print("you have chosen easy mode. you will start with 15 health.")
        elif level == "hard":
            health = 5
            print("you have chosen hard mode. you will start with 5 health")
        else:
            health = 10

        print(f"you are starting with {health} health")
        print("let`s play!")

        left_or_right = input("first choice... left or right (left/right)?").lower()

        # left side start here
        if left_or_right == "left":
            ans = input("you came to a lake... do you swim across or go around (across/around)?").lower()
            if ans == "around":
                print("you went around and reached the other side of the lake.")


            elif ans == "across":
                print("you managed to get across, but were bit by a fish and lost 5 health.")
                health -= 5
                print(f"you now have {health} health.")
                if health <= 0:
                    print("you lose the game!")
                    exit()
                else:
                    print("you can continue")

            else:
                 print("play again you loser.")
                 exit()

            ans = input("you notced a house and a river. which do you go to (house/river)? ").lower()   
            if ans == "house":
                print("you go to the house and are greeted by the owner. he doesn't like you and you lose 5 health.")
                health -= 5

                if health <=0:
                    print("you now have 0 health and you lose the game.")
                    exit()

                else:
                    print("you have survived and you win the game!")

            elif ans == "river":
                print("you fell in the river and lost.")

            else:
                print("not a valid option you lose.") 
                

        # right side start here
        elif left_or_right == "right":
            
            ans = input("A cloaked stranger blocks your path and offers you a deal. do you talk or ignore him(talk/ignore)?").lower()
            if ans == "talk":
                print("the stranger gives you a potion that increases your health by 5.")
                health += 5
                print(f"you now have {health} health.")

                ans = input("You find a locked gate and a side alley(gate/alley)?").lower()
                if ans == "gate":
                    print("You try to force the gate open and lose 5 health")
                    health -= 5
                    print(f"you now have {health} health. but hopefully you escape.")
                    if health <=0:
                        print("you lose the game because you don`t have enough health")
                        exit()
                    else:
                        print("you force it open, lose 5 health, and escape.")

                elif ans == "alley":
                    print("You slip through safely and win the game!")

                else:
                    print("not a valid option. you lose!. play again....")

        
            elif ans == "ignore":
                print("the stranger curses you and you lose 5 health.")
                health -= 5
                print(f"you now have {health} health.")

                if health <=0:
                    print("you don`t have enough health, you lose!")
                    exit()
                else:
                    print("you can continue")

                ans = input("you can run or hide (run/hide)?").lower()
                if ans == "run":
                    print("while running away, you trip and fall hard. you lose 5 health.")
                    health -= 5
                    
                    if health <= 0:
                        print("you are too weak to run away. You collapse and lose the game.")
                        exit()
                    else:
                        print("you run as fast as you can and escape! You survive and win the game!")

                elif ans == "hide":
                    print("you hide behind a tree, but the stranger finds you. Game over!")
                    exit()
                else:
                    print("not a valid option. you lose!. play again....")
                    exit()

            else:
                print("not a valid option. you lose! play again....")
        else:
            print("not a valid option. you lose!")


    else:
        print("are you dumb or what?!")
else:
    print("you are not old enough to play this game!")