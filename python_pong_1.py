#   a123_apple_1.py
import turtle as trtl
import random as rand

#-----setup-----
#game is 800x600
wn = trtl.Screen()
wn.setup(width=1.0, height=1.0)
#initiate turtles
paddle1 = trtl.Turtle()
paddle2 = trtl.Turtle()
ball = trtl.Turtle()
scoreboard = trtl.Turtle()

#variables
inPlay = True
score1 = 0
score2 = 0
ballSpeed = 8
ballRotation = 0


#turtle setup
#shapes
paddle1.shape("square")
paddle2.shape("square")
ball.shape("circle")
scoreboard.hideturtle()
paddle1.shapesize(stretch_wid=3, stretch_len=.6)
paddle2.shapesize(stretch_wid=3, stretch_len=.6)
ball.shapesize(.8)
#penup all
paddle1.penup()
paddle2.penup()
scoreboard.penup()
#turtle locations
paddle1.goto(-350, 0)
paddle2.goto(350, 0)
ball.goto(0, 0)
scoreboard.goto(375, 400)
#-----functions----

def moveBall():
 global ballSpeed
 global ballRotation
 ball.forward(ballSpeed)
 ball.setheading(ballRotation)

def bounceBall():
    global ballRotation
    global ballSpeed
    ballRotation = 180 - ballRotation
    ballSpeed *= 1.1

def bouncePaddle1():
    global ballRotation
    global ballSpeed    
    ball.setheading(-abs(ballRotation))
    ball.speed(0)
    ball.goto(-330 ,ball.ycor())
    ball.speed(ballSpeed)
    if ballSpeed < 30:
        ballSpeed *= 1.1
    

def bouncePaddle2():
    global ballRotation
    global ballSpeed
    ballRotation = abs(ballRotation)
    ball.speed(0)
    ball.goto(330 ,ball.ycor())
    ball.speed(ballSpeed)
    if ballSpeed < 30:
        ballSpeed *= 1.1
    
def paddle1top():
    return paddle1.ycor() + 32

def paddle1bottom():
    return paddle1.ycor() - 32
def paddle2top():
    return paddle2.ycor() + 32

def paddle2bottom():
    return paddle2.ycor() - 32
    
def p1_up():
    paddle1.sety(paddle1.ycor() + 30)

def p1_down():
    paddle1.sety(paddle1.ycor() - 30)

def p2_up():
    paddle2.sety(paddle2.ycor() + 30)

def p2_down():
    paddle2.sety(paddle2.ycor() - 30)


# Game Starting
wn.listen()
wn.onkeypress(p1_up, "w")
wn.onkeypress(p1_down, "s")
wn.onkeypress(p2_up, "o")
wn.onkeypress(p2_down, "l")
startDir = rand.randint(0,1)
while inPlay:
   wn.update()

   moveBall()
   ballXCor = ball.xcor()
   
   ballYCor = ball.ycor()
   
   paddle1Cor = paddle1.ycor()
   
   paddle2Cor = paddle2.ycor()
   
   if (ballXCor >= 350 and ballYCor <= paddle2top() and ballYCor >= paddle2bottom()):
      bouncePaddle2()
   elif (ballXCor <= -350 and ballYCor <= paddle1top() and ballYCor >= paddle1bottom()):
      bouncePaddle1()

      
    



wn.mainloop()
