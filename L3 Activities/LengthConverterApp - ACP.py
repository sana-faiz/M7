import tkinter as tk
from tkinter import messagebox

# Event Handler Function
def convert_length():
    try:
        inches = float(entry.get())
        centimeters = inches * 2.54

        messagebox.showinfo(
            "Conversion Result",
            f"{inches} Inches = {centimeters:.2f} Centimeters"
        )

    except ValueError:
        messagebox.showerror(
            "Invalid Input",
            "Please enter a valid number!"
        )

# Main Window
window = tk.Tk()
window.title("Length Converter App")
window.geometry("350x200")

# Widgets
label = tk.Label(
    window,
    text="Enter Length in Inches:",
    font=("Arial", 12)
)
label.pack(pady=10)

entry = tk.Entry(window, width=20)
entry.pack(pady=5)

convert_btn = tk.Button(
    window,
    text="Convert to Centimeters",
    command=convert_length  # Event Handler
)
convert_btn.pack(pady=15)

window.mainloop()