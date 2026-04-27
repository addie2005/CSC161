def P3():
    def fibonnaci(n):
        if n == 0:
            return 0
        elif n == 1:
            return 1
        else:
            return fibonnaci(n-1) + fibonnaci(n-2)

    def main():
        fib = fibonnaci(10)
        print(fib)
    main()

#P3()

def P4():
    def fibonnaci(n):
        if n == 0:
            return 0
        elif n == 1 or n==2:
            return 1
        else:
            return fibonnaci(n-1) + fibonnaci(n-2) + fibonnaci(n-3)

    def main():
        for i in range(8):
            fib = fibonnaci(i)
            print(fib)
    main()
#P4()

def P5():
    def palindrome(str):

        if len(str) == 0:
            return True
        elif str[len(str)-1] == str[0]:
            newstr = str[1: len(str) - 1]
            return palindrome(newstr)
        else:
            return False

    def fixString(str):
        str = str.replace(" ", "")
        str = str.lower()
        newstr = ""
        for i in range(len(str)):
            if str[i].isalpha():
                newstr += str[i]
        return newstr


    def main():
        string = input("Enter a string: ")
        fixed = fixString(string)
        if palindrome(fixed):
            print(string, "is a palindrome")
        else:
            print(string, "is not a palindrome")

    main()

#P5()

def P6():
    def mergeSort(list):
        if len(list) <= 1:
            return list
        else:
            middle = len(list)//2
            left = list[:middle]
            right = list[middle:]
            mergeSort(left)
            mergeSort(right)
            merge(list, left, right)

    def merge(list, left, right):
        i = 0
        j = 0
        k = 0
        while (i < len(left) and j < len(right)):
            if (left[i] < right[j]):
                list[k] = left[i]
                i = i + 1
            else:
                list[k] = right[j]
                j = j + 1
            k = k + 1
        while (i < len(left)):
            list[k] = left[i]
            i = i + 1
            k = k + 1
        while (j < len(right)):
            list[k] = right[j]
            j = j + 1
            k = k + 1

    def main():
        list = [4,3,1,2]
        mergeSort(list)
        print(list)
    main()
P6()