import tkinter as tk
from tkinter import messagebox
import math

# -------- Backend Logic -------- #

def calculate_entropy(password):
    pool = 0

    if any(c.islower() for c in password):
        pool += 26
    if any(c.isupper() for c in password):
        pool += 26
    if any(c.isdigit() for c in password):
        pool += 10
    if any(not c.isalnum() for c in password):
        pool += 32

    if pool == 0:
        return 0

    entropy = len(password) * math.log2(pool)
    return entropy

def crack_time(entropy, quantum=False):
    guesses_per_sec = 1e10  # classical speed

    if quantum:
        guesses_per_sec = guesses_per_sec ** 0.5  # quantum effect

    seconds = (2 ** entropy) / guesses_per_sec
    return seconds

def analyze_password():
    password = entry.get()

    if password == "":
        messagebox.showwarning("Warning", "Please enter a password")
        return

    entropy = calculate_entropy(password)
    classical = crack_time(entropy)
    quantum = crack_time(entropy, quantum=True)

    # Strength classification
    if entropy < 40:
        strength = "Weak"
        color = "red"
    elif entropy < 60:
        strength = "Moderate"
        color = "orange"
    else:
        strength = "Strong"
        color = "green"

    result_label.config(
        text=f"Entropy: {entropy:.2f}\n"
             f"Strength: {strength}\n"
             f"Classical Crack Time: {classical:.2e} sec\n"
             f"Quantum Crack Time: {quantum:.2e} sec",
        fg=color
    )

# -------- Frontend (GUI) -------- #

root = tk.Tk()
root.title("Post-Quantum Password Security Analyzer")
root.geometry("400x350")
root.configure(bg="#f2f2f2")

title = tk.Label(root, text="Password Analyzer", font=("Arial", 16, "bold"), bg="#f2f2f2")
title.pack(pady=10)

entry = tk.Entry(root, width=30, font=("Arial", 12))
entry.pack(pady=10)

analyze_btn = tk.Button(root, text="Analyze Password", command=analyze_password, bg="blue", fg="white")
analyze_btn.pack(pady=10)

result_label = tk.Label(root, text="", font=("Arial", 11), bg="#f2f2f2", justify="left")
result_label.pack(pady=20)

root.mainloop()