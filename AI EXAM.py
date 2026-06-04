import tkinter as tk
from tkinter import messagebox
import random

# ==========================
# WORD DATABASE
# ==========================

easy_words = {
    "cat": "Animal",
    "dog": "Animal",
    "game": "Entertainment",
    "code": "Programming",
    "data": "Information"
}

medium_words = {
    "python": "Programming Language",
    "search": "AI Technique",
    "robot": "AI Machine",
    "network": "Computer Connection"
}

hard_words = {
    "algorithm": "Problem Solving Method",
    "heuristic": "AI Search Technique",
    "artificial": "Related to AI",
    "intelligence": "AI Full Form Word"
}

# ==========================
# VARIABLES
# ==========================

player_score = 0
ai_score = 0
round_num = 0
current_word = ""
current_hint = ""
word_list = []
words = {}
hint_used = False

# ==========================
# AI BEST FIRST SEARCH
# ==========================

def heuristic(scrambled, candidate):
    score = 0
    for ch in candidate:
        if ch in scrambled:
            score += 1
    return score

# ==========================
# START GAME
# ==========================

def start_game():

    global words, word_list

    player_name = name_entry.get()

    if player_name == "":
        messagebox.showwarning("Warning", "Enter your name")
        return

    difficulty = difficulty_var.get()

    if difficulty == "Easy":
        words = easy_words
    elif difficulty == "Medium":
        words = medium_words
    else:
        words = hard_words

    word_list = random.sample(list(words.keys()), 3)

    start_frame.pack_forget()
    game_frame.pack(fill="both", expand=True)

    next_round()

# ==========================
# NEXT ROUND
# ==========================

def next_round():

    global round_num
    global current_word
    global current_hint
    global hint_used

    hint_used = False

    if round_num >= 3:
        show_result()
        return

    current_word = word_list[round_num]
    current_hint = words[current_word]

    letters = list(current_word)
    random.shuffle(letters)

    scrambled = "".join(letters)

    round_num += 1

    round_label.config(text=f"Round {round_num}/3")
    word_label.config(text=scrambled)

    answer_entry.delete(0, tk.END)

    hint_label.config(text="")

# ==========================
# SHOW HINT
# ==========================

def show_hint():

    global player_score
    global hint_used

    if not hint_used:
        player_score -= 2
        hint_used = True

    hint_label.config(
        text=f"First Letter: {current_word[0].upper()} | Length: {len(current_word)} | Category: {current_hint}"
    )

    score_label.config(
        text=f"Player Score: {player_score}     AI Score: {ai_score}"
    )

# ==========================
# SUBMIT ANSWER
# ==========================

def submit_answer():

    global player_score
    global ai_score

    guess = answer_entry.get().lower()

    if guess == current_word:
        player_score += 10
        result = "✅ Correct!"
    else:
        player_score -= 5
        result = f"❌ Wrong! Correct Word: {current_word}"

    scrambled = word_label.cget("text")

    best_word = None
    best_score = -1

    for candidate in words.keys():

        score = heuristic(scrambled, candidate)

        if score > best_score:
            best_score = score
            best_word = candidate

    if random.randint(1, 100) <= 80:
        ai_guess = best_word
    else:
        ai_guess = random.choice(list(words.keys()))

    if ai_guess == current_word:
        ai_score += 10

    score_label.config(
        text=f"Player Score: {player_score}     AI Score: {ai_score}"
    )

    messagebox.showinfo(
        "Round Result",
        f"{result}\n\nAI Guess: {ai_guess}"
    )

    next_round()

# ==========================
# FINAL RESULT
# ==========================

def show_result():

    game_frame.pack_forget()

    result_frame.pack(fill="both", expand=True)

    player_name = name_entry.get()

    if player_score > ai_score:
        winner = f"🏆 {player_name} Wins!"
    elif ai_score > player_score:
        winner = "🤖 AI Bot Wins!"
    else:
        winner = "🤝 Match Draw!"

    final_label.config(
        text=f"""
Final Scores

{player_name}: {player_score}
AI Bot: {ai_score}

{winner}
"""
    )

# ==========================
# GUI
# ==========================

root = tk.Tk()
root.title("AI Scramble Word Challenge")
root.geometry("700x500")
root.configure(bg="#f0f4f8")

# START FRAME

start_frame = tk.Frame(root, bg="#f0f4f8")
start_frame.pack(fill="both", expand=True)

title = tk.Label(
    start_frame,
    text="AI SCRAMBLE WORD CHALLENGE",
    font=("Arial", 20, "bold"),
    bg="#f0f4f8"
)
title.pack(pady=20)

tk.Label(
    start_frame,
    text="Enter Your Name",
    bg="#f0f4f8",
    font=("Arial", 12)
).pack()

name_entry = tk.Entry(start_frame, font=("Arial", 12))
name_entry.pack(pady=10)

difficulty_var = tk.StringVar()
difficulty_var.set("Easy")

tk.Label(
    start_frame,
    text="Select Difficulty",
    bg="#f0f4f8",
    font=("Arial", 12)
).pack()

tk.OptionMenu(
    start_frame,
    difficulty_var,
    "Easy",
    "Medium",
    "Hard"
).pack(pady=10)

tk.Button(
    start_frame,
    text="Start Game",
    font=("Arial", 12, "bold"),
    command=start_game
).pack(pady=20)

# GAME FRAME

game_frame = tk.Frame(root, bg="#f0f4f8")

round_label = tk.Label(
    game_frame,
    text="Round",
    font=("Arial", 18, "bold"),
    bg="#f0f4f8"
)
round_label.pack(pady=10)

word_label = tk.Label(
    game_frame,
    text="WORD",
    font=("Arial", 28, "bold"),
    fg="blue",
    bg="#f0f4f8"
)
word_label.pack(pady=20)

answer_entry = tk.Entry(
    game_frame,
    font=("Arial", 16)
)
answer_entry.pack(pady=10)

tk.Button(
    game_frame,
    text="Submit",
    command=submit_answer,
    font=("Arial", 12, "bold")
).pack(pady=10)

tk.Button(
    game_frame,
    text="Hint",
    command=show_hint,
    font=("Arial", 12)
).pack()

hint_label = tk.Label(
    game_frame,
    text="",
    bg="#f0f4f8",
    font=("Arial", 11)
)
hint_label.pack(pady=10)

score_label = tk.Label(
    game_frame,
    text="Player Score: 0     AI Score: 0",
    bg="#f0f4f8",
    font=("Arial", 12, "bold")
)
score_label.pack(pady=20)

# RESULT FRAME

result_frame = tk.Frame(root, bg="#f0f4f8")

final_label = tk.Label(
    result_frame,
    text="",
    font=("Arial", 18, "bold"),
    bg="#f0f4f8"
)
final_label.pack(pady=100)

root.mainloop()