from turtle import Turtle
import random


class Food(Turtle):
  def __init__(self):
    super().__init__()
    
    self.shape("circle")
    self.penup()
    self.shapesize(0.5,0.5)
    self.appear()
    
   
  # When snake eat the food
  def appear(self):
    colors=("red","yellow","purple","cyan","orange","gold","darkgreen","green","darkred","blue")
    self.color(random.choice(colors))
    Xpos= random.randint(-145,1295)
    Ypos= random.randint(-595,125)
    self.goto(Xpos,Ypos)


    
    
