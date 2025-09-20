import tkinter as tk
from tkinter import messagebox
import db
import students
import rooms
import fees

def main_dashboard():
    root = tk.Tk()
    root.title("Hostel Management System")
    root.geometry("600x400")

    tk.Label(root, text="🏨 Hostel Management System", font=("Arial", 18, "bold")).pack(pady=20)

    tk.Button(root, text="Manage Students", width=20, command=students.manage_students).pack(pady=10)
    tk.Button(root, text="Manage Rooms", width=20, command=rooms.manage_rooms).pack(pady=10)
    tk.Button(root, text="Manage Fees", width=20, command=fees.manage_fees).pack(pady=10)
    tk.Button(root, text="Exit", width=20, command=root.quit).pack(pady=10)

    root.mainloop()

if __name__ == "__main__":
    db.setup_database()
    main_dashboard()
