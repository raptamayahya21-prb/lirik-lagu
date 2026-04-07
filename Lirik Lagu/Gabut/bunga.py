import turtle
t = turtle.Turtle()
t.color("blue")
t.pensize(10)
turtle.bgcolor("black")

# Menggambar Bintang Bersudut Lima
for _ in range(5):
    t.forward(150) # Maju 150 langkah
    # Berbelok 144 derajat (360/5 sudut luar = 72, tapi untuk bintang terbalik adalah 144)
    t.right(144)    

t.hideturtle()
turtle.done()
