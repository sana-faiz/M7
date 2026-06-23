from tkinter import *
from tkinter import ttk, messagebox
import random


class RockPaperScissor:

    def __init__(self, root):
        self.root = root
        self.root.title("Rock Paper Scissor Game")
        self.root.geometry("500x450")

        # Choices
        self.choices = ["Rock", "Paper", "Scissor"]

        ttk.Label(
            root,
            text="Rock Paper Scissor Game",
            font=("Arial", 16, "bold")
        ).pack(pady=10)

        # enumerate() demonstration
        text = ""
        for i, choice in enumerate(self.choices, start=1):
            text += f"{i}. {choice}   "

        ttk.Label(root, text=text).pack(pady=5)

        ttk.Label(root, text="Enter Number of Rounds:").pack()

        self.rounds_entry = ttk.Entry(root, width=20)
        self.rounds_entry.pack(pady=5)

        ttk.Label(root, text="Select Your Choice").pack()

        self.user_choice = StringVar()
        self.user_choice.set("Rock")

        ttk.Combobox(
            root,
            textvariable=self.user_choice,
            values=self.choices,
            state="readonly"
        ).pack(pady=10)

        ttk.Button(
            root,
            text="Play",
            command=self.play_game
        ).pack(pady=10)

        # Canvas Widget
        self.canvas = Canvas(
            root,
            width=400,
            height=180,
            bg="lightyellow"
        )
        self.canvas.pack(pady=10)

    def play_game(self):

        rounds = self.rounds_entry.get()

        # isdigit() method
        if not rounds.isdigit():
            messagebox.showerror(
                "Error",
                "Please enter valid numeric rounds!"
            )
            return

        user = self.user_choice.get()
        computer = random.choice(self.choices)

        if user == computer:
            result = "Match Draw"

        elif (
            (user == "Rock" and computer == "Scissor") or
            (user == "Paper" and computer == "Rock") or
            (user == "Scissor" and computer == "Paper")
        ):
            result = "You Win"

        else:
            result = "Computer Wins"

        self.canvas.delete("all")

        self.canvas.create_text(
            200, 40,
            text=f"Your Choice: {user}",
            font=("Arial", 12, "bold")
        )

        self.canvas.create_text(
            200, 80,
            text=f"Computer Choice: {computer}",
            font=("Arial", 12, "bold")
        )

        # Ternary Operator
        color = "green" if result == "You Win" else "red"

        self.canvas.create_text(
            200, 130,
            text=result,
            fill=color,
            font=("Arial", 14, "bold")
        )


root = Tk()
app = RockPaperScissor(root)
root.mainloop()