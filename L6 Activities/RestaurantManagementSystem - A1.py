# Import tkinter for GUI and ttk for improved widgets
import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk


# Define the RestaurantOrderManagement class
class RestaurantOrderManagement:

    # Initialize the application
    def __init__(self, root):
        self.root = root
        self.root.title("Restaurant Management App")
        self.root.geometry("800x600")

        # Menu items and prices
        self.menu_items = {
            "FRIES MEAL": 2,
            "LUNCH MEAL": 2,
            "BURGER MEAL": 3,
            "PIZZA MEAL": 4,
            "CHEESE BURGER": 2.5,
            "DRINKS": 1
        }

        self.exchange_rate = 82

        # Set background image
        self.setup_background()

        # Main Frame
        frame = tk.Frame(
            self.root,
            bg="white",
            bd=3,
            relief="ridge"
        )
        frame.place(relx=0.5, rely=0.5, anchor="center")

        # Heading
        heading = tk.Label(
            frame,
            text="Restaurant Order Management",
            font=("Arial", 20, "bold"),
            bg="white",
            fg="darkblue"
        )
        heading.grid(row=0, column=0, columnspan=3, pady=15)

        self.menu_labels = {}
        self.menu_quantities = {}

        # Menu Items
        for i, (item, price) in enumerate(self.menu_items.items(), start=1):

            label = tk.Label(
                frame,
                text=f"{item} (${price})",
                font=("Arial", 12),
                bg="white"
            )
            label.grid(row=i, column=0, padx=10, pady=5, sticky="w")

            self.menu_labels[item] = label

            entry = tk.Entry(frame, width=10)
            entry.grid(row=i, column=1, padx=10, pady=5)

            self.menu_quantities[item] = entry

        # Currency Label
        tk.Label(
            frame,
            text="Currency:",
            font=("Arial", 12),
            bg="white"
        ).grid(
            row=len(self.menu_items) + 1,
            column=0,
            padx=10,
            pady=10
        )

        # Currency Combobox
        self.currency_var = tk.StringVar()

        currency_dropdown = ttk.Combobox(
            frame,
            textvariable=self.currency_var,
            values=["USD", "INR"],
            state="readonly",
            width=15
        )

        currency_dropdown.grid(
            row=len(self.menu_items) + 1,
            column=1,
            padx=10,
            pady=10
        )

        currency_dropdown.current(0)

        self.currency_var.trace_add(
            "write",
            self.update_menu_prices
        )

        # Order Button
        order_button = tk.Button(
            frame,
            text="Place Order",
            font=("Arial", 12, "bold"),
            bg="green",
            fg="white",
            command=self.place_order
        )

        order_button.grid(
            row=len(self.menu_items) + 2,
            column=0,
            columnspan=3,
            pady=15
        )

    # Background Setup
    def setup_background(self):

        image = Image.open(
            r"C:\Users\ADMIN\Desktop\Codingal\Python Course\M7\L6 Activities\bg.jpg"
        )

        image = image.resize((800, 600))

        self.bg_image = ImageTk.PhotoImage(image)

        bg_label = tk.Label(
            self.root,
            image=self.bg_image
        )

        bg_label.place(
            x=0,
            y=0,
            relwidth=1,
            relheight=1
        )

    # Update Prices
    def update_menu_prices(self, *args):

        currency = self.currency_var.get()

        if currency == "INR":
            symbol = "₹"
            rate = self.exchange_rate
        else:
            symbol = "$"
            rate = 1

        for item, label in self.menu_labels.items():

            price = self.menu_items[item] * rate

            label.config(
                text=f"{item} ({symbol}{price})"
            )

    # Place Order
    def place_order(self):

        total_cost = 0

        currency = self.currency_var.get()

        if currency == "INR":
            symbol = "₹"
            rate = self.exchange_rate
        else:
            symbol = "$"
            rate = 1

        order_summary = "Order Summary\n\n"

        for item, entry in self.menu_quantities.items():

            quantity = entry.get()

            if quantity.isdigit():

                quantity = int(quantity)

                if quantity > 0:

                    price = self.menu_items[item] * rate
                    cost = quantity * price

                    total_cost += cost

                    order_summary += (
                        f"{item}: {quantity} x "
                        f"{symbol}{price} = "
                        f"{symbol}{cost}\n"
                    )

        if total_cost > 0:

            order_summary += (
                f"\nTotal Cost = "
                f"{symbol}{total_cost}"
            )

            messagebox.showinfo(
                "Order Placed",
                order_summary
            )

        else:

            messagebox.showerror(
                "Error",
                "Please order at least one item."
            )


# Run Application
if __name__ == "__main__":

    root = tk.Tk()

    app = RestaurantOrderManagement(root)

    root.mainloop()