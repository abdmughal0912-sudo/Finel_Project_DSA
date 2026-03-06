import tkinter as tk
from tkinter import filedialog, messagebox

# ==========================
# NODE CLASS (Character)
# ==========================

class CharNode:
    def __init__(self, char):
        self.char = char
        self.prev = None
        self.next = None

# ==========================
# DOUBLY LINKED LIST EDITOR
# ==========================

class TextEditorDLL:
    def __init__(self):
        self.head = None
        self.tail = None
        self.cursor = None  # Cursor points between nodes

    def insert(self, char):
        new_node = CharNode(char)

        if not self.head:
            self.head = self.tail = new_node
            self.cursor = new_node
            return

        if not self.cursor:
            # Insert at beginning
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node
            self.cursor = new_node
            return

        # Insert after cursor
        new_node.next = self.cursor.next
        new_node.prev = self.cursor

        if self.cursor.next:
            self.cursor.next.prev = new_node
        else:
            self.tail = new_node

        self.cursor.next = new_node
        self.cursor = new_node

    def delete(self):
        if not self.cursor:
            return

        temp = self.cursor

        if temp.prev:
            temp.prev.next = temp.next
        else:
            self.head = temp.next

        if temp.next:
            temp.next.prev = temp.prev
        else:
            self.tail = temp.prev

        self.cursor = temp.prev

    def move_left(self):
        if self.cursor:
            self.cursor = self.cursor.prev

    def move_right(self):
        if self.cursor and self.cursor.next:
            self.cursor = self.cursor.next

    def get_text(self):
        text = ""
        temp = self.head
        while temp:
            if temp == self.cursor:
                text += "|"  # Cursor Indicator
            text += temp.char
            temp = temp.next
        if self.cursor is None:
            text = "|" + text
        return text

    def clear(self):
        self.head = self.tail = self.cursor = None

    def load_text(self, content):
        self.clear()
        for ch in content:
            self.insert(ch)

# ==========================
# GUI SECTION
# ==========================

editor = TextEditorDLL()

root = tk.Tk()
root.title("📝 Linked List Text Editor")
root.geometry("900x600")
root.configure(bg="#121212")

title = tk.Label(root,
                 text="📝 Linked List Based Text Editor",
                 font=("Consolas", 22, "bold"),
                 bg="#121212",
                 fg="#00ffcc")
title.pack(pady=20)

display = tk.Text(root,
                  height=20,
                  width=100,
                  font=("Consolas", 14),
                  bg="#1e1e1e",
                  fg="white",
                  insertbackground="white")
display.pack(pady=10)

display.config(state="disabled")

# ==========================
# UPDATE DISPLAY
# ==========================

def refresh():
    display.config(state="normal")
    display.delete("1.0", tk.END)
    display.insert(tk.END, editor.get_text())
    display.config(state="disabled")

# ==========================
# KEYBOARD EVENTS
# ==========================

def key_pressed(event):
    if event.keysym == "BackSpace":
        editor.delete()
    elif event.keysym == "Left":
        editor.move_left()
    elif event.keysym == "Right":
        editor.move_right()
    elif len(event.char) == 1 and event.char.isprintable():
        editor.insert(event.char)

    refresh()

root.bind("<Key>", key_pressed)

# ==========================
# BUTTON FUNCTIONS
# ==========================

def save_file():
    file = filedialog.asksaveasfilename(defaultextension=".txt")
    if file:
        with open(file, "w") as f:
            content = editor.get_text().replace("|", "")
            f.write(content)
        messagebox.showinfo("Saved", "File Saved Successfully")

def load_file():
    file = filedialog.askopenfilename(filetypes=[("Text Files", "*.txt")])
    if file:
        with open(file, "r") as f:
            content = f.read()
        editor.load_text(content)
        refresh()

def clear_text():
    editor.clear()
    refresh()

# ==========================
# BUTTON STYLE
# ==========================

btn_style = {
    "font": ("Consolas", 12),
    "bg": "#1f1f1f",
    "fg": "white",
    "activebackground": "#00ffcc",
    "activeforeground": "black",
    "width": 20,
    "pady": 6
}

tk.Button(root, text="Save File", command=save_file, **btn_style).pack(pady=5)
tk.Button(root, text="Load File", command=load_file, **btn_style).pack(pady=5)
tk.Button(root, text="Clear Text", command=clear_text, **btn_style).pack(pady=5)

refresh()
root.mainloop()