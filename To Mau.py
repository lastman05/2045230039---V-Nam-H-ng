import tkinter as tk
from tkinter import messagebox

# đồ thị
N = 5
adj = {
    0: [1, 2],
    1: [0, 2, 3],
    2: [0, 1, 4],
    3: [1, 4],
    4: [2, 3]
}

color = [-1] * N

# kiểm tra màu
def safe(v, c):
    for u in adj[v]:
        if color[u] == c:
            return False
    return True

# quay lui
def solve(v, k):
    if v == N:
        return True
    for c in range(k):
        if safe(v, c):
            color[v] = c
            if solve(v + 1, k):
                return True
            color[v] = -1
    return False

# vẽ
def draw():
    canvas.delete("all")
    pos = [(100,100),(300,100),(200,200),(100,300),(300,300)]
    palette = ["red","blue","green","yellow"]

    for v in range(N):
        for u in adj[v]:
            if v < u:
                canvas.create_line(*pos[v], *pos[u])

    for i,(x,y) in enumerate(pos):
        c = "lightgray" if color[i]==-1 else palette[color[i]]
        canvas.create_oval(x-20,y-20,x+20,y+20,fill=c)
        canvas.create_text(x,y,text=f"V{i}")

# tô màu
def color_graph():
    try:
        k = int(entry.get())
    except:
        messagebox.showerror("Lỗi","Nhập số màu")
        return

    for i in range(N):
        color[i] = -1

    if not solve(0, k):
        messagebox.showinfo("Kết quả","Không tô được")
    draw()

# giao diện
root = tk.Tk()
root.title("Tô màu đồ thị")

canvas = tk.Canvas(root, width=400, height=400, bg="white")
canvas.pack()

frame = tk.Frame(root)
frame.pack()

tk.Label(frame, text="Số màu k:").grid(row=0,column=0)
entry = tk.Entry(frame, width=5)
entry.grid(row=0,column=1)

tk.Button(frame, text="Tô màu", command=color_graph).grid(row=0,column=2)

draw()
root.mainloop()