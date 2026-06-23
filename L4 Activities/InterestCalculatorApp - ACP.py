import tkinter as tk
from tkinter import filedialog, messagebox

# Calculate Interest
def calculate_interest():
    try:
        principal = float(principal_entry.get())
        rate = float(rate_entry.get())
        time = float(time_entry.get())

        # Simple Interest
        si = (principal * rate * time) / 100

        # Compound Interest
        amount = principal * ((1 + rate / 100) ** time)
        ci = amount - principal

        result = (
            f"Principal Amount: {principal}\n"
            f"Rate of Interest: {rate}%\n"
            f"Time Period: {time} years\n\n"
            f"Simple Interest = {si:.2f}\n"
            f"Compound Interest = {ci:.2f}\n"
        )

        text_area.delete("1.0", tk.END)
        text_area.insert(tk.END, result)

    except ValueError:
        messagebox.showerror(
            "Error",
            "Please enter valid numeric values!"
        )

# Open File
def open_file():
    file_path = filedialog.askopenfilename(
        filetypes=[("Text Files", "*.txt")]
    )

    if file_path:
        with open(file_path, "r") as file:
            content = file.read()

        text_area.delete("1.0", tk.END)
        text_area.insert(tk.END, content)

# Save File
def save_file():
    file_path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt")]
    )

    if file_path:
        with open(file_path, "w") as file:
            file.write(text_area.get("1.0", tk.END))

        messagebox.showinfo(
            "Saved",
            "File saved successfully!"
        )

# Main Window
window = tk.Tk()
window.title("Interest Calculator App")
window.geometry("500x500")

# Labels and Entries
tk.Label(window, text="Principal Amount").pack()
principal_entry = tk.Entry(window)
principal_entry.pack()

tk.Label(window, text="Rate (%)").pack()
rate_entry = tk.Entry(window)
rate_entry.pack()

tk.Label(window, text="Time (Years)").pack()
time_entry = tk.Entry(window)
time_entry.pack()

# Buttons
tk.Button(
    window,
    text="Calculate Interest",
    command=calculate_interest
).pack(pady=10)

tk.Button(
    window,
    text="Open File",
    command=open_file
).pack(pady=5)

tk.Button(
    window,
    text="Save File",
    command=save_file
).pack(pady=5)

# Text Editor Area
text_area = tk.Text(window, height=12, width=50)
text_area.pack(pady=10)

window.mainloop()