import tkinter as tk
import random
from tkinter import messagebox

# ---------------- ZOMBIE NODE ----------------

class Zombie:
    def __init__(self, name, health, damage):
        self.name = name
        self.health = health
        self.damage = damage
        self.next = None


# ---------------- LINKED LIST ----------------

class ZombieWave:
    def __init__(self):
        self.head = None

    def add_zombie(self, name):
        health = random.randint(50, 150)
        damage = random.randint(5, 20)
        new_zombie = Zombie(name, health, damage)

        if not self.head:
            self.head = new_zombie
            return

        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = new_zombie

    def attack_zombie(self):
        if not self.head:
            return None

        zombie = self.head
        self.head = self.head.next
        return zombie

    def reverse_wave(self):
        prev = None
        current = self.head
        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        self.head = prev

    def clear_wave(self):
        self.head = None

    def display_wave(self):
        result = ""
        temp = self.head
        while temp:
            result += f"{temp.name}(HP:{temp.health}) → "
            temp = temp.next
        return result if result else "No Zombies"


# ---------------- GAME LOGIC ----------------

wave = ZombieWave()
player_health = 200
score = 0

# ---------------- GUI ----------------

root = tk.Tk()
root.title("🧟 Zombie Survival - Linked List Game")
root.geometry("750x600")
root.configure(bg="#121212")

title = tk.Label(root, text="🧟 Zombie Survival Battlefield",
                 font=("Arial", 22, "bold"),
                 bg="#121212", fg="#00ff99")
title.pack(pady=20)

stats_label = tk.Label(root, text="",
                       font=("Arial", 14),
                       bg="#121212", fg="white")
stats_label.pack(pady=10)

wave_label = tk.Label(root, text="Wave: Empty",
                      font=("Arial", 14),
                      bg="#121212", fg="#ff4444",
                      wraplength=700)
wave_label.pack(pady=20)

def update_display():
    stats_label.config(text=f"Player Health: {player_health}    Score: {score}")
    wave_label.config(text="Wave: " + wave.display_wave())

def spawn_zombie():
    name = "Zombie" + str(random.randint(1, 999))
    wave.add_zombie(name)
    update_display()

def attack():
    global player_health, score
    zombie = wave.attack_zombie()

    if not zombie:
        messagebox.showinfo("Info", "No zombies to attack!")
        return

    player_health -= zombie.damage
    score += 10

    if player_health <= 0:
        messagebox.showerror("Game Over", "You Died!")
        root.quit()

    update_display()

def reverse_wave():
    wave.reverse_wave()
    update_display()

def clear_wave():
    wave.clear_wave()
    update_display()

# Button Style
btn_style = {
    "font": ("Arial", 13),
    "bg": "#1f1f1f",
    "fg": "white",
    "activebackground": "#00ff99",
    "activeforeground": "black",
    "width": 20,
    "pady": 8
}

tk.Button(root, text="Spawn Zombie", command=spawn_zombie, **btn_style).pack(pady=5)
tk.Button(root, text="Attack First Zombie", command=attack, **btn_style).pack(pady=5)
tk.Button(root, text="Reverse Wave", command=reverse_wave, **btn_style).pack(pady=5)
tk.Button(root, text="Clear Wave", command=clear_wave, **btn_style).pack(pady=5)

update_display()
root.mainloop()