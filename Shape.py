import turtle
class Shape:
    def __init__(self, x, y, shape, color):
        self.shape  = turtle.Turtle()
        self.shape.penup()
        self.shape.hideturtle()
        self.shape.speed(0)
        self.shape.goto(x,y)
        self.shape.color(color)
        self.shape.shape(shape)
        self.shape.shapesize(2,2)
        
        
    def move(self):
        self.shape.sety(self.shape.ycor() - 20)
    
    def hide(self):
        self.shape.hideturtle()
    
    def show(self):
        self.shape.showturtle()
        
# class Shape(turtle.Turtle):
#     def __init__(self, x, y, shape, color):
#         super().__init__()
#         self.penup()
#         self.hideturtle()
#         self.speed(0)
#         self.goto(x, y)
#         self.color(color)
#         self.shape(shape)
#         self.shapesize(2, 2)