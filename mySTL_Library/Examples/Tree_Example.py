import tkinter as tk
from tkinter import messagebox

# ==========================
# TRIE NODE
# ==========================
class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end_of_word = False

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root
        for char in word.lower():
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end_of_word = True

    def search_prefix(self, prefix):
        node = self.root
        for char in prefix.lower():
            if char not in node.children:
                return []
            node = node.children[char]
        words = []
        self._dfs(node, prefix.lower(), words)
        return words

    def _dfs(self, node, prefix, words):
        if node.is_end_of_word:
            words.append(prefix)
        for char, child in node.children.items():
            self._dfs(child, prefix + char, words)

# ==========================
# GUI
# ==========================

trie = Trie()

# Preload some words
words_list = ["apple", "application", "app store", "banana", "bat", "batch", "ball", "cat", "cater", "dog"]
for word in words_list:
    trie.insert(word)

root = tk.Tk()
root.title("🔎 Smart Auto-Complete Search Engine")
root.geometry("800x600")
root.configure(bg="#121212")

title = tk.Label(root, text="🔎 Smart Auto-Complete Search Engine",
                 font=("Consolas", 20, "bold"),
                 bg="#121212", fg="#00ffcc")
title.pack(pady=20)

# ---------------- Search Entry ----------------
search_var = tk.StringVar()
search_entry = tk.Entry(root, textvariable=search_var,
                        font=("Consolas", 16),
                        bg="#1e1e1e", fg="white",
                        insertbackground="white", width=50)
search_entry.pack(pady=10)

# ---------------- Suggestions ----------------
suggestion_box = tk.Listbox(root,
                            font=("Consolas", 14),
                            bg="#1f1f1f", fg="white", width=50, height=10)
suggestion_box.pack(pady=10)

# ---------------- Functions ----------------
def update_suggestions(event=None):
    prefix = search_var.get()
    suggestion_box.delete(0, tk.END)
    if prefix:
        results = trie.search_prefix(prefix)
        for word in results:
            suggestion_box.insert(tk.END, word)

def select_suggestion(event):
    selected = suggestion_box.get(suggestion_box.curselection())
    search_var.set(selected)
    suggestion_box.delete(0, tk.END)

def add_word():
    word = search_var.get().strip()
    if word:
        trie.insert(word)
        messagebox.showinfo("Success", f"'{word}' added to dictionary")
        search_var.set("")
        update_suggestions()

search_entry.bind("<KeyRelease>", update_suggestions)
suggestion_box.bind("<<ListboxSelect>>", select_suggestion)

# ---------------- Buttons ----------------
btn_style = {"font": ("Consolas", 12),
             "bg": "#1f1f1f", "fg": "white",
             "activebackground": "#00ffcc",
             "activeforeground": "black", "width": 20, "pady": 6}

tk.Button(root, text="Add Word to Dictionary", command=add_word, **btn_style).pack(pady=5)

root.mainloop()