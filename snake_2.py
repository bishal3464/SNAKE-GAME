
import turtle
import time
import random
import winsound   # sound (Windows only)

# game variables
delay = 0.1
score = 0
highest_score = 0
game_started = False

bodies = []

# colors for snake (RGB effect)
colors = ["#00f5ff", "#39ff14", "#ff2e63", "#8a2be2", "#ffff00"]

# screen
screen = turtle.Screen()
screen.title("Snake Game 🐍")
screen.bgcolor("#0f0f0f")
screen.setup(width=600, height=600)
screen.tracer(0)

# draw grid
grid = turtle.Turtle()
grid.hideturtle()
grid.speed(0)
grid.color("#1a1a1a")

for i in range(-300, 300, 20):
    grid.penup()
    grid.goto(i, -300)
    grid.pendown()
    grid.goto(i, 300)

for i in range(-300, 300, 20):
    grid.penup()
    grid.goto(-300, i)
    grid.pendown()
    grid.goto(300, i)

# snake head
head = turtle.Turtle()
head.speed(0)
head.shape("square")
head.color(colors[0])
head.penup()
head.goto(0, 0)
head.direction = "stop"

# food
food = turtle.Turtle()
food.speed(0)
food.shape("circle")
food.color("#ff2e63")
food.penup()
food.goto(0, 100)

# text
sb = turtle.Turtle()
sb.hideturtle()
sb.penup()
sb.goto(0, 0)
sb.color("#39ff14")

def show_start():
    sb.clear()
    sb.write("SNAKE GAME 🐍\nPress ENTER to Start",
             align="center", font=("Arial", 20, "bold"))

def show_game_over():
    winsound.Beep(400, 500)  # game over sound
    sb.clear()
    sb.write(f"GAME OVER 💀\nScore: {score}\nPress R to Restart",
             align="center", font=("Arial", 18, "bold"))

def update_score():
    sb.clear()
    sb.goto(-280, 260)
    sb.write(f"Score: {score} | Highest Score: {highest_score}",
             font=("Arial", 14, "bold"))

# movement
def move_up():
    if head.direction != "down":
        head.direction = "up"

def move_down():
    if head.direction != "up":
        head.direction = "down"

def move_left():
    if head.direction != "right":
        head.direction = "left"

def move_right():
    if head.direction != "left":
        head.direction = "right"

def move():
    if head.direction == "up":
        head.sety(head.ycor() + 20)
    if head.direction == "down":
        head.sety(head.ycor() - 20)
    if head.direction == "left":
        head.setx(head.xcor() - 20)
    if head.direction == "right":
        head.setx(head.xcor() + 20)

# start
def start_game():
    global game_started
    game_started = True
    update_score()

# restart
def restart_game():
    global score, delay, bodies, game_started

    head.goto(0, 0)
    head.direction = "stop"

    for seg in bodies:
        seg.goto(1000, 1000)

    bodies.clear()
    score = 0
    delay = 0.1
    game_started = True

    update_score()

# keyboard
screen.listen()
screen.onkeypress(move_up, "Up")
screen.onkeypress(move_down, "Down")
screen.onkeypress(move_left, "Left")
screen.onkeypress(move_right, "Right")
screen.onkeypress(start_game, "Return")
screen.onkeypress(restart_game, "r")

show_start()

color_index = 0

# main loop
while True:
    screen.update()

    if game_started:

        # border
        if head.xcor() > 290:
            head.setx(-290)
        if head.xcor() < -290:
            head.setx(290)
        if head.ycor() > 290:
            head.sety(-290)
        if head.ycor() < -290:
            head.sety(290)

        # food collision
        if head.distance(food) < 20:
            winsound.Beep(1000, 100)  # eat sound

            x = random.randint(-280, 280)
            y = random.randint(-280, 280)
            food.goto(x, y)

            # new body
            body = turtle.Turtle()
            body.speed(0)
            body.shape("square")
            body.penup()

            # color change
            color_index = (color_index + 1) % len(colors)
            body.color(colors[color_index])

            bodies.append(body)

            score += 10
            delay = max(0.05, delay - 0.002)

            if score > highest_score:
                highest_score = score

            update_score()

        # move body
        for i in range(len(bodies)-1, 0, -1):
            x = bodies[i-1].xcor()
            y = bodies[i-1].ycor()
            bodies[i].goto(x, y)

        if len(bodies) > 0:
            bodies[0].goto(head.xcor(), head.ycor())

        move()

        # collision
        for segment in bodies:
            if segment.distance(head) < 20:
                game_started = False
                show_game_over()

    time.sleep(delay)

screen.mainloop()

