def P1():
    def sum_evens(n):
        sum = 0
        for i in range(n+1):
            if i % 2 == 0:
                sum += i
        return sum

    def main():
        print(sum_evens(4))
    main()
#P1()

def P2():
    #need to fix the sepcial character checker
    def pStrenth(pwd):
        if len(pwd)>= 8:
            numDigs = 0
            numUpper = 0
            numSpec = 0
            for i in range(len(pwd)):
                if pwd[i].isdigit():
                    numDigs = numDigs + int(pwd[i])
                if pwd[i].isupper():
                    numUpper = numUpper + 1
                if ord(pwd[i]) <= 122 and ord(pwd[i]) >= 65:
                    numSpec = numSpec + 1

            if numDigs !=0:
                if numUpper !=0:
                    if numSpec != 0:
                        return 4
                    else:
                        return 3
                else:
                    return 2
            else:
                return 1

        else:
            return 0

    def main():
        pwd = input("Enter password: ")
        strength = pStrenth(pwd)
        if strength == 0:
            print("Password is invalid")
        if strength == 1:
            print("Password is weak")
        if strength == 2:
            print("Password is medium")
        if strength == 3:
            print("Password is strong")
        if strength == 4:
            print("Password is very strong")
    main()

#P2()

def P3():
    def toZero(n):
        if n== 0:
            return
        elif n%2 == 0:
            n = n/2
        else:
            n= n-1
        steps.append(1)
        return toZero(n)
    steps = []

    def main():
        n = int(input("Enter number: "))
        toZero(n)
        print(len(steps))
    main()
#P3()

def P4():
    def reverse(n):
        tens = 
        while n % 10 !=0:
            n /= 10

P4()