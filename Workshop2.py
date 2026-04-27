from graphics import *

def problem1():
    a = 4.0 / 10.0 + 3.5 * 2
        #runs correctly, 7.4
    b = 10 % 4 + 6 / 2
        #runs  correctly, 5.0 (division and mod return floats)
    c = abs(4 - 20 // 3) ** 3 #returns integer 8
        # // gives integer division, which trucates (rounds down) any decimals, so 20//3 gives 6
    d = math.sqrt(4.5-5.0) + 7 * 3
        #does not run, since we did not import math
    e =3* 10 // 3 + 10 % 3
        #returns integer

#order of operations run from left to right!! If you don't want this to happen, use parenthesis!

    print(a)
    print(b)
    print(c)
    print(d)
    print(e)

#problem1()

def problem2():
    x=2
    y=10
    for j in range (0,y,x):
        print(j, end="")
        #end is the keyword parameter that makes there
        print(x+y)
    print("---------")
    ans = 0
    for i in range(1,11):
        ans=ans + i*i
        print(i)
        print(ans)
#problem2()

def problem3():
    import math

    a = float(input("Enter side length a: "))
    b = float(input("Enter side length b: "))
    c = float(input("Enter side length c: "))

    s = (a+b+c)/2
    A = math.sqrt(s*(s-a)*(s-b)*(s-c))

    print("The area of the triangle is",A)

#problem3()

def problem4():
    n = int(input("Enter n: "))
    totalSum=0
    for i in range(1, n+1):
        totalSum=totalSum + i**3

    print("The sum of cubes from 0 to",n, "is",totalSum)
#problem4()

def problem6():
    c = Circle(Point(30,40),25)
    c.setFill('blue')
    c.setOutline('red')

    o = Oval(Point(50,50),Point(60,100))
    #points give opposite corners of an (imaginary) rectangle, and the oval is transcribed inside

    shape = Polygon(Point(5,5),Point(10,10),Point(5,10),Point(10,5))
    #near top left corner of window
    shape.setFill('orange')

#problem6()

def problem8():
    import math
    win = GraphWin("Mouse", 500, 500)
    p1 = win.getMouse()
    p1.draw(win)

    p2 = win.getMouse()
    p2.draw(win)

    p3 = win.getMouse()
    p3.draw(win)

    tri = Polygon(p1, p2, p3)
    tri.draw(win)

    d1=math.dist(p1,p2)
    d2=math.dist(p2,p3)
    d3=math.dist(p3,p1)

    perimeter = d1+d2+d3

    win.getMouse()
    win.close()

problem8()