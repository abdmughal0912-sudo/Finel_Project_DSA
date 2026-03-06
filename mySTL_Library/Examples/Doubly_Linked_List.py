import tkinter as tk
from tkinter import messagebox
import datetime
import os

# ==========================
# PATIENT NODE (DLL)
# ==========================

class Patient:
    def __init__(self, pid, name, age, disease, priority):
        self.pid = pid
        self.name = name
        self.age = age
        self.disease = disease
        self.priority = priority
        self.date = datetime.datetime.now().strftime("%Y-%m-%d")
        self.prev = None
        self.next = None

# ==========================
# DOUBLY LINKED LIST
# ==========================

class HospitalDLL:
    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None

    # Insert Normal Patient
    def add_patient(self, patient):
        if not self.head:
            self.head = self.tail = self.current = patient
        else:
            self.tail.next = patient
            patient.prev = self.tail
            self.tail = patient

    # Emergency Insert at Head
    def emergency_insert(self, patient):
        if not self.head:
            self.head = self.tail = self.current = patient
        else:
            patient.next = self.head
            self.head.prev = patient
            self.head = patient

    # Delete Patient
    def delete_patient(self, pid):
        temp = self.head
        while temp:
            if temp.pid == pid:
                if temp.prev:
                    temp.prev.next = temp.next
                else:
                    self.head = temp.next

                if temp.next:
                    temp.next.prev = temp.prev
                else:
                    self.tail = temp.prev

                if self.current == temp:
                    self.current = self.head
                return True
            temp = temp.next
        return False

    # Search Patient
    def search_patient(self, pid):
        temp = self.head
        while temp:
            if temp.pid == pid:
                return temp
            temp = temp.next
        return None

    # Reverse List
    def reverse(self):
        current = self.head
        while current:
            current.prev, current.next = current.next, current.prev
            current = current.prev
        self.head, self.tail = self.tail, self.head

    # Count Patients
    def count(self):
        c = 0
        temp = self.head
        while temp:
            c += 1
            temp = temp.next
        return c

    # Display All
    def display(self):
        result = ""
        temp = self.head
        while temp:
            result += f"[{temp.pid}] {temp.name} ({temp.disease}) P:{temp.priority}\n"
            temp = temp.next
        return result if result else "No Patients"

    # Save to File
    def save_file(self):
        with open("patients.txt", "w") as f:
            temp = self.head
            while temp:
                f.write(f"{temp.pid},{temp.name},{temp.age},{temp.disease},{temp.priority}\n")
                temp = temp.next

    # Load from File
    def load_file(self):
        if not os.path.exists("patients.txt"):
            return
        with open("patients.txt", "r") as f:
            for line in f:
                pid, name, age, disease, priority = line.strip().split(",")
                self.add_patient(Patient(pid, name, age, disease, priority))

    # Clear All
    def clear(self):
        self.head = self.tail = self.current = None


# ==========================
# GUI PART
# ==========================

hospital = HospitalDLL()

root = tk.Tk()
root.title("Smart Hospital Management System")
root.geometry("900x700")
root.configure(bg="#121212")

title = tk.Label(root, text="🏥 Smart Hospital Management System",
                 font=("Arial", 22, "bold"),
                 bg="#121212", fg="#00ffcc")
title.pack(pady=20)

# ---------------- INPUT FRAME ----------------

frame = tk.Frame(root, bg="#1e1e1e")
frame.pack(pady=10)

labels = ["Patient ID", "Name", "Age", "Disease", "Priority"]
entries = {}

for i, text in enumerate(labels):
    tk.Label(frame, text=text, bg="#1e1e1e",
             fg="white", font=("Arial", 12)).grid(row=i, column=0, pady=5)
    e = tk.Entry(frame, bg="#2d2d2d",
                 fg="white", insertbackground="white")
    e.grid(row=i, column=1, pady=5)
    entries[text] = e

# ---------------- DISPLAY ----------------

display_box = tk.Text(root, height=15, width=100,
                      bg="#1f1f1f", fg="white")
display_box.pack(pady=20)

# ---------------- FUNCTIONS ----------------

def refresh_display():
    display_box.delete("1.0", tk.END)
    display_box.insert(tk.END, hospital.display())
    stats_label.config(text=f"Total Patients: {hospital.count()}")

def add_patient():
    pid = entries["Patient ID"].get()
    name = entries["Name"].get()
    age = entries["Age"].get()
    disease = entries["Disease"].get()
    priority = entries["Priority"].get()

    if not pid or not name:
        messagebox.showerror("Error", "Required fields missing")
        return

    p = Patient(pid, name, age, disease, priority)
    hospital.add_patient(p)
    refresh_display()

def emergency():
    pid = entries["Patient ID"].get()
    name = entries["Name"].get()
    age = entries["Age"].get()
    disease = entries["Disease"].get()
    priority = entries["Priority"].get()

    p = Patient(pid, name, age, disease, priority)
    hospital.emergency_insert(p)
    refresh_display()

def delete():
    pid = entries["Patient ID"].get()
    if hospital.delete_patient(pid):
        messagebox.showinfo("Success", "Patient Removed")
    else:
        messagebox.showerror("Error", "Patient Not Found")
    refresh_display()

def reverse():
    hospital.reverse()
    refresh_display()

def save():
    hospital.save_file()
    messagebox.showinfo("Saved", "Data Saved Successfully")

def load():
    hospital.load_file()
    refresh_display()

def clear():
    hospital.clear()
    refresh_display()

# ---------------- BUTTONS ----------------

btn_style = {"bg": "#1f1f1f", "fg": "white",
             "font": ("Arial", 12), "width": 20}

tk.Button(root, text="Add Patient", command=add_patient, **btn_style).pack(pady=3)
tk.Button(root, text="Emergency Insert", command=emergency, **btn_style).pack(pady=3)
tk.Button(root, text="Delete Patient", command=delete, **btn_style).pack(pady=3)
tk.Button(root, text="Reverse Order", command=reverse, **btn_style).pack(pady=3)
tk.Button(root, text="Save to File", command=save, **btn_style).pack(pady=3)
tk.Button(root, text="Load from File", command=load, **btn_style).pack(pady=3)
tk.Button(root, text="Clear All", command=clear, **btn_style).pack(pady=3)

stats_label = tk.Label(root, text="Total Patients: 0",
                       bg="#121212", fg="#00ffcc",
                       font=("Arial", 14))
stats_label.pack(pady=10)

refresh_display()
root.mainloop()