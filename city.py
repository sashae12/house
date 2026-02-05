from turtle import *

def fon():
    speed(0)
    penup()
    goto(-200,-200)
    pendown()
    color('lightblue')
    begin_fill()
    for i in range(4):
        forward(400)
        left(90)
    end_fill()
    color('green')
    begin_fill()
    for i in range(2):
        forward(400)
        left(90)
        forward(150)
        left(90)
    end_fill()

def building():
    penup()
    forward(20)
    left(90)
    forward(50)
    color('black','grey')
    pendown()
    begin_fill()
    for i in range(2):
        forward(200)
        right(90)
        forward(100)
        right(90)
    end_fill()
    penup()
    goto(100,-150)
    pendown()
    color('black','orange')
    begin_fill()
    for i in range(2):
        forward(150)
        right(90)
        forward(100)
        right(90)
    end_fill()

def window():
    color('black','lightblue')
    left(180)
    size = -100
    size1 = -100
    size2 = -100
    size3 = -100
    for i in range(3):
        penup()
        goto(-170,size)
        pendown()
        begin_fill()
        for i in range(2):
            left(90)
            forward(25)
            left(90)
            forward(30)
        end_fill()
        size += 50
    for i in range(3):
        penup()
        goto(-120,size1)
        pendown()
        begin_fill()
        for i in range(2):
            left(90)
            forward(25)
            left(90)
            forward(30)
        end_fill()
        size1 += 50
    for i in range(2):
        penup()
        goto(120,size2)
        pendown()
        begin_fill()
        for i in range(2):
            left(90)
            forward(25)
            left(90)
            forward(30)
        end_fill()
        size2 += 50
    for i in range(2):
        penup()
        goto(170,size3)
        pendown()
        begin_fill()
        for i in range(2):
            left(90)
            forward(25)
            left(90)
            forward(30)
        end_fill()
        size3 += 50
    
def door():
    penup()
    goto(-145,-150)
    pendown()
    color('black','brown')
    begin_fill()
    for i in range(2):
        left(90)
        forward(20)
        left(90)
        forward(30)
    end_fill()
    penup()
    goto(145,-150)
    pendown()
    begin_fill()
    for i in range(2):
        left(90)
        forward(20)
        left(90)
        forward(30)
    end_fill()

def sun():
    penup()
    goto(120,180)
    pendown()
    color('yellow')
    begin_fill()
    for i in range(18):
        forward(60)
        left(100)
    end_fill()

def tree1():
    penup()
    goto(0,-150)
    pensize(10)
    pendown()
    color('brown')
    left(180)
    forward(70)

def tree2():
    color('lightgreen')
    pensize(5)
    size = 5
    for i in range(26):
        forward(size)
        left(90)
        size += 2
