# 🎮 Hangman Game - Python GUI Project

A simple and interactive **Hangman Game built using Python and Tkinter**.  
This project was developed as part of the **CodeAlpha Python Programming Internship Task**.

---

## 📌 Internship Details

📱 This project is part of the **CodeAlpha Internship Program**

### 🏢 Organization:
CodeAlpha Internship

### 📌 Task Assigned:
### ✅ TASK 1: Hangman Game

**Goal:**  
Create a Hangman game where the player guesses a word one letter at a time.

### 📌 Scope:
- Use a small list of predefined words
- Limit incorrect guesses to 6 attempts
- Basic GUI-based gameplay using Python Tkinter

---

## 🧠 Concepts Used

- Python programming fundamentals (loops, conditions, functions)
- Lists, dictionaries, sets
- Random module
- File handling using JSON (score system)
- GUI development using Tkinter
- Game logic design

---

## 🚀 Features

- 🎮 Interactive GUI-based Hangman game
- 📚 Category-based word system (Animals, Countries, Technology, Fruits)
- 🎯 Random word selection without repetition (session-based)
- 🧠 Hint system for every word
- 🎮 A–Z clickable buttons
- ❌ Maximum 6 incorrect attempts
- 🟢 Correct and ❌ wrong guess feedback
- 🔁 Automatic new game restart
- 🎨 Dark-themed UI
- 📊 Score tracking system (Wins / Losses)
- 💾 Persistent score storage using `scores.json`
- 🪟 Win/Loss popup messages

---

## 📊 Score System (JSON Based)

The game stores player statistics in `scores.json`.

### Stored Data:
- Wins
- Losses
- Games played
- Current streak
- Longest streak
- Correct guesses
- Wrong guesses

---

## 📁 Project Structure
Hangman-Game/
│
├── gui.py              # Main GUI game (Tkinter interface + game logic)
├── main.py             # Entry point to start the game (optional launcher)
├── score_manager.py    # Handles saving and loading player scores (JSON)
├── achievements.py     # Achievement system (milestones like 5 wins, 10 wins, etc.)
├── scores.json         # Stores player statistics permanently
├── README.md           # Project documentation
![Hangman Game Screenshot](hangman_game.png)
