'''Addison Price, Homework 1: Numbers. Takes input A and outputs
estimated square root of A'''
import math

def main():
    print("The purpose of this program is to take a number input from the user"
          "and output the square root of that number")
    A = int(input("Enter a number: "))
    n = int(input("Enter how many times over you want me to improve the guess: "))

    x0 = A/5
    x1 = A/10
    true = math.sqrt(A)

    for i in range(n):
        approx = x0 - (x0 ** 2 - A) / (x0 + x1)
        x0, x1 = approx, x0
        difference = abs(approx - true)
        print()
        print("The current approximation for the square root of ", A, " is ", approx)
        print("The difference between the current estimate and the true value of the square root of A is ", difference)

    print()
    print("The final estimated value of the square root of ", A, " is ", approx)
    print("The difference between my estimate and the true value of the square root of A is ", difference)
main()
