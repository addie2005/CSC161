'''Addison Price, Homework 2: Objects & Graphics. Builds a house based on user's clicks in a
graphics window.'''

from graphics import *

def main():
    win = GraphWin("House", 500, 500)

    prompt = Text(Point(250, 450), "Text")

    prompt.setText("Click on the lower left corner of the house frame.")
    prompt.draw(win)
    lowLeftPoint = win.getMouse()

    prompt.setText("Click on the upper right corner of the house frame.")
    upRightPoint = win.getMouse()

    walls = Rectangle(lowLeftPoint, upRightPoint)
    walls.draw(win)

    prompt.setText("Click on the center of the top of the door.")
    doorTopCenter = win.getMouse()
    doorWidth = 0.2*(lowLeftPoint.getX() - upRightPoint.getX())
    doorLowLeft = Point(doorTopCenter.getX()-(doorWidth/2),lowLeftPoint.getY())
    doorUpRight = Point(doorTopCenter.getX()+(doorWidth/2),doorTopCenter.getY())
    door = Rectangle(doorLowLeft, doorUpRight)
    door.draw(win)

    doorKnobX = doorUpRight.getX()-(3* doorWidth/4)
    doorKnobY= (doorTopCenter.getY()+lowLeftPoint.getY())/2
    doorKnob=Circle(Point(doorKnobX,doorKnobY),0.1*doorWidth)
    doorKnob.draw(win)

    prompt.setText("Click on the center of the window.")
    windowCenter = win.getMouse()
    windowWidth = 0.75*doorWidth
    windowLowLeft = Point(windowCenter.getX()-windowWidth/2,windowCenter.getY()-windowWidth/2)
    windowUpRight = Point(windowCenter.getX() + windowWidth / 2, windowCenter.getY() + windowWidth / 2)
    window = Rectangle(windowLowLeft, windowUpRight)
    window.draw(win)

    horizLeft = Point(windowCenter.getX()-(windowWidth/2),windowCenter.getY())
    horizRight = Point(windowCenter.getX()+(windowWidth/2),windowCenter.getY())
    horizLine = Line(horizLeft,horizRight)
    horizLine.draw(win)

    vertTop = Point(windowCenter.getX(), windowCenter.getY()+(windowWidth/2))
    vertBottom = Point(windowCenter.getX(), windowCenter.getY()-(windowWidth/2))
    vertLine = Line(vertTop, vertBottom)
    vertLine.draw(win)

    prompt.setText("Click on the peak of the roof.")
    roofP3= win.getMouse()
    roofP1= Point(lowLeftPoint.getX(),upRightPoint.getY())
    roofP2=Point(upRightPoint.getX(),upRightPoint.getY())
    roof = Polygon(roofP1,roofP2,roofP3)
    roof.draw(win)

    prompt.setText("Click anywhere to quit.")
    \
    win.getMouse()
    win.close()

main()
