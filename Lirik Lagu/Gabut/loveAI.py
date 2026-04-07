import turtle
import math

t = turtle.Turtle()
t.speed(0)
t.color("red")
turtle.bgcolor("black")

def corazon(n):
    # Parametric equations for a heart shape (cardioid)
    x = 16 * math.sin(n) ** 3
    # The error was here: missing an operator (likely -) between the cosine terms
    y = 13 * math.cos(n) - 5 * math.cos(2*n) - 2 * math.cos(3*n) - math.cos(4*n)
    return x, y

t.penup()
# The loop range for i (scaling factor) is too large and the scaling factor (i) is too big.
# Let's use a smaller range for a more controlled effect.
for i in range(1, 10, 2): 
    # Use a clear() or reset() if drawing multiple shapes, 
    # but for a layered effect, just adjust the scale.
    t.goto(0, 0)
    t.pendown()
    # The range for n needs to be a float range for the math functions to work correctly. 
    # Iterating over a range of degrees (0 to 360) is better than a simple integer range.
    for angle in range(720):
        # Convert degrees to radians for the math functions
        # The parametric equation is usually plotted from 0 to 2*pi (360 degrees)
        rad = math.radians(angle) 
        x, y = corazon(rad)
        # Multiply the coordinates by a factor (like 15) to make the heart visible
        # Multiply by 'i' to create the layered/pulsing effect you intended
        t.goto(x * 15 * i * 0.1, y * 15 * i * 0.1) 
        
    t.penup()

t.hideturtle()
turtle.done()