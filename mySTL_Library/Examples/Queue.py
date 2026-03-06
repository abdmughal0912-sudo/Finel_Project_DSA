import tkinter as tk
from tkinter import messagebox

# ==========================
# QUEUE NODE
# ==========================

class Patient:
    def __init__(self, name, age, disease):
        self.name = name
        self.age = age
        self.disease = disease
        self.next = None

# ==========================
# QUEUE IMPLEMENTATION (Singly Linked List)
# ==========================

class Queue:
    def __init__(self):
        self.front = None
        self.rear = None
        self.count = 0

    def enqueue(self, patient):
        if not self.rear:
            self.front = self.rear = patient
        else:
            self.rear.next = patient
            self.rear = patient
        self.count += 1

    def dequeue(self):
        if not self.front:
            return None
        temp = self.front
        self.front = self.front.next
        if self.front is None:
            self.rear = None
        temp.next = None
        self.count -= 1
        return temp

    def peek(self):
        return self.front

    def is_empty(self):
        return self.front is None

    def display(self):
        result = ""
        temp = self.front
        while temp:
            result += f"{temp.name} ({temp.age}, {temp.disease}) → "
            temp = temp.next
        return result + "None" if result else "Queue is empty"

    def clear(self):
        self.front = self.rear = None
        self.count = 0

# ==========================
# GUI PART
# ==========================

hospital_queue = Queue()

root = tk.Tk()
root.title("🏥 Emergency Room Queue Simulator")
root.geometry("800x600")
root.configure(bg="#121212")

title = tk.Label(root, text="🏥 Emergency Room Queue Simulator",
                 font=("Arial", 20, "bold"),
                 bg="#121212", fg="#00ffcc")
title.pack(pady=20)

# ---------------- Input Frame ----------------
frame = tk.Frame(root, bg="#1e1e1e")
frame.pack(pady=10)

labels = ["Name", "Age", "Disease"]
entries = {}

for i, text in enumerate(labels):
    tk.Label(frame, text=text, bg="#1e1e1e", fg="white", font=("Arial", 12)).grid(row=i, column=0, pady=5)
    e = tk.Entry(frame, bg="#2d2d2d", fg="white", insertbackground="white")
    e.grid(row=i, column=1, pady=5)
    entries[text] = e

# ---------------- Display ----------------
display_box = tk.Text(root, height=15, width=80, bg="#1f1f1f", fg="white")
display_box.pack(pady=20)

# ---------------- Functions ----------------
def refresh_display():
    display_box.delete("1.0", tk.END)
    display_box.insert(tk.END, hospital_queue.display())
    stats_label.config(text=f"Total Patients: {hospital_queue.count}")

def add_patient():
    name = entries["Name"].get()
    age = entries["Age"].get()
    disease = entries["Disease"].get()
    if not name or not age:
        messagebox.showerror("Error", "Please enter name and age")
        return
    patient = Patient(name, age, disease)
    hospital_queue.enqueue(patient)
    refresh_display()
    for e in entries.values():
        e.delete(0, tk.END)

def serve_patient():
    patient = hospital_queue.dequeue()
    if patient:
        messagebox.showinfo("Patient Served", f"Serving {patient.name}")
    else:
        messagebox.showwarning("Queue Empty", "No patients in queue")
    refresh_display()

def peek_patient():
    patient = hospital_queue.peek()
    if patient:
        messagebox.showinfo("Next Patient", f"Next: {patient.name} ({patient.age}, {patient.disease})")
    else:
        messagebox.showwarning("Queue Empty", "No patients in queue")

def clear_queue():
    hospital_queue.clear()
    refresh_display()

# ---------------- Buttons ----------------
btn_style = {"bg": "#1f1f1f", "fg": "white", "font": ("Arial", 12), "width": 20, "pady": 6}

tk.Button(root, text="Add Patient (Enqueue)", command=add_patient, **btn_style).pack(pady=5)
tk.Button(root, text="Serve Next Patient (Dequeue)", command=serve_patient, **btn_style).pack(pady=5)
tk.Button(root, text="Peek Next Patient", command=peek_patient, **btn_style).pack(pady=5)
tk.Button(root, text="Clear Queue", command=clear_queue, **btn_style).pack(pady=5)

stats_label = tk.Label(root, text="Total Patients: 0", bg="#121212", fg="#00ffcc", font=("Arial", 14))
stats_label.pack(pady=10)

refresh_display()
root.mainloop()