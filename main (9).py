import turtle
pen = turtle.Turtle()

turn = ["cross"]

cells = [None,None,None,
         None,None,None,
         None,None,None]

pen.color("Blue")
pen.pensize(3)

screen = turtle.Screen()

screen.setup()

def draw_squre():
    for i in range(4):
        pen.forward(100)
        pen.left(90)
        pen.speed(0)
        
def draw_line():
    for i in range(3):
        draw_squre()
        pen.forward(100)

def draw_field():
    y = 100
    for i in range(3):
        pen.penup()
        pen.goto(-150, y)
        pen.pendown()
        draw_line()
        y -= 100
    

def draw_cross(x, y): 
    pen.color("Black")
    pen.penup()
    pen.goto(x, y)
    pen.pendown()
    pen.goto(x + 100, y + 100)
    pen.penup()
    pen.goto(x , y + 100)
    pen.pendown()
    pen.goto(x + 100, y)
    
def draw_circle(x, y):
    pen.color("Black")
    pen.speed(0)
    pen.penup()
    pen.goto(x + 50, y)
    pen.pendown()
    pen.circle(50)
    
def check_win(object:str):
    win = False
    if cells[0] == object and cells[1] == object and cells[2] == object:
        win = True
    if cells[3] == object and cells[4] == object and cells[5] == object:
        win = True
    if cells[6] == object and cells[7] == object and cells[8] == object:
        win = True
    
    if cells[0] == object and cells[3] == object and cells[6] == object:
        win = True
    if cells[1] == object and cells[4] == object and cells[7] == object:
        win = True
    if cells[2] == object and cells[5] == object and cells[8] == object:
        win = True
    
    if cells[0] == object and cells[4] == object and cells[8] == object:
        win = True
    if cells[2] == object and cells[4] == object and cells[6] == object:
        win = True
         
    if win == True:
        pen.penup()
        pen.goto(0, 220)
        pen.pendown()
        pen.write(f"{object} winning", align="center",font=("Time New Roman", 30))
              
def click(x, y):
    cell_x = None
    cell_y = None
    cell_index = 0
    if -150 < x < -50:
        cell_x = -150
        cell_index = 0
    elif -50 < x < 50:
        cell_x = -50
        cell_index = 1
    elif 50 < x < 150:
        cell_x = 50
        cell_index = 2

    if 100 < y < 200:
        cell_y = 100
    elif 0 < y < 100:
        cell_y = 0
        cell_index +=  3
    elif -100 < y < 0:
        cell_y = -100
        cell_index += 6    
        
        
    if cell_x != None and cell_y != None:
        if cells[cell_index] == None:
            if turn[0] == "cross":    
                draw_cross(cell_x, cell_y)
                
                cells[cell_index] = "cross"
                check_win("cross")
                turn[0] = "zero"
            else:
                draw_circle(cell_x, cell_y)
                cells[cell_index] = "zero"
                check_win("zero")
                turn[0] = "cross"
   
screen.onclick(click)
draw_field()
screen.mainloop() 