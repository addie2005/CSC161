def q3():
    name = input("what's your name: ")
    for i in range(len(name)-1,-1,-1):
        print(name[i], end='')
#q3()

def q5():
    sum = 0
    for i in range(5):
        num = int(input("Enter a number: "))
        sum = sum+num
    print("The sum of the numbers is", sum)
#q5()

def q5pt2():
    list = []
    for i in range(5):
        num = int(input("Enter a number: "))
        list.append(num)
    sum = sum(list)
    print("The sum of the numbers is", sum)
#q5pt2()

def q7():
    newFile = open("numbers.txt", "w")
    numbers = [4, 2, 7, 1, 3]
    for i in range(5):
        print(numbers[i], file=newFile)
    newFile.close()
#q7()

def q8():
    readFile = open("numbers.txt", "r")
    total = 0
    lines = int(readFile.readline())
    for i in range(lines):
        line = readFile.readline()
        number = int(line)
        total = total + number
    print(total)
    readFile.close()
q8()

def q8correct():
    readFile = open("numbers.txt", "r")
    total = 0
    lines = readFile.readlines()
    for i in range(len(lines)):
        total = total + int(lines[i])
    print(total)
    readFile.close()
q8correct()
