# -*- coding: utf-8 -*-
"""
Function: a simple clock made with Python
Author: Charles
"""
import datetime
import turtle


def move(distance):
    """Move without drawing."""
    turtle.penup()
    turtle.forward(distance)
    turtle.pendown()


def createHand(name, length):
    """Register the shape of a clock hand."""
    turtle.reset()
    move(-length * 0.01)
    turtle.begin_poly()
    turtle.forward(length * 1.01)
    turtle.end_poly()
    hand = turtle.get_poly()
    turtle.register_shape(name, hand)


def createClock(radius):
    """Draw the clock face."""
    turtle.reset()
    turtle.pensize(7)
    for i in range(60):
        move(radius)
        if i % 5 == 0:
            turtle.forward(20)
            move(-radius - 20)
        else:
            turtle.dot(5)
            move(-radius)
        turtle.right(6)
    turtle.hideturtle()


def getWeekday(today):
    """Return the day of the week."""
    return ['星期一', '星期二', '星期三', '星期四', '星期五', '星期六', '星期日'][today.weekday()]


def getDate(today):
    """Return today's date."""
    return '%s年%s月%s日' % (today.year, today.month, today.day)


def startTick(second_hand, minute_hand, hour_hand, printer):
    """Update the hands and text."""
    today = datetime.datetime.today()
    second = today.second + today.microsecond * 1e-6
    minute = today.minute + second / 60
    hour = (today.hour + minute / 60) % 12
    # point the hands
    second_hand.setheading(6 * second)
    minute_hand.setheading(6 * minute)
    hour_hand.setheading(30 * hour)

    turtle.tracer(False)
    printer.clear()
    font = ("Courier", 14, "bold")
    printer.forward(65)
    printer.write(getWeekday(today), align='center', font=font)
    printer.forward(120)
    printer.write('12', align='center', font=font)
    printer.back(250)
    printer.write(getDate(today), align='center', font=font)
    printer.back(145)
    printer.write('6', align='center', font=font)
    printer.home()
    printer.right(92.5)
    printer.forward(200)
    printer.write('3', align='center', font=font)
    printer.left(2.5)
    printer.back(400)
    printer.write('9', align='center', font=font)
    printer.home()
    turtle.tracer(True)

    # run again in 100 ms
    turtle.ontimer(lambda: startTick(second_hand, minute_hand, hour_hand, printer), 100)


def start():
    """Start the clock."""
    turtle.tracer(False)  # hide the drawing process
    turtle.mode('logo')
    createHand('second_hand', 150)
    createHand('minute_hand', 125)
    createHand('hour_hand', 85)

    second_hand = turtle.Turtle()
    second_hand.shape('second_hand')
    minute_hand = turtle.Turtle()
    minute_hand.shape('minute_hand')
    hour_hand = turtle.Turtle()
    hour_hand.shape('hour_hand')
    for hand in [second_hand, minute_hand, hour_hand]:
        hand.shapesize(1, 1, 3)
        hand.speed(0)

    # writes the date and numbers
    printer = turtle.Turtle()
    printer.hideturtle()
    printer.penup()

    createClock(160)
    turtle.tracer(True)
    startTick(second_hand, minute_hand, hour_hand, printer)
    turtle.mainloop()


if __name__ == '__main__':
    start()
