from achievements import check_achievement
import tkinter as tk
from tkinter import messagebox
import random
import json
import os

FILE = "scores.json"

def load():
    if not os.path.exists(FILE):
        return {"wins": 0, "losses": 0}

    with open(FILE, "r") as f:
        return json.load(f)

def save(data):
    with open(FILE, "w") as f:
        json.dump(data, f)

# ---------------- ADVANCED WORD SYSTEM ----------------

word_bank = {
    "Animals": [
        ("elephant", "Largest land animal"),
        ("giraffe", "Tallest animal"),
        ("tiger", "National animal of India"),
        ("lion", "King of jungle"),
        ("zebra", "Black and white striped animal")
    ],

    "Countries": [
        ("india", "Country famous for Taj Mahal"),
        ("japan", "Land of Rising Sun"),
        ("brazil", "Famous for football and Amazon forest"),
        ("canada", "Country with maple leaf flag"),
        ("germany", "Famous for cars and engineering")
    ],

    "Technology": [
        ("python", "Popular programming language"),
        ("robot", "Machine that can perform tasks"),
        ("computer", "Electronic device"),
        ("internet", "Global network"),
        ("laptop", "Portable computer")
    ],

    "Fruits": [
        ("apple", "A famous fruit"),
        ("banana", "Yellow fruit"),
        ("mango", "King of fruits"),
        ("orange", "Citrus fruit"),
        ("grape", "Small round fruit")
    ]
}

unused_words = {cat: items.copy() for cat, items in word_bank.items()}

# ---------------- GAME STATE ----------------

secret_word = ""
hint = ""
current_category = ""

guessed_letters = []
attempts = 6

wins = 0
losses = 0
game_over = False

# ---------------- FUNCTIONS ----------------

def disable_all_buttons():
    for btn in letter_buttons.values():
        btn.config(state="disabled")

def enable_all_buttons():
    for btn in letter_buttons.values():
        btn.config(state="normal", bg="#4CAF50", fg="white")

def new_game():
    global secret_word, hint, guessed_letters, attempts, game_over
    global unused_words, current_category

    # Reset category pools if empty
    for cat in unused_words:
        if len(unused_words[cat]) == 0:
            unused_words[cat] = word_bank[cat].copy()

    # Pick category + word
    current_category = random.choice(list(word_bank.keys()))
    secret_word, hint = random.choice(unused_words[current_category])

    unused_words[current_category].remove((secret_word, hint))

    guessed_letters = []
    attempts = 6
    game_over = False

    result_var.set("")
    category_var.set(f"Category: {current_category}")

    enable_all_buttons()
    update_display()


def update_display():
    global wins, losses, game_over

    display = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display += letter.upper() + " "
        else:
            display += "_ "

    word_var.set(display)
    hint_var.set("Hint: " + hint)
    attempts_var.set(f"Attempts Left: {attempts}")
    score_var.set(f"Wins: {wins}    Losses: {losses}")

    # ---------------- WIN CONDITION ----------------
    if "_" not in display and not game_over:
        game_over = True
        wins += 1

        disable_all_buttons()

        messagebox.showinfo(
            "Congratulations!",
            f"You guessed the word:\n{secret_word.upper()}"
        )

        new_game()


def check_guess(letter):
    global attempts, losses, game_over

    if game_over:
        return

    if letter in guessed_letters:
        return

    guessed_letters.append(letter)

    btn = letter_buttons[letter]
    btn.config(state="disabled")

    if letter in secret_word:
        result_var.set("✅ Correct Guess!")
        btn.config(bg="green")
    else:
        attempts -= 1
        result_var.set("❌ Wrong Guess!")
        btn.config(bg="red")

    update_display()

    # ---------------- LOSS CONDITION ----------------
    if attempts == 0 and not game_over:
        game_over = True
        losses += 1

        disable_all_buttons()

        messagebox.showerror(
            "Game Over",
            f"The word was:\n{secret_word.upper()}"
        )

        new_game()

# ---------------- WINDOW ----------------

root = tk.Tk()
root.title("Hangman Game (Advanced)")
root.geometry("900x750")
root.configure(bg="#1E1E1E")

# ---------------- VARIABLES ----------------

word_var = tk.StringVar()
hint_var = tk.StringVar()
attempts_var = tk.StringVar()
result_var = tk.StringVar()
score_var = tk.StringVar()
category_var = tk.StringVar()

# ---------------- UI ----------------

tk.Label(
    root,
    text="HANGMAN GAME",
    font=("Arial", 26, "bold"),
    fg="white",
    bg="#1E1E1E"
).pack(pady=15)

tk.Label(
    root,
    textvariable=category_var,
    font=("Arial", 14, "bold"),
    fg="lightblue",
    bg="#1E1E1E"
).pack()

tk.Label(
    root,
    textvariable=word_var,
    font=("Consolas", 30, "bold"),
    fg="cyan",
    bg="#1E1E1E"
).pack(pady=20)

tk.Label(
    root,
    textvariable=hint_var,
    font=("Arial", 14),
    fg="yellow",
    bg="#1E1E1E"
).pack()

tk.Label(
    root,
    textvariable=attempts_var,
    font=("Arial", 14),
    fg="red",
    bg="#1E1E1E"
).pack(pady=10)

tk.Label(
    root,
    textvariable=score_var,
    font=("Arial", 14, "bold"),
    fg="orange",
    bg="#1E1E1E"
).pack()

tk.Label(
    root,
    textvariable=result_var,
    font=("Arial", 14, "bold"),
    fg="white",
    bg="#1E1E1E"
).pack(pady=15)

# ---------------- LETTER BUTTONS ----------------

button_frame = tk.Frame(root, bg="#1E1E1E")
button_frame.pack()

letter_buttons = {}

row = 0
col = 0

for letter in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":

    btn = tk.Button(
        button_frame,
        text=letter,
        width=4,
        height=2,
        font=("Arial", 12, "bold"),
        bg="#4CAF50",
        fg="white",
        command=lambda l=letter.lower(): check_guess(l)
    )

    btn.grid(row=row, column=col, padx=3, pady=3)

    letter_buttons[letter.lower()] = btn

    col += 1
    if col == 7:
        row += 1
        col = 0

# ---------------- CONTROL BUTTONS ----------------

tk.Button(
    root,
    text="Play Again",
    font=("Arial", 14, "bold"),
    bg="orange",
    fg="white",
    width=15,
    command=new_game
).pack(pady=15)

tk.Button(
    root,
    text="Exit",
    font=("Arial", 14, "bold"),
    bg="red",
    fg="white",
    width=15,
    command=root.destroy
).pack()

# ---------------- START GAME ----------------

new_game()
root.mainloop()
