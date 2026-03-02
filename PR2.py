import tkinter as tk
from tkinter import ttk
import random

class ClickCounterButton(tk.Button):
    def __init__(self, master=None, **kwargs):
        super().__init__(master, **kwargs)
        self.click_count = 0
        self.config(text=f'Натискання: {self.click_count}', command=self.on_click)
    
    def on_click(self):
        self.click_count += 1
        self.config(text=f'Натискання: {self.click_count}')

class CustomGrid(tk.Frame):
    def __init__(self, master=None, rows=5, cols=5):
        super().__init__(master)
        self.rows, self.cols = rows, cols
        self.font_size = 12
        
        self.cells = [[tk.Label(self, text='', borderwidth=1, relief="solid", font=("Arial", self.font_size), width=5, height=2)
                       for _ in range(cols)] for _ in range(rows)]
        
        for r in range(rows):
            for c in range(cols):
                self.cells[r][c].grid(row=r, column=c, sticky='nsew')
                self.cells[r][c].bind('<Button-1>', lambda e, row=r, col=c: self.toggle_font_size(row, col))
        
        self.bind_all('<F11>', self.fill_random)
        self.bind_all('<Escape>', self.clear_grid)
    
    def fill_random(self, event=None):
        for r in range(self.rows):
            for c in range(self.cols):
                self.cells[r][c].config(text=str(random.randint(0, 20)))
    
    def clear_grid(self, event=None):
        for r in range(self.rows):
            for c in range(self.cols):
                self.cells[r][c].config(text='')
    
    def toggle_font_size(self, row, col):
        label = self.cells[row][col]
        current_size = label.cget('font').split()[1]
        new_size = int(current_size) * 2 if int(current_size) == self.font_size else self.font_size
        label.config(font=("Arial", new_size))

# Створення вікна
root = tk.Tk()
root.title("Tkinter Grid Example")

# Додавання кнопки лічильника
click_button = ClickCounterButton(root)
click_button.pack(pady=10)

# Додавання таблиці
grid = CustomGrid(root)
grid.pack()

root.mainloop()
