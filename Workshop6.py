import random

def P1():
    #Write a program that has a user guess your name,
    #but they only get 3 chances to do so until the program quits
    name = "Addie"
    chances = 0
    print("Try to guess my name!")

    while chances < 3:
        guess = input("What is my name? ")
        if guess == name:
            print("Yes! My name is " + name)
            break
        else:
            print("You are wrong!")
            chances += 1

    if chances == 3:
        print("You ran out of chances")
#P1()

def P2():
    number = 35
    guess = int(input("Guess a number between 1 and 1000: "))
    while guess != number:
        if guess < number:
            guess = int(input("Too low! Guess again: "))
        if guess > number:
            guess = int(input("Too high! Guess again: "))
        if guess == number:
            print("You got it!")
            break
#P2()

def P3():
    number = random.randint(1, 1000)
    guess = int(input("Guess a number between 1 and 1000: "))
    while guess != number:
        if guess < number:
            guess = int(input("Too low! Guess again: "))
        if guess > number:
            guess = int(input("Too high! Guess again: "))
        if guess == number:
            print("You got it!")
            break

    play_again = input("Would you like to play again? (y/n): ")
    if play_again == "y":
        P3()
#P3()

def P4():
    #rock = 1, paper = 2, scissors = 3
    compThrow = random.randint(1,3)
    userThrow = int(input("Rock (1), Paper (2), or Scissors (3): "))
    if userThrow == compThrow:
        print("it's a tie!")
    elif (userThrow == 1 and compThrow == 2) or (userThrow == 2 and compThrow == 3) or (userThrow == 3 and compThrow == 1):
        print("You win!")
    else:
        print("You lose!")

    play_again = input("Would you like to play again? (y/n): ")
    if play_again == "y":
        P4()
#P4()

def P5():

    def simthrow():
        r = random.randint(2,12)
        if (r == 7 or r ==11):
            return 1  # you won!
        elif (r == 2 or r == 3 or r== 12):
            return -1  # you lost :(
        else:
            r2 = random.randint(2,12)
            while r2 != 7:
                if r2 == r:
                    return 1
                else:
                    r2 = random.randint(2, 12)
            return -1

    def report(wins, losses):
        total = wins + losses
        print("We won", wins, "tournaments, and lost", losses)
        winchance = wins / total * 100
        print("We have a {:0.2f}% chance of winning.".format(winchance))

    def main():
        r = int(input("Enter the number of games you will play: "))
        wins = 0
        losses = 0
        for i in range(r):
            win = simthrow()
            if (win == 1):
                wins = wins + 1
            else:
                losses = losses + 1

        report(wins, losses)

    main()

#P5()

def P6():
    firstName = input("Enter your first name: ")
    lastName = input("Enter your last name: ")
    momName = input("Enter your mother's maiden name: ")
    city = input("Enter the city you were born in: ")

    jediFirst = firstName[0:3] + lastName[0:2]
    jediLast = momName[0:3] + city[0:3]
    print("Your Jedi name is", jediFirst, jediLast)

P6()