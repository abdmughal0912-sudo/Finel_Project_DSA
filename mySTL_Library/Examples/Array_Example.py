import tkinter as tk
import random
from tkinter import messagebox

# Create main window
root = tk.Tk()
root.title("Memory Matching Game")
root.geometry("400x450")

# Card values (Array)
cards = ['A','A','B','B','C','C','D','D']
random.shuffle(cards)

buttons = []
first_click = None
second_click = None
matches = 0

# Button click function
def on_click(index):
    global first_click, second_click, matches

    buttons[index]["text"] = cards[index]
    buttons[index]["state"] = "disabled"

    if first_click is None:
        first_click = index
    elif second_click is None:
        second_click = index
        root.after(800, check_match)

def check_match():
    global first_click, second_click, matches

    if cards[first_click] == cards[second_click]:
        matches += 1
        if matches == 4:
            messagebox.showinfo("Winner!", "You Won The Game!")
    else:
        buttons[first_click]["text"] = ""
        buttons[second_click]["text"] = ""
        buttons[first_click]["state"] = "normal"
        buttons[second_click]["state"] = "normal"

    first_click = None
    second_click = None

# Create grid of buttons
frame = tk.Frame(root)
frame.pack(pady=20)

for i in range(8):
    btn = tk.Button(frame, text="", width=8, height=4,
                    command=lambda i=i: on_click(i))
    btn.grid(row=i//4, column=i%4, padx=5, pady=5)
    buttons.append(btn)

root.mainloop()