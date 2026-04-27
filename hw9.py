'''Addison Price, Homework 9: Data Algorithms
Uses a recursive function to reverse a string'''
def reverse(s):
    '''Reverses a string using recursion. Takes a string as input and returns a reversed string'''
    if len(s) == 0:
        return s
    else:
        return reverse(s[1:]) + s[0]
def main():
    string = input("Enter the string to reverse: ")
    print(string,"reversed is", reverse(string))
main()