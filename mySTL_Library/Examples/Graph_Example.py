import tkinter as tk
from tkinter import ttk, messagebox
import heapq

# ==========================
# GRAPH CLASS
# ==========================
class Graph:
    def __init__(self):
        self.graph = {}

    def add_edge(self, u, v, w):
        if u not in self.graph:
            self.graph[u] = {}
        if v not in self.graph:
            self.graph[v] = {}
        self.graph[u][v] = w
        self.graph[v][u] = w  # Undirected graph

    def dijkstra(self, start, end):
        heap = [(0, start, [])]
        visited = set()
        while heap:
            (cost, node, path) = heapq.heappop(heap)
            if node in visited:
                continue
            path = path + [node]
            if node == end:
                return (cost, path)
            visited.add(node)
            for adj, w in self.graph.get(node, {}).items():
                if adj not in visited:
                    heapq.heappush(heap, (cost + w, adj, path))
        return (float('inf'), [])

# ==========================
# GRAPH DATA
# ==========================
g = Graph()
g.add_edge("Home", "Airport", 10)
g.add_edge("Home", "Mall", 5)
g.add_edge("Mall", "Airport", 15)
g.add_edge("Mall", "Office", 10)
g.add_edge("Airport", "Office", 20)

locations = list(g.graph.keys())

# ==========================
# GUI
# ==========================
root = tk.Tk()
root.title("🛺 InDrive Ride-Hailing Simulator")
root.geometry("800x500")
root.configure(bg="#121212")

title = tk.Label(root, text="🛺 InDrive Ride-Hailing Simulator",
                 font=("Consolas", 20, "bold"),
                 bg="#121212", fg="#00ffcc")
title.pack(pady=20)

frame = tk.Frame(root, bg="#1e1e1e")
frame.pack(pady=20)

tk.Label(frame, text="Source:", bg="#1e1e1e", fg="white", font=("Consolas", 12)).grid(row=0, column=0, padx=5, pady=5)
tk.Label(frame, text="Destination:", bg="#1e1e1e", fg="white", font=("Consolas", 12)).grid(row=1, column=0, padx=5, pady=5)

source_var = tk.StringVar()
dest_var = tk.StringVar()

source_combo = ttk.Combobox(frame, values=locations, textvariable=source_var, state="readonly", width=30)
dest_combo = ttk.Combobox(frame, values=locations, textvariable=dest_var, state="readonly", width=30)
source_combo.grid(row=0, column=1, padx=5, pady=5)
dest_combo.grid(row=1, column=1, padx=5, pady=5)

# ------------------- OUTPUT -------------------
output_box = tk.Text(root, height=10, width=80, bg="#1f1f1f", fg="white", font=("Consolas", 14))
output_box.pack(pady=20)
output_box.config(state="disabled")

# ------------------- FUNCTION -------------------
def calculate_route():
    src = source_var.get()
    dst = dest_var.get()
    if not src or not dst:
        messagebox.showerror("Error", "Please select both source and destination")
        return
    cost, path = g.dijkstra(src, dst)
    output_box.config(state="normal")
    output_box.delete("1.0", tk.END)
    if path:
        output_box.insert(tk.END, f"Optimal Route: {' → '.join(path)}\n")
        output_box.insert(tk.END, f"Total Distance: {cost} km\n")
        fare = cost * 5  # example fare calculation
        output_box.insert(tk.END, f"Estimated Fare: ${fare}")
    else:
        output_box.insert(tk.END, "No path found")
    output_box.config(state="disabled")

btn_style = {"font": ("Consolas", 12), "bg": "#1f1f1f", "fg": "white",
             "activebackground": "#00ffcc", "activeforeground": "black", "width": 20, "pady": 6}

tk.Button(root, text="Calculate Route", command=calculate_route, **btn_style).pack(pady=5)

root.mainloop()