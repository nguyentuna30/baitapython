import turtle

colors = ["red", "green", "blue"]

t = turtle.Turtle()
t.speed(0)
t.pensize(2)

radius = 100

for i in range(6):               # 6 vòng tròn xoay quanh tâm
    t.pencolor(colors[i % 3])    # lặp màu đỏ - xanh lá - xanh dương
    t.circle(radius)
    t.right(60)                  # xoay 60 độ cho vòng tiếp theo

turtle.done()
