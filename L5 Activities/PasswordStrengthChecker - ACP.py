from tkinter import *


class PasswordStrengthChecker:

    def __init__(self, root):
        self.root = root
        self.root.title("Password Strength Checker")
        self.root.geometry("400x250")

        Label(
            root,
            text="Password Strength Checker",
            font=("Arial", 14, "bold")
        ).pack(pady=20)

        Button(
            root,
            text="Open Checker",
            command=self.open_top_window,
            font=("Arial", 12)
        ).pack()

    def open_top_window(self):

        top = Toplevel(self.root)
        top.title("Top Window")
        top.geometry("400x300")

        Label(
            top,
            text="Enter Password",
            font=("Arial", 12)
        ).pack(pady=10)

        self.password_entry = Entry(top, show="*", width=30)
        self.password_entry.pack(pady=10)

        Button(
            top,
            text="Check Strength",
            command=self.check_strength
        ).pack(pady=10)

        self.result_label = Label(
            top,
            text="",
            font=("Arial", 12, "bold")
        )
        self.result_label.pack(pady=10)

    def check_strength(self):

        password = self.password_entry.get()
        length = len(password)

        if length == 0:
            result = "Please Enter Password"

        elif length < 6:
            result = "Weak Password"

        elif length < 10:
            result = "Medium Password"

        else:
            result = "Strong Password"

        self.result_label.config(text=result)


root = Tk()
app = PasswordStrengthChecker(root)
root.mainloop()