import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import random, os

class StudentApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Grading System")
        self.root.geometry("700x600")
        self.root.config(bg="#20232a")

        self.photo_path = None
        
        title = tk.Label(root, text="Student Grading System", font=("Arial", 20, "bold"), fg="white", bg="#20232a")
        title.pack(pady=10)

        frame = tk.Frame(root, bg="#282c34")
        frame.pack(pady=10, padx=20, fill="x")

        tk.Label(frame, text="Student Name:", fg="white", bg="#282c34").grid(row=0, column=0, padx=10, pady=5, sticky='w')
        tk.Label(frame, text="Age:", fg="white", bg="#282c34").grid(row=1, column=0, padx=10, pady=5, sticky='w')
        tk.Label(frame, text="Roll Number:", fg="white", bg="#282c34").grid(row=2, column=0, padx=10, pady=5, sticky='w')

        self.name_entry = tk.Entry(frame, width=30)
        self.age_entry = tk.Entry(frame, width=30)
        self.roll_entry = tk.Entry(frame, width=30)

        self.name_entry.grid(row=0, column=1, pady=5)
        self.age_entry.grid(row=1, column=1, pady=5)
        self.roll_entry.grid(row=2, column=1, pady=5)

        self.photo_label = tk.Label(root, bg="#20232a")
        self.photo_label.pack(pady=10)

        tk.Button(root, text="Generate Report", command=self.generate_report, bg="green", fg="white", font=("Arial", 12)).pack(pady=10)
        
        self.output_text = tk.Text(root, height=12, width=70, bg="#1e1e1e", fg="white")
        self.output_text.pack(pady=10)

        tk.Button(root, text="Save Report", command=self.save_report, bg="blue", fg="white").pack(pady=5)

    def choose_random_photo(self):
        # ✅ Path to "photos" folder inside same project directory
        folder = os.path.join(os.path.dirname(__file__), "photos")

        try:
            photos = os.listdir(folder)
        except FileNotFoundError:
            messagebox.showerror("Error", "❌ 'photos' folder not found!\nCreate a folder named 'photos' next to your code file.")
            return

        if not photos:
            messagebox.showwarning("Warning", "⚠️ No photos inside 'photos' folder!")
            return

        pic = random.choice(photos)
        self.photo_path = os.path.join(folder, pic)

        img = Image.open(self.photo_path)
        img = img.resize((150, 150))
        img = ImageTk.PhotoImage(img)
        self.photo_label.config(image=img)
        self.photo_label.image = img

    def generate_report(self):
        name = self.name_entry.get()
        age = self.age_entry.get()
        roll = self.roll_entry.get()

        if not name or not age or not roll:
            messagebox.showwarning("Input Error", "Please fill all fields")
            return

        self.choose_random_photo()

        marks = [random.choice([45,67,89,34,23,78,90,56]) for _ in range(7)]
        subs = ["First Language","Second Language","Third Language","Math","Geography","History","Science"]

        total = sum(marks)
        percent = total / 7

        if percent >= 90: grade = "A+"
        elif percent >= 80: grade = "A"
        elif percent >= 70: grade = "B+"
        elif percent >= 60: grade = "B"
        elif percent >= 50: grade = "C"
        else: grade = "F"
        
        report = f"""
========== REPORT CARD ==========
Name : {name}
Age : {age}
Roll No : {roll}

Marks:
"""
        for sub, mk in zip(subs, marks):
            report += f"{sub} : {mk}\n"

        report += f"""
Total Marks: {total}/700
Percentage: {percent:.2f}%
Grade: {grade}
=================================
"""

        self.output_text.delete("1.0", tk.END)
        self.output_text.insert(tk.END, report)

        self.saved_report = report

    def save_report(self):
        if hasattr(self, "saved_report"):
            filename = f"{self.name_entry.get()}.txt"
            with open(filename, "w") as f:
                f.write(self.saved_report)
            messagebox.showinfo("Success", f"✅ Report Saved as {filename}")
        else:
            messagebox.showerror("Error", "Generate report first!")

root = tk.Tk()
app = StudentApp(root)
root.mainloop()
