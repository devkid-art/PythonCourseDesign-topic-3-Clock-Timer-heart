# -*- coding: utf-8 -*-
import time
import turtle


def drawGap():
    turtle.penup()
    turtle.fd(5)


def drawLine(draw):
    drawGap()
    turtle.pendown() if draw else turtle.penup()
    turtle.fd(40)
    drawGap()
    turtle.right(90)


def drawDigit(d):
    drawLine(d in [2, 3, 4, 5, 6, 8, 9])        # g: middle
    drawLine(d in [0, 1, 3, 4, 5, 6, 7, 8, 9])  # c: lower right
    drawLine(d in [0, 2, 3, 5, 6, 8, 9])        # d: bottom
    drawLine(d in [0, 2, 6, 8])                 # e: lower left
    turtle.left(90)  # turn to point straight up
    drawLine(d in [0, 4, 5, 6, 8, 9])           # f: upper left
    drawLine(d in [0, 2, 3, 5, 6, 7, 8, 9])     # a: top
    drawLine(d in [0, 1, 2, 3, 4, 7, 8, 9])     # b: upper right
    turtle.left(180)
    turtle.penup()
    turtle.fd(20)


def drawDate(date):
    turtle.pencolor('red')
    for i in date:
        if i == '-':
            turtle.write('时', font=('Arial', 18, 'normal'))
            turtle.pencolor('green')
            turtle.fd(40)
        elif i == '=':
            turtle.write('分', font=('Arial', 18, 'normal'))
            turtle.pencolor('blue')
            turtle.fd(40)
        elif i == '+':
            turtle.write('秒', font=('Arial', 18, 'normal'))
        else:
            drawDigit(int(i))


def init():
    turtle.penup()
    turtle.goto(0, 0)
    turtle.setheading(0)
    turtle.fd(-350)
    turtle.pensize(5)


def main():
    turtle.setup(1920, 1080, 0, 0)  # window size and screen position
    turtle.hideturtle()
    turtle.tracer(0)                # draw each frame all at once
    try:
        while True:
            turtle.clear()
            init()
            drawDate(time.strftime("%H-%M=%S+", time.localtime()))
            turtle.update()
            time.sleep(1)
    except turtle.Terminator:
        pass  # the window was closed


if __name__ == '__main__':
    main()
