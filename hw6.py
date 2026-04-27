'''Addison Price, Homework 6: Loops and Booleans
Accepts a list of numbers and a target value and displays how many pairs of numbers in the
list add up to the target value.'''

def get_input():
    '''Asks the user for the number of elements n in the list, asks for n numbers,
    and asks for a target value k.
    Catches ValueErrors and does not count them as list elements or valid inputs for k.
    Returns a list of integers and integer k. Takes no parameters.'''
    while True:
        try:
            n = int(input("Enter the number of integers in the list: "))
            break
        except ValueError:
            print("Bad input!")

    nums = []

    while len(nums) < n:
        try:
            val = int(input("Enter an integer: "))
            nums.append(val)
        except ValueError:
            print("Bad input!")

    while True:
        try:
            k = int(input("Enter the target number: "))
            break
        except ValueError:
            print("Bad input!")

    return nums, k

def sum_to_k(nums, k):
    '''Takes as parameters a list of numbers and a target value  k and returns an integer
    number of pairs of numbers in list that sum to k.'''
    sumCount = 0
    for i in range(0, len(nums)):
        for j in range(i+1, len(nums)):
            if nums[i] + nums[j] == k:
                sumCount += 1
    return sumCount


def main():
    '''Calls get_input() and sum_to_k(nums, k), then prints the number
        of pairs that sum to k. Takes no parameters and returns nothing.'''
    nums, k = get_input()
    sums = sum_to_k(nums, k)
    print(sums, "pairs sum to", k)
main()