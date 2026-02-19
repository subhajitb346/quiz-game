import tkinter as tk
from tkinter import messagebox
import sqlite3

# ---------------- DATABASE ----------------
def get_questions():
    conn = sqlite3.connect("quiz.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM questions")
    data = cursor.fetchall()
    conn.close()
    return data

def save_user(username):
    conn = sqlite3.connect("quiz.db")
    cursor = conn.cursor()
    try:
        cursor.execute("INSERT INTO users(username) VALUES (?)", (username,))
    except:
        pass
    conn.commit()
    conn.close()

def save_score(username, score):
    conn = sqlite3.connect("quiz.db")
    cursor = conn.cursor()
    cursor.execute("INSERT INTO scores(username, score) VALUES (?, ?)", (username, score))
    conn.commit()
    conn.close()

# ---------------- GUI ----------------
root = tk.Tk()
root.title("Smart Quiz Application")
root.geometry("550x450")
root.configure(bg="#2C3E50")

questions = get_questions()
question_index = 0
score = 0
time_left = 30
username = ""

selected_option = tk.IntVar()

# ---------------- TIMER ----------------
def countdown():
    global time_left
    if time_left > 0:
        timer_label.config(text=f"Time Left: {time_left}s")
        time_left -= 1
        root.after(1000, countdown)
    else:
        next_question()

# ---------------- QUIZ FUNCTIONS ----------------
def show_question():
    global time_left
    time_left = 30
    selected_option.set(0)
    q = questions[question_index]

    question_label.config(text=q[1])
    rb1.config(text=q[2], value=1)
    rb2.config(text=q[3], value=2)
    rb3.config(text=q[4], value=3)
    rb4.config(text=q[5], value=4)

    countdown()

def next_question():
    global question_index, score, time_left

    if selected_option.get() == questions[question_index][6]:
        score += 1

    question_index += 1
    time_left = 30

    if question_index < len(questions):
        show_question()
    else:
        save_score(username, score)
        messagebox.showinfo("Quiz Completed", f"{username}, your score is {score}/{len(questions)}")
        root.destroy()

# ---------------- LOGIN SCREEN ----------------
def start_quiz():
    global username
    username = username_entry.get()

    if username == "":
        messagebox.showerror("Error", "Please enter username")
        return

    save_user(username)
    login_frame.destroy()
    quiz_frame.pack(fill="both", expand=True)
    show_question()

login_frame = tk.Frame(root, bg="#34495E")
login_frame.pack(fill="both", expand=True)

tk.Label(login_frame, text="QUIZ LOGIN", font=("Arial", 22, "bold"), fg="white", bg="#34495E").pack(pady=30)
tk.Label(login_frame, text="Enter Username:", font=("Arial", 12), fg="white", bg="#34495E").pack()

username_entry = tk.Entry(login_frame, font=("Arial", 14))
username_entry.pack(pady=10)

tk.Button(login_frame, text="Start Quiz", font=("Arial", 12), bg="#1ABC9C", command=start_quiz).pack(pady=20)

# ---------------- QUIZ SCREEN ----------------
quiz_frame = tk.Frame(root, bg="#2C3E50")

timer_label = tk.Label(quiz_frame, text="Time Left: 30s", font=("Arial", 12), fg="yellow", bg="#2C3E50")
timer_label.pack(pady=10)

question_label = tk.Label(
    quiz_frame, text="", font=("Arial", 14),
    wraplength=450, fg="white", bg="#2C3E50"
)
question_label.pack(pady=20)

rb1 = tk.Radiobutton(quiz_frame, variable=selected_option, bg="#2C3E50", fg="white", selectcolor="#34495E")
rb2 = tk.Radiobutton(quiz_frame, variable=selected_option, bg="#2C3E50", fg="white", selectcolor="#34495E")
rb3 = tk.Radiobutton(quiz_frame, variable=selected_option, bg="#2C3E50", fg="white", selectcolor="#34495E")
rb4 = tk.Radiobutton(quiz_frame, variable=selected_option, bg="#2C3E50", fg="white", selectcolor="#34495E")

rb1.pack(anchor="w", padx=40)
rb2.pack(anchor="w", padx=40)
rb3.pack(anchor="w", padx=40)
rb4.pack(anchor="w", padx=40)

tk.Button(
    quiz_frame, text="Next",
    font=("Arial", 12),
    bg="#E67E22", fg="white",
    command=next_question
).pack(pady=20)

root.mainloop()

