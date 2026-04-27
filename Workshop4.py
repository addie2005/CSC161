import math
def problem5():
    def sphere(radius):
        return 4*(math.pi)*(radius**2)

    def sphereVolume(radius):
        return (4/3)*(math.pi)*(radius**3)

    def main():
        test1 = sphere(10)
        test2 = sphereVolume(10)
        print(test1)
        print(test2)
    main()
#problem5()

def problem6():
    def area(diameter):
        radius = diameter / 2
        return math.pi * (radius ** 2)

    def costPerInch(diameter, price):
        theArea = area(diameter)
        return price / theArea

    def main():
        test1 = costPerInch(10, 5)
        print(test1)
    main()
#problem6()

def problem7():
    def findAverage(nums):
        average = sum(nums) / len(nums)
        return average
    def main():
        list1 = [57,52,79,94,99]
        test1 = findAverage(list1)

        list2 = [1,23,21,67,63]
        test2 = findAverage(list2)

        list3 = [50,45,49,91,43]
        test3 = findAverage(list3)

        list4 = [17,39,65,36,73]
        test4 = findAverage(list4)

        print(test1)
        print(test2)
        print(test3)
        print(test4)
    main()
#problem7()

def problem8():
    def reverseString(s):
        return s[::-1]

    def reverseSentence(s):
        sentence = s.split()
        for i in range(len(sentence)):
            sentence[i] = reverseString(sentence[i])
        return ' '.join(sentence)

    def main():
        reversedWord = reverseString("hello")
        print(reversedWord)
        reversedSentence = reverseSentence("hello my name is addie")
        print(reversedSentence)
    main()
#problem8()


