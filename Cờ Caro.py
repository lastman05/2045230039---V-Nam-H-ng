import tkinter as tk
from tkinter import messagebox
import random

SIZE = 3
board = [[None]*SIZE for _ in range(SIZE)]

root = tk.Tk()
root.title("Cờ Caro - Người vs Máy")

buttons = []

# Xem người chiến thắng
def check_win(p):
    for i in range(SIZE):
        if all(board[i][j] == p for j in range(SIZE)): return True
        if all(board[j][i] == p for j in range(SIZE)): return True

    if all(board[i][i] == p for i in range(SIZE)): return True
    if all(board[i][SIZE-1-i] == p for i in range(SIZE)): return True

    return False

# máy tự đánh
def ai_move():
    empty = [(i,j) for i in range(SIZE) for j in range(SIZE) if board[i][j] is None]
    if not empty: return
    i,j = random.choice(empty)
    board[i][j] = 'O'
    buttons[i][j].config(text='O')

    if check_win('O'):
        messagebox.showinfo("Kết quả", "Máy chiến thắng!")
        reset()

# người đánh
def click(i,j):
    if board[i][j] is not None:
        return

    board[i][j] = 'X'
    buttons[i][j].config(text='X')

    if check_win('X'):
        messagebox.showinfo("Kết quả", "Bạn chiến thắng!")
        reset()
        return

    ai_move()

# reset lại
def reset():
    for i in range(SIZE):
        for j in range(SIZE):
            board[i][j] = None
            buttons[i][j].config(text='')

# giao diện
for i in range(SIZE):
    row = []
    for j in range(SIZE):
        b = tk.Button(root, text='', width=6, height=3,
                      font=('Arial', 20),
                      command=lambda i=i,j=j: click(i,j))
        b.grid(row=i, column=j)
        row.append(b)
    buttons.append(row)

tk.Button(root, text="Chơi lại", font=('Arial',14),
          command=reset).grid(row=SIZE, column=0, columnspan=SIZE, pady=10)

root.mainloop()