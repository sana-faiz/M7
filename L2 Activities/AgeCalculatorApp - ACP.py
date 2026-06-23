import tkinter as tk
from datetime import date

# Function to calculate age
def calculate_age():
    try:
        day = int(day_entry.get())
        month = int(month_entry.get())
        year = int(year_entry.get())

        today = date.today()

        age = today.year - year

        if (today.month, today.day) < (month, day):
            age -= 1

        result_label.config(text=f"Present Age: {age} Years")

    except ValueError:
        result_label.config(text="Please enter valid numbers!")

# Main Window
window = tk.Tk()
window.title("Age Calculator App")
window.geometry("400x300")

# Frame with Relief
input_frame = tk.Frame(window, bd=4, relief=tk.RIDGE)
input_frame.pack(pady=20, padx=20, fill="x")

# Widgets inside Frame using Grid Geometry Manager
tk.Label(input_frame, text="Day:").grid(row=0, column=0, padx=5, pady=5)
day_entry = tk.Entry(input_frame)
day_entry.grid(row=0, column=1, padx=5, pady=5)

tk.Label(input_frame, text="Month:").grid(row=1, column=0, padx=5, pady=5)
month_entry = tk.Entry(input_frame)
month_entry.grid(row=1, column=1, padx=5, pady=5)

tk.Label(input_frame, text="Year:").grid(row=2, column=0, padx=5, pady=5)
year_entry = tk.Entry(input_frame)
year_entry.grid(row=2, column=1, padx=5, pady=5)

# Second Frame
button_frame = tk.Frame(window, bd=3, relief=tk.GROOVE)
button_frame.pack(pady=10)

calculate_btn = tk.Button(
    button_frame,
    text="Calculate Age",
    command=calculate_age
)
calculate_btn.pack(padx=10, pady=10)

# Result Label
result_label = tk.Label(window, text="", font=("Arial", 12))
result_label.pack(pady=15)

window.mainloop()