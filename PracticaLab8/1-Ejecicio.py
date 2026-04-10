import turtle

# Configuración inicial
t = turtle.Turtle()
t.speed(2)  # Velocidad del dibujo

# Dibujar un cuadrado (lados de 100 píxeles)
t.penup()
t.goto(-150, 0)  # Posición inicial para el cuadrado
t.pendown()
t.color("blue")
for _ in range(4):
    t.forward(100)
    t.right(90)

# Dibujar un rectángulo (lados de 150x80 píxeles)
t.penup()
t.goto(50, 0)  # Posición inicial para el rectángulo
t.pendown()
t.color("red")
for _ in range(2):
    t.forward(150)
    t.right(90)
    t.forward(80)
    t.right(90)

turtle.done()