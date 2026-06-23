import tkinter as tk

# Function to calculate product
def calculate_product():
    num1 = float(entry1.get())
    num2 = float(entry2.get())
    product = num1 * num2
    result_label.config(text="Product = " + str(product))

# Create window
window = tk.Tk()
window.title("Product Calculator")
window.geometry("300x200")

# Widgets
label1 = tk.Label(window, text="Enter First Number:")
label1.pack()

entry1 = tk.Entry(window)
entry1.pack()

label2 = tk.Label(window, text="Enter Second Number:")
label2.pack()

entry2 = tk.Entry(window)
entry2.pack()

button = tk.Button(window, text="Calculate Product", command=calculate_product)
button.pack(pady=10)

result_label = tk.Label(window, text="")
result_label.pack()

# Run window
window.mainloop()