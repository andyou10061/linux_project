import turtle

screen = turtle.Screen()
screen.title("Turtle 绘图演示")
screen.bgcolor("black")
screen.colormode(255)

t = turtle.Turtle()
t.speed(0)
t.width(2)
t.hideturtle()

# 彩色螺旋花纹
for i in range(180):
    r = int(127 + 127 * (1 + __import__("math").sin(i / 20)) / 1)
    r = min(255, r)
    t.pencolor(r, (i * 3) % 256, 255 - (i * 2) % 256)
    t.forward(i * 2)
    t.left(91)

# 写文字
t.penup()
t.goto(0, -20)
t.pencolor("white")
t.write("Hello Turtle!", align="center", font=("Arial", 24, "bold"))

# 点击窗口关闭
screen.exitonclick()
