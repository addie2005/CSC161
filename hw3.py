'''Addison Price, Homework 3: Lists, Formatting, and Files
Reads a txt file containing financial data and prints out information
in human-readable fashion.'''
def main():
    whichFile = input("Enter the file name: ")
    readFile = open(whichFile, "r")
    lines = readFile.readlines()

    initialPrincipal = lines[0].split()
    initialPrincipalNumber = float(initialPrincipal[1])

    annualPercentage = lines[1].split()
    annualPercentageNumber = 100 * float(annualPercentage[1])

    years = lines[2].split()
    yearsNumber = int(years[1])

    print("The initial principle is: ${:0.2f}".format(initialPrincipalNumber))
    print("Annual percentage rate is: {:0.1f}%".format(annualPercentageNumber))
    print("Length of the term: {}".format(yearsNumber))
    print()
    print("Year Value")

    print("{:4.0f}".format(0),"${:0.2f}".format(initialPrincipalNumber))

    for i in range(3, len(lines), 1):
        value = float(lines[i])
        year = float(i-2)
        print("{:4.0f}".format(year),"${:0.2f}".format(value))

    readFile.close()
main()