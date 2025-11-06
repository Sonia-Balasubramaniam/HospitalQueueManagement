# 🏥 Hospital Patient Queue Management System (Enhanced GUI)
# Developed by: (Your Name)
# Department: CSE | Mini Project (Data Structures)
# Uses Linked Lists + Tkinter for User-Friendly Interface

import tkinter as tk
from tkinter import ttk, messagebox

# ==================================
# Linked List Data Structure Section
# ==================================
class PatientNode:
    def __init__(self, name, priority):
        self.name = name
        self.priority = priority
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def insert_priority(self, name, priority):
        new_node = PatientNode(name, priority)
        if not self.head or self.head.priority > priority:
            new_node.next = self.head
            self.head = new_node
            return
        current = self.head
        while current.next and current.next.priority <= priority:
            current = current.next
        new_node.next = current.next
        current.next = new_node

    def serve_patient(self):
        if not self.head:
            return None
        served = self.head
        self.head = self.head.next
        return served.name

    def display(self):
        temp = self.head
        result = []
        while temp:
            result.append(f"{temp.name} (P{temp.priority})")
            temp = temp.next
        return " → ".join(result) if result else "Empty"


# ==================================
# Hospital Backend Logic
# ==================================
class HospitalSystem:
    def __init__(self):
        self.departments = {
            "Emergency": LinkedList(),
            "Outpatient": LinkedList(),
            "Surgery": LinkedList(),
        }

    def add_patient(self, dept, name, priority):
        if not name.strip():
            return "Enter valid name!"
        if dept not in self.departments:
            return "Invalid department!"
        self.departments[dept].insert_priority(name, priority)
        return f"✅ {name} added to {dept} queue (Priority {priority})"

    def serve_patient(self, dept):
        if dept not in self.departments:
            return "Invalid department!"
        served = self.departments[dept].serve_patient()
        return f"🩺 Served patient: {served}" if served else "⚠ No patients in queue."

    def view_queues(self):
        text = ""
        for dept, queue in self.departments.items():
            text += f"📍 {dept} Queue:\n   {queue.display()}\n\n"
        return text.strip()


# ==================================
# GUI Section
# ==================================
class HospitalApp:
    def __init__(self, root):
        self.hospital = HospitalSystem()
        self.root = root
        self.root.title("🏥 Hospital Patient Queue Management System")
        self.root.geometry("900x650")
        self.root.config(bg="#f0f8ff")

        # -------------- HEADER ---------------
        header = tk.Label(
            root,
            text="🏥 Hospital Patient Queue Management System",
            bg="#1565c0",
            fg="white",
            font=("Helvetica", 20, "bold"),
            pady=10,
        )
        header.pack(fill="x")

        # -------------- MAIN FRAME ---------------
        main_frame = tk.Frame(root, bg="#e3f2fd", padx=15, pady=10)
        main_frame.pack(fill="both", expand=True)

        # LEFT PANEL (Form)
        left = tk.Frame(main_frame, bg="#bbdefb", bd=2, relief="ridge", padx=15, pady=10)
        left.pack(side="left", fill="y", padx=10, pady=10)

        tk.Label(left, text="👤 Add Patient", bg="#bbdefb", font=("Arial", 16, "bold")).pack(anchor="w")

        # Name
        tk.Label(left, text="Patient Name:", bg="#bbdefb", font=("Arial", 12)).pack(anchor="w", pady=5)
        self.name_entry = tk.Entry(left, width=25, font=("Arial", 12))
        self.name_entry.pack(pady=5)

        # Department
        tk.Label(left, text="Department:", bg="#bbdefb", font=("Arial", 12)).pack(anchor="w", pady=5)
        self.dept_var = tk.StringVar()
        dept_menu = ttk.Combobox(left, textvariable=self.dept_var, state="readonly", font=("Arial", 12))
        dept_menu["values"] = ["Emergency", "Outpatient", "Surgery"]
        dept_menu.current(0)
        dept_menu.pack(pady=5)

        # Priority
        tk.Label(left, text="Priority (1=High, 2=Med, 3=Low):", bg="#bbdefb", font=("Arial", 12)).pack(anchor="w", pady=5)
        self.priority_var = tk.IntVar(value=2)
        ttk.Spinbox(left, from_=1, to=3, textvariable=self.priority_var, width=5, font=("Arial", 12)).pack(pady=5)

        # Buttons
        tk.Button(left, text="➕ Add Patient", bg="#2e7d32", fg="white", font=("Arial", 12, "bold"),
                  width=20, command=self.add_patient).pack(pady=8)
        tk.Button(left, text="🩺 Serve Patient", bg="#1565c0", fg="white", font=("Arial", 12, "bold"),
                  width=20, command=self.serve_patient).pack(pady=8)
        tk.Button(left, text="📋 View All Queues", bg="#6a1b9a", fg="white", font=("Arial", 12, "bold"),
                  width=20, command=self.update_display).pack(pady=8)
        tk.Button(left, text="❌ Exit", bg="#c62828", fg="white", font=("Arial", 12, "bold"),
                  width=20, command=root.quit).pack(pady=8)

        # RIGHT PANEL (Display)
        right = tk.Frame(main_frame, bg="#e3f2fd", bd=2, relief="groove")
        right.pack(side="right", fill="both", expand=True, padx=10, pady=10)

        tk.Label(right, text="📊 Queue Status", bg="#e3f2fd", font=("Arial", 16, "bold")).pack(anchor="w", padx=10, pady=5)

        self.text_area = tk.Text(right, wrap="word", bg="white", fg="black", font=("Consolas", 11))
        self.text_area.pack(fill="both", expand=True, padx=10, pady=5)

        # Scrollbar
        scroll = tk.Scrollbar(self.text_area)
        scroll.pack(side="right", fill="y")
        self.text_area.config(yscrollcommand=scroll.set)
        scroll.config(command=self.text_area.yview)

        # STATUS BAR
        self.status = tk.Label(root, text="Ready", bg="#1565c0", fg="white", font=("Arial", 11), anchor="w")
        self.status.pack(fill="x", side="bottom")

        # Initial display
        self.update_display()

    # ================== EVENT HANDLERS ==================
    def add_patient(self):
        name = self.name_entry.get().strip()
        dept = self.dept_var.get()
        priority = self.priority_var.get()

        msg = self.hospital.add_patient(dept, name, priority)
        self.status.config(text=msg)
        messagebox.showinfo("Info", msg)
        self.name_entry.delete(0, "end")
        self.update_display()

    def serve_patient(self):
        dept = self.dept_var.get()
        msg = self.hospital.serve_patient(dept)
        self.status.config(text=msg)
        messagebox.showinfo("Serve Info", msg)
        self.update_display()

    def update_display(self):
        self.text_area.delete(1.0, "end")
        queues = self.hospital.view_queues()
        self.text_area.insert("end", queues)
        self.status.config(text="Queue view updated")


# ==================================
# Run the Application
# ==================================
if __name__ == "__main__":
    root = tk.Tk()
    app = HospitalApp(root)
    root.mainloop()
