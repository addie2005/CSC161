'''Addison Price, Homework 10: Simulation
Simulates the game of "Pig".'''
import random

def simulate(target):
    """
    Simulates one game of Pig where the player keeps rolling until reaching the given target score or rolling a 1.
    Takes an integer target and returns the final score (0 if a 1 is rolled, otherwise the accumulated total).
    """
    total = 0

    while total < target:
        roll = random.randint(1, 6)

        if roll == 1:
            return 0
        else:
            total += roll

    return total


def main():
    for target in range(1, 51):
        total_score = 0

        for i in range(100):
            total_score += simulate(target)

        average = total_score / 100
        print("Target:", target, "Average score:", average)

main()