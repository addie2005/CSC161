'''Addison Price, Homework 4: Functions
Uses three functions (and main) to get a list of numbers as input and output the sum of their squares.'''

def square_each(nums):
    '''Takes list of numbers input and squares each entry, replacing its original value
    This function changes the list inputted'''
    for i in range(len(nums)):
        nums[i] = nums[i]**2

def sum_list(nums):
    '''Takes a list of numbers input and returns the sum of each element in the list
    This function does not change the list inputted'''
    sum = 0
    for i in range(len(nums)):
        sum = sum + nums[i]
    return sum

def get_input():
    '''Asks user for number of integers n, asks for those n integers, and adds them to a list.
    Returns the list of integers.'''
    howManyInts = int(input("Enter n: "))
    listOfInts = []
    for i in range(howManyInts):
        number = int(input("Enter a number: "))
        listOfInts.append(number)
    return listOfInts

def main():
    list = get_input()
    square_each(list)
    listSum = sum_list(list)
    print("The sum of the squares of the numbers is", listSum)

main()