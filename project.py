print("welcome to my first game")

name = input("what is your name? ")
age = int(input("what is your age? "))

print(f"hello {name}, you are {age} years old!")

health = 10

if age >= 18:
    print("you are old enough to play this game!")
    wants_to_play = input("do you want to play? (yes/no) ").lower()
    if wants_to_play == "yes":
        print(f"you are starting with {health} health")
        print("let`s play!")
        left_or_right = input("first choice... left or right (left/right)?")
        if left_or_right == "left":
            ans = input("you came to a lake... do you swim across or go around (across/around)?")
            if ans == "around":
                print("you went around and reached the other side og the lake.")

            elif ans == "across":
                print("you managed to get across, but were bit by a fish and lost 5 health.")
                health -= 5
                print(f"you now have {health} health.")

                ans = input("you notced a house and a river. which do you go to (house/river)? ")
                if ans == "house":
                    print("you go to the house and are greeted by the owner. he doesn't like you and you lose 5 health.")
                    health -= 5
                else:
                    print("you fell in the river and lost 5 health.")
                    health -= 5

            else:
                print("not a valid option. you lose!")


        elif left_or_right == "right":
            print("")


        else:
            print("not a valid option. you lose!")


    else:
        print("are you dumb?!")
else:
    print("you are not old enough to play this game!")