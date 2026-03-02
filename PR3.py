from abc import ABC, abstractmethod
from math import radians, cos, sin
import matplotlib.pyplot as plt
import numpy as np
import keyboard

class Shape(ABC):
    def __init__(self, x, y, angle=0, scale=5):  # Збільшено масштабний фактор
        self._x = x  # координата X центра
        self._y = y  # координата Y центра
        self._angle = angle  # кут повороту
        self._scale = scale  # масштабний фактор
        self._visible = False  # фігура спочатку невидима

    @abstractmethod
    def draw(self, ax):
        pass

    def hide(self):
        self._visible = False
        print(f"Фігура прихована")

    def rotate(self, angle):
        self._angle += angle
        print(f"Фігура повернута на {angle} градусів. Поточний кут: {self._angle} градусів")

    def move(self, dx, dy):
        self._x += dx
        self._y += dy
        print(f"Фігура переміщена на вектор ({dx}, {dy}). Нова позиція: ({self._x}, {self._y})")

    def display(self, ax, points):
        if not self._visible:
            return
        rotated_points = []
        angle_rad = radians(self._angle)
        for px, py in points:
            rx = self._x + self._scale * (px * cos(angle_rad) - py * sin(angle_rad))
            ry = self._y + self._scale * (px * sin(angle_rad) + py * cos(angle_rad))
            rotated_points.append((rx, ry))
        rotated_points.append(rotated_points[0])  # замкнути фігуру
        xs, ys = zip(*rotated_points)
        ax.clear()
        ax.plot(xs, ys, marker='o')
        ax.set_xlim(-30, 30)
        ax.set_ylim(-30, 30)
        ax.grid()

class Triangle(Shape):
    def draw(self, ax):
        self._visible = True
        print(f"Малюємо трикутник в точці ({self._x}, {self._y}), повернутий на {self._angle} градусів, масштаб {self._scale}")
        points = [(0, 1), (-1, -1), (1, -1)]
        self.display(ax, points)

class Quadrilateral(Shape):
    def draw(self, ax):
        self._visible = True
        print(f"Малюємо чотирикутник в точці ({self._x}, {self._y}), повернутий на {self._angle} градусів, масштаб {self._scale}")
        points = [(-1, 1), (1, 1), (1, -1), (-1, -1)]
        self.display(ax, points)

class Polygon(Shape):
    def draw(self, ax):
        self._visible = True
        print(f"Малюємо багатокутник в точці ({self._x}, {self._y}), повернутий на {self._angle} градусів, масштаб {self._scale}")
        points = [(np.cos(theta), np.sin(theta)) for theta in np.linspace(0, 2*np.pi, 6, endpoint=False)]
        self.display(ax, points)

# Створюємо масив вказівників на абстрактний клас
shapes = [
    Triangle(0, 0),
    Quadrilateral(10, 5),
    Polygon(-5, 3)
]

current_shape = 0
fig, ax = plt.subplots()
plt.ion()

def switch_shape():
    global current_shape
    current_shape = (current_shape + 1) % len(shapes)
    shapes[current_shape].draw(ax)
    plt.draw()

keyboard.add_hotkey('F11', switch_shape)

# Початковий виклик малювання
switch_shape()
plt.show()

# Головний цикл для оновлення вікна без його закриття
while True:
    plt.pause(0.1)