def problem1():
    for i in range(5):
        print(i*i)
    print()
    for d in [3,1,4,1,5]:
        print(d)
    print()
    for i in range(4):
        print('Hello')
    print()
    for i in range(5):
        print(i, 2**i)
#problem1()

def problem2():
    name = input("Please enter your name: ")
    print("Hello, " + name + ". How are you today?")
    #commas adds a space, plus signs does not. Since we don't want a space between the
    #name and the comma, we use plus signs here
#problem2()

def problem3():
    t = float(input("Enter the temperature in Fahrenheit: "))
    v = float(input("Enter the wind speed in miles per hour: "))
    W = 35.74 + 0.6215*t + (0.4275*t - 35.75)*v**0.16
    print("The wind chill temperature is", W)
#problem3()

def problem4():
    '''df'''
#problem4()

def problem5():
    n = int(input("Enter n: "))
    for i in range(1, 6):
        expon = n**i
        print(expon)
#problem5()

def problem6():
    a=2
    for i in range(1, 11):
        a=2*a - 1
        print(a)
problem6()

def problem7():
    print("Let's play hide and seek!")
    n = int(input("How long should I give you to hide? "))
    for i in range(n, 0, -1):
        print(i)
    print("Ready or not, here I come!")
#problem7()
