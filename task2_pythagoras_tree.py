import turtle
import math


def draw_square(t, size):
    for _ in range(4):
        t.forward(size)
        t.left(90)


def pythagoras_tree(t, size, level):
    if level == 0:
        return

    # поточний квадрат
    draw_square(t, size)

    # піднятись на верх квадрата
    t.forward(size)
    t.left(45)

    new_size = size / math.sqrt(2)

    # ліва гілка
    pythagoras_tree(t, new_size, level - 1)

    # перейти до правої гілки
    t.right(90)
    t.penup()
    t.forward(new_size)
    t.pendown()

    # права гілка
    pythagoras_tree(t, new_size, level - 1)

    # повернутись назад у вихідну точку/орієнтацію
    t.penup()
    t.backward(new_size)
    t.pendown()
    t.left(45)
    t.backward(size)
    t.right(90)


def main():
    level = int(input("Рівень рекурсії (0-10 рекомендовано): "))

    screen = turtle.Screen()
    screen.title("Pythagoras Tree")

    t = turtle.Turtle()
    t.speed(0)

    t.penup()
    t.goto(0, -250)
    t.pendown()
    t.left(90)

    pythagoras_tree(t, 120, level)

    t.hideturtle()
    screen.mainloop()


if __name__ == "__main__":
    main()
