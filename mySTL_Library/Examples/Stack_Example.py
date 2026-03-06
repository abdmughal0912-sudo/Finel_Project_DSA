import tkinter as tk
from tkinter import messagebox
import math
import time

# ------------------ Stack Class ------------------ #
class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if self.items:
            return self.items.pop()
        return None

    def peek(self):
        if self.items:
            return self.items[-1]
        return None

    def is_empty(self):
        return len(self.items) == 0

    def get_stack(self):
        return list(reversed(self.items))  # Top first

# ------------------ Advanced Calculator ------------------ #
class AdvancedCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Advanced Stack-Based Calculator")
        self.root.geometry("700x600")

        # ------------------ Themes ------------------ #
        self.themes = {
            "Dark": {"bg": "#1e1e1e", "fg": "#00ffff"},
            "Neon": {"bg": "#000000", "fg": "#39ff14"},
            "Classic": {"bg": "#f0f0f0", "fg": "#000000"}
        }
        self.current_theme = "Dark"

        self.root.configure(bg=self.themes[self.current_theme]["bg"])

        # ------------------ Input ------------------ #
        tk.Label(root, text="Enter Expression (Infix / Prefix / Postfix)", 
                 font=("Helvetica", 14), bg=self.themes[self.current_theme]["bg"], fg=self.themes[self.current_theme]["fg"]).pack(pady=10)
        self.entry = tk.Entry(root, font=("Helvetica", 16), width=40)
        self.entry.pack(pady=10)

        # ------------------ Buttons ------------------ #
        btn_frame = tk.Frame(root, bg=self.themes[self.current_theme]["bg"])
        btn_frame.pack(pady=10)
        tk.Button(btn_frame, text="Evaluate", font=("Helvetica", 14), bg="#00bfff", fg="white", command=self.evaluate_expression).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="Clear History", font=("Helvetica", 14), bg="#ff5555", fg="white", command=self.clear_history).grid(row=0, column=1, padx=5)
        tk.Button(btn_frame, text="Change Theme", font=("Helvetica", 14), bg="#ffaa00", fg="white", command=self.change_theme).grid(row=0, column=2, padx=5)

        # ------------------ Stack Display ------------------ #
        tk.Label(root, text="Stack (Top -> Bottom)", font=("Helvetica", 14, "bold"), bg=self.themes[self.current_theme]["bg"], fg="#00ffff").pack(pady=5)
        self.stack_display = tk.Text(root, height=10, width=50, font=("Helvetica", 14))
        self.stack_display.pack(pady=5)
        self.stack_display.configure(state="disabled", bg="#2e2e2e", fg="white")

        # ------------------ Result ------------------ #
        self.result_label = tk.Label(root, text="Result: ", font=("Helvetica", 16, "bold"), bg=self.themes[self.current_theme]["bg"], fg="#00ff00")
        self.result_label.pack(pady=10)

        # ------------------ History ------------------ #
        tk.Label(root, text="History", font=("Helvetica", 14, "bold"), bg=self.themes[self.current_theme]["bg"], fg="#ff69b4").pack(pady=5)
        self.history_display = tk.Text(root, height=8, width=50, font=("Helvetica", 12))
        self.history_display.pack(pady=5)
        self.history_display.configure(state="disabled", bg="#2e2e2e", fg="white")

        self.stack = Stack()

    # ------------------ Theme ------------------ #
    def change_theme(self):
        themes = list(self.themes.keys())
        idx = themes.index(self.current_theme)
        self.current_theme = themes[(idx+1)%len(themes)]
        theme = self.themes[self.current_theme]
        self.root.configure(bg=theme["bg"])
        self.stack_display.configure(bg="#2e2e2e", fg=theme["fg"])
        self.history_display.configure(bg="#2e2e2e", fg=theme["fg"])
        self.result_label.configure(bg=theme["bg"], fg="#00ff00")

    # ------------------ Display Stack ------------------ #
    def display_stack(self):
        self.stack_display.configure(state="normal")
        self.stack_display.delete(1.0, tk.END)
        for item in self.stack.get_stack():
            self.stack_display.insert(tk.END, f"{item}\n")
        self.stack_display.configure(state="disabled")
        self.root.update()
        time.sleep(0.3)  # Step-by-step animation

    # ------------------ Evaluate Expression ------------------ #
    def evaluate_expression(self):
        expr = self.entry.get()
        if not expr:
            messagebox.showerror("Error", "Enter an expression")
            return

        self.stack = Stack()
        self.result_label.config(text="Result: ")
        try:
            # Convert infix to postfix using stack
            postfix = self.infix_to_postfix(expr)
            result = self.evaluate_postfix(postfix)
            self.result_label.config(text=f"Result: {result}")

            # Add to history
            self.history_display.configure(state="normal")
            self.history_display.insert(tk.END, f"{expr} = {result}\n")
            self.history_display.configure(state="disabled")

        except Exception as e:
            messagebox.showerror("Error", str(e))

    # ------------------ Clear History ------------------ #
    def clear_history(self):
        self.history_display.configure(state="normal")
        self.history_display.delete(1.0, tk.END)
        self.history_display.configure(state="disabled")

    # ------------------ Helper Functions ------------------ #
    def precedence(self, op):
        if op in ('+', '-'): return 1
        if op in ('*', '/'): return 2
        if op == '^': return 3
        return 0

    def is_operator(self, c):
        return c in "+-*/^"

    def infix_to_postfix(self, expression):
        stack = Stack()
        output = []
        tokens = expression.replace('(', ' ( ').replace(')', ' ) ').split()
        for token in tokens:
            if token.isnumeric() or self.is_float(token):
                output.append(token)
            elif token == '(':
                stack.push(token)
            elif token == ')':
                while not stack.is_empty() and stack.peek() != '(':
                    output.append(stack.pop())
                stack.pop()
            elif self.is_operator(token):
                while not stack.is_empty() and self.precedence(stack.peek()) >= self.precedence(token):
                    output.append(stack.pop())
                stack.push(token)
            elif token in ['sin','cos','tan','sqrt','pow']:
                stack.push(token)
            else:
                raise ValueError(f"Unknown token {token}")
            self.stack = stack
            self.display_stack()
        while not stack.is_empty():
            output.append(stack.pop())
            self.display_stack()
        return output

    def is_float(self, s):
        try:
            float(s)
            return True
        except:
            return False

    def evaluate_postfix(self, tokens):
        stack = Stack()
        for token in tokens:
            if token.isnumeric() or self.is_float(token):
                stack.push(float(token))
            elif token in ['+', '-', '*', '/', '^']:
                b = stack.pop()
                a = stack.pop()
                if token == '+': stack.push(a+b)
                elif token == '-': stack.push(a-b)
                elif token == '*': stack.push(a*b)
                elif token == '/': stack.push(a/b)
                elif token == '^': stack.push(a**b)
            elif token in ['sin','cos','tan','sqrt','pow']:
                if token == 'pow':
                    b = stack.pop()
                    a = stack.pop()
                    stack.push(math.pow(a,b))
                else:
                    a = stack.pop()
                    if token == 'sin': stack.push(math.sin(a))
                    elif token == 'cos': stack.push(math.cos(a))
                    elif token == 'tan': stack.push(math.tan(a))
                    elif token == 'sqrt': stack.push(math.sqrt(a))
            else:
                raise ValueError(f"Unknown operator {token}")
            self.stack = stack
            self.display_stack()
        return stack.pop()

# ------------------ Run Program ------------------ #
if __name__ == "__main__":
    root = tk.Tk()
    calc = AdvancedCalculator(root)
    root.mainloop()