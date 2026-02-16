from turtle import Turtle, Screen
import random

# 1. Screen
screen = Screen()
screen.setup(width=800, height=400)
screen.bgcolor("black")
screen.title("Turtle Race")

# 2. Create turtles
colors = ["pink", "red", "blue", "yellow", "green", "gray",]
y_positions = [-100, -50, 0, 50 , 100, 150, ]

turtles = []

for i in range(6):
    t = Turtle()
    t.shape("turtle")
    t.color(colors[i])
    t.penup()
    t.goto(-350, y_positions[i])
    turtles.append(t)

# 3. Race loop
race_on = True

while race_on:
    for t in turtles:
        t.forward(random.randint(0, 10))
        if t.xcor() > 350:
            race_on = False
            print(t.pencolor(), "wins!")

screen.exitonclick()































