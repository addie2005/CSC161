def P123():
    class Person:
        def __init__(self, name, phone):
            self.name = name
            self.phone = phone
        def changeName(self, newName):
            self.name = newName
        def changeNumber(self, newPhone):
            self.phone = newPhone
        def getName(self):
            return self.name
        def getPhone(self):
            return self.phone

    class RockBand:
        def __init__(self, singer, drummer, guitar, bass):
            self.singer = singer
            self.drummer = drummer
            self.guitar = guitar
            self.bass = bass
        def changeSinger(self, newSinger):
            self.singer = newSinger
        def changeDrummer(self, newDrummer):
            self.drummer = newDrummer
        def changeGuitar(self, newGuitar):
            self.guitar = newGuitar
        def changeBass(self, newBass):
            self.bass = newBass

        def getSinger(self):
            return self.singer
        def getDrummer(self):
            return self.drummer
        def getGuitar(self):
            return self.guitar
        def getBass(self):
            return self.bass

    def main():
        band1Singer = Person("Addie", 7207174850)
        band1Drummer = Person("Olivia", 7207174820)
        band1Guitar = Person("Steve", 3035470095)
        band1Bass = Person("Connie", 3035184514)

        band1 = RockBand(band1Singer, band1Drummer, band1Guitar, band1Bass)

    main()

#P123()

def P45():
    class Student:
        '''The Student class has a first name, last name, credit hours, and
        quality points. Includes methods for getting the attributes and finding
        out the gpa'''

        def __init__(self, fname, lname, hours, qpoints):
            self.fname = fname
            self.lname = lname
            self.hours = hours
            self.qpoints = qpoints

        def getName(self):
            '''returns the student's name'''
            return self.fname + " " + self.lname

        def getHours(self):
            '''returns the student's credit hours'''
            return self.hours

        def getQPoints(self):
            '''returns the student's quality points'''
            return self.qpoints

        def gpa(self):
            '''returns the student's current GPA'''
            return self.qpoints / self.hours

        def addGrade(self, gradePoint, credits):
            self.qpoints = gradePoint
            self.hours = credits

        def addLetterGrade(self, Lgrade, credits):
            if Lgrade == "A":
                self.qpoints = 4.0
            elif Lgrade == "A-":
                self.qpoints = 3.7
            elif Lgrade == "B+":
                self.qpoints = 3.3
            elif Lgrade == "B":
                self.qpoints = 3.0
            elif Lgrade == "B-":
                self.qpoints = 2.7
            elif Lgrade == "C+":
                self.gpoints = 2.3
            elif Lgrade == "C":
                self.gpoints = 2.0
            elif Lgrade == "C-":
                self.gpoints = 1.7
            elif Lgrade == "D+":
                self.gpoints = 1.3
            elif Lgrade == "D":
                self.gpoints = 1.0
            elif Lgrade == "D-":
                self.gpoints = 0.7
            else:
                self.gpoints = 0
            self.hours = credits

    def main2():
        student = Student("Addie", "Price", 0 , 0)
        grade = input("Enter the letter grade")
        credits = float(input("Enter the number of credits"))
        student.addLetterGrade(grade, credits)
        gpa = student.gpa()
        print("The gpa is", gpa)
    main2()

#P45()

def P6():
    import math
    class Sphere:
        def __init__(self, radius):
            self.radius = radius
        def getRadius(self):
            return self.radius
        def surfaceArea(self):
            return 4 * math.pi * (self.radius)**2
        def volume(self):
            return (4/3) * math.pi * (self.radius)**3

    def main3():
        radius = float(input("Enter the radius of the sphere: "))
        sphere = Sphere(radius)
        print("The surface area is", sphere.surfaceArea())
        print("The volume is", sphere.volume())
    main3()
#P6()

def P7():

P7()