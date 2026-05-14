from turtle import *

"""
Triangle de Sierpiński en récursif
fait en cours
"""

speed(1000)

def triangle_sierpinski(n, cote):
    if (n == 1):
        for i in range(3):
            forward(cote)
            left(120)
    else:
        for i in range(3):
            fillcolor("black")
            begin_fill()
            triangle_sierpinski(n-1,cote//2)
            forward(cote)
            left(120)
            end_fill()

triangle_sierpinski(5, 300)

exitonclick()