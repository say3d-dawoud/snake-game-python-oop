from turtle import Screen
import time
from scoreboard import Scoreboard
from snake import Snake
from food import Food

# Screen setup
window= Screen()
window.setup(800,800)
window.bgcolor("black")
window.title("Snake Game")

# Objects
snake= Snake()
food= Food()
score= Scoreboard()

game_on=True
while game_on:
  
  # The snake's movement
  snake.move()
  time.sleep(0.075)
  window.listen()
  window.onkey(snake.up,"w")
  window.onkey(snake.down,"s")
  window.onkey(snake.right,"d")
  window.onkey(snake.left,"a")

  # Eating food
  if snake.head.distance(food) < 15:
    
    food_color=food.fillcolor()
    snake.extend(food_color)
    food.appear()
    score.increaseScore()

  # Game over
  if snake.head.xcor() > 1300 or snake.head.xcor() < -185 or snake.head.ycor() > 140 or snake.head.ycor() < -630:
    game_on = False
    score.game_over()

  for crash in snake.turtles[:-1]:
    if snake.head.distance(crash) < 10:
      game_on = False
      score.game_over()


window.exitonclick()
