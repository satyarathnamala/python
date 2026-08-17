
def nearestMultiple(num):
    if num >= 4:
        near = num + (4 - (num % 4))
    else:
        near = 4
    return near

def lose1():
    print("\n\n YOU LOSE \n\n")
    print("Better luck next time!")
    exit(0)

def check(xyz):
    i = 1
    while i <  len(xyz):
        if (xyz[i] - xyz[i-1]) != 1 :
            return False
        i += 1
    return True


def start1():
    xyz = []
    last = 0

    while True:
        print("Enter 'F' to take the first chance")
        print("Enter 'S' to take the second chance")
        chance = input("\n> ")
        if chance.upper() == 'F':
            while True:
                if last == 20:
                    lose1()

                print("\n Your turn.")
                inp = int(input("How many number do you wish to enter ? (1-3) >  "))

                if 1 <= inp <= 3:
                    comp = 4 - inp
                else:
                    print("Wrong input. You are disqualified from the game.")
                    lose1()

                print("Enter you numbers:")
                for _ in range(inp):
                    print(list(xyz))
                    xyz.append(int(input('> ')))
                    print(list(xyz))

                last = xyz[-1]

                if not check(xyz):
                    print("\n You did not enter consequitive integers.")
                    lose1()

                print("\n Computer Turn:")
                for j in range(1, comp + 1):
                    xyz.append(last + j)

                print(f"Number after computer's turn:", xyz)
                if xyz[-1] == 20:
                    lose1()

                print("\n Your Turn.")
                inp = int(input("How many numbers do you wish to enter ?(1-3) \n > "))

                if 1 <= inp <= 3:
                    comp = 4 - inp
                else:
                    print("Wrong input. You are disqualified from the game.")
                    lose1()

                print("Enter you numbers:")
                for _ in range(inp):
                    xyz.append(int(input('> ')))

                last = xyz[-1]

                if not check(xyz):
                    print("\n You did not enter consequitive integers.")
                    lose1()

                near = nearestMultiple(last)
                comp = near - last

                if comp == 4:
                    comp = 3

                print("\n\n CONGATULATIONS!!!")
                print("You WON!")
                exit(0)



game = True
while game:
    print("\n Player 2 is computer")
    ans = input("Do you want to play the 21 number game? (YES/NO) \n")

    if ans.lower() == 'yes':
        start1()
    else:
        nex = input("do you want to quit the game? (Yes/No) \n > ")
        if nex.lower() == 'yes':
            print("you are quitting the game ... ")
            exit(0)
        elif nex.lower() == 'no':
            print("Continuing...")
        else:
            print("Wrong choice")