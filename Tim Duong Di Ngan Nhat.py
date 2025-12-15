import tkinter as tk
from tkinter import messagebox
import heapq
import math
import time

# ================= NODE =================
class Node:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.g = float('inf')
        self.h = 0
        self.f = float('inf')
        self.parent = None

    def __lt__(self, other):
        return self.f < other.f

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    def __hash__(self):
        return hash((self.x, self.y))


# ================= HEURISTIC =================
def manhattan(n1, n2):
    return abs(n1.x - n2.x) + abs(n1.y - n2.y)

def euclidean(n1, n2):
    return math.sqrt((n1.x - n2.x) ** 2 + (n1.y - n2.y) ** 2)


# ================= A* & AKT SOLVER =================
class PathFinding:
    DIRECTIONS = [(0,1),(1,0),(0,-1),(-1,0)]

    def __init__(self, R, C):
        self.R = R
        self.C = C
        self.grid = [[0]*C for _ in range(R)]

    def is_valid(self, x, y):
        return 0 <= x < self.R and 0 <= y < self.C and self.grid[x][y] == 0

    def solve(self, start, goal, algo, heuristic_type):
        start_time = time.time()

        start_node = Node(*start)
        goal_node = Node(*goal)

        heuristic = manhattan if heuristic_type == 1 else euclidean

        start_node.g = 0
        start_node.h = heuristic(start_node, goal_node)
        start_node.f = start_node.g + start_node.h if algo == 1 else start_node.h

        open_list = [start_node]
        closed = set()
        nodes = {(start_node.x, start_node.y): start_node}

        while open_list:
            current = heapq.heappop(open_list)

            if current == goal_node:
                path = []
                while current:
                    path.append((current.x, current.y))
                    current = current.parent
                return {
                    "path": path[::-1],
                    "nodes": len(closed),
                    "time": time.time() - start_time
                }

            closed.add(current)

            for dx, dy in self.DIRECTIONS:
                nx, ny = current.x + dx, current.y + dy
                if not self.is_valid(nx, ny):
                    continue

                if (nx, ny) not in nodes:
                    nodes[(nx, ny)] = Node(nx, ny)
                neighbor = nodes[(nx, ny)]

                new_g = current.g + 1
                if new_g < neighbor.g:
                    neighbor.g = new_g
                    neighbor.h = heuristic(neighbor, goal_node)
                    neighbor.f = neighbor.g + neighbor.h if algo == 1 else neighbor.h
                    neighbor.parent = current
                    heapq.heappush(open_list, neighbor)

        return None


# ================= GUI =================
class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Ứng dụng tìm đường A* và AKT")

        self.create_ui()

    def create_ui(self):
        frame = tk.Frame(self.root)
        frame.pack(padx=10, pady=10)

        labels = [
            "Số hàng (R):", "Số cột (C):",
            "Điểm bắt đầu (x,y):", "Điểm đích (x,y):"
        ]

        for i, text in enumerate(labels):
            tk.Label(frame, text=text, font=('Arial', 12)).grid(row=i, column=0, sticky='w')

        self.r_entry = tk.Entry(frame)
        self.c_entry = tk.Entry(frame)
        self.start_entry = tk.Entry(frame)
        self.goal_entry = tk.Entry(frame)

        self.r_entry.grid(row=0, column=1)
        self.c_entry.grid(row=1, column=1)
        self.start_entry.grid(row=2, column=1)
        self.goal_entry.grid(row=3, column=1)

        tk.Label(frame, text="Thuật toán:", font=('Arial',12)).grid(row=4, column=0, sticky='w')
        self.algo_var = tk.IntVar(value=1)
        tk.Radiobutton(frame, text="A*", variable=self.algo_var, value=1).grid(row=4, column=1, sticky='w')
        tk.Radiobutton(frame, text="AKT (Best-First)", variable=self.algo_var, value=2).grid(row=5, column=1, sticky='w')

        tk.Label(frame, text="Heuristic:", font=('Arial',12)).grid(row=6, column=0, sticky='w')
        self.h_var = tk.IntVar(value=1)
        tk.Radiobutton(frame, text="Manhattan", variable=self.h_var, value=1).grid(row=6, column=1, sticky='w')
        tk.Radiobutton(frame, text="Euclidean", variable=self.h_var, value=2).grid(row=7, column=1, sticky='w')

        tk.Button(frame, text="Bắt đầu tìm đường", font=('Arial',12),
                  command=self.run).grid(row=8, column=0, columnspan=2, pady=10)

        self.output = tk.Text(self.root, height=8, width=50)
        self.output.pack(padx=10, pady=5)

    def run(self):
        try:
            R = int(self.r_entry.get())
            C = int(self.c_entry.get())
            sx, sy = map(int, self.start_entry.get().split(','))
            gx, gy = map(int, self.goal_entry.get().split(','))

            solver = PathFinding(R, C)
            result = solver.solve((sx, sy), (gx, gy),
                                   self.algo_var.get(),
                                   self.h_var.get())

            self.output.delete(1.0, tk.END)

            if result:
                self.output.insert(tk.END, "✅ Tìm thấy đường đi!\n")
                self.output.insert(tk.END, f"Đường đi: {result['path']}\n")
                self.output.insert(tk.END, f"Số node đã duyệt: {result['nodes']}\n")
                self.output.insert(tk.END, f"Thời gian: {result['time']:.6f} giây\n")
            else:
                self.output.insert(tk.END, "❌ Không tìm thấy đường đi\n")

        except:
            messagebox.showerror("Lỗi", "Dữ liệu nhập không hợp lệ")


# ================= MAIN =================
if __name__ == "__main__":
    root = tk.Tk()
    App(root)
    root.mainloop()