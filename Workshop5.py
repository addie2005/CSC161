def question3():
    # condition 1: leap year should be divisible by 4
    # condition 2: leap year should not be divisible by 100 ??
    # condition 3: leap year should be divisible by 400
    year = int(input("Enter the year: "))
    if(year % 4 == 0 and year % 100 !=0):
        print("This year is a leap year")

    elif(year % 400 == 0):
        print("This year is a leap year")

    else:
        print("This year is not a leap year")
#question3()

def question4():
    sentence = input("Type a sentence: ")
    numNums = 0
    numUpper = 0
    numLower = 0
    numNonAlpha = 0

    sentenceFrags = sentence.split()
  #  for i in range(len(sentenceFrags)):
   #     if sentenceFrags[i].isdigit() == True:
   #         numNums += 1

    #A-Z are between 65-90, a-z are between 97-122
    for i in range(len(sentence)):
        if ord(sentence[i]) >=65 and ord(sentence[i]) <=90:
            numUpper += 1
        elif ord(sentence[i]) >=97 and ord(sentence[i]) <=122:
            numLower += 1
        else:
            if sentence[i].isdigit() == False:
                numNonAlpha += 1
            elif sentence[i].isalpha() == True:
                numNums += 1

    numSpaces = len(sentenceFrags)-1

    print("Number of number characters:", numNums)
    print("Number of uppercase characters:", numUpper)
    print("Number of lowercase characters:", numLower)
    print("Number of spacing characters", numSpaces)
    print("Number of non-alphanumeric characters:", numNonAlpha - numSpaces)

question4()
'''picture of question 4 is in phone (date = 3/18)'''
