from turtle import Turtle , Screen


window= Screen()
window.tracer(0)

class Snake:
  def __init__(self):
    self.turtles=[]
    self.postions=[(-40,0),(-20,0),(0,0)]
    self.CreateSnake()
    self.head = self.turtles[-1]
    
    
  def CreateSnake(self):
    for x in range(len(self.postions)):
      new_turtle=Turtle("square")
      new_turtle.color("white")
      new_turtle.penup()
      new_turtle.goto(self.postions[x])
      self.turtles.append(new_turtle)
      
    self.turtles[-1].color("white")
    self.turtles[-1].penup() 
    
  def move(self):
    for i in range(len(self.turtles)-1):
      self.turtles[i].goto(self.turtles[i+1].pos())
      
    self.head.forward(20)  
    window.update()

  # When snake eat the food
  def extend(self, new_segment_color):
    new_segment = Turtle("square")
    new_segment.color(new_segment_color)
    new_segment.penup()
    new_segment.goto(self.turtles[0].pos())
    self.turtles.insert(0,new_segment)

  # Snake's movement  
  def up(self):
    self.head.setheading(90)

  def left(self):
    self.head.setheading(180)

  def right(self):
    self.head.setheading(0)

  def down(self):
    self.head.setheading(270)

  