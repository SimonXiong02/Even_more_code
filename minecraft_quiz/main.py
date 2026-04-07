import tkinter as tk
import random
from questions import question_list

current_question = 0
score = 0
question_order = []
incorrect_questions = []

def start_quiz():
    global current_question, score, question_order, incorrect_questions

    score = 0
    current_question = 0
    incorrect_questions = []

    question_order = list(range(len(question_list)))
    random.shuffle(question_order)

    start_frame.pack_forget()
    quiz_frame.pack()

    load_question()


def load_question():
    global timer

    if current_question >= len(question_list):
        show_results()
        return

    q_index = question_order[current_question]
    q_data = question_list[q_index]

    question_label.config(text=q_data["question"])

    for i, option in enumerate(q_data["options"]):
        buttons[i].config(text=option, bg="grey")

    start_timer()

def check_answer(selected_option):
    global current_question, score

    q_index = question_order[current_question]
    q_data = question_list[q_index]

    correct_answer = q_data["answer"]

    for btn in buttons:
        btn.config(state="disabled")

    if selected_option == correct_answer:
        score += 1
        feedback_label.config(text="Correct!", fg="green")
    else:
        feedback_label.config(text="Incorrect!", fg="red")

    root.after(1000, next_question)

def next_question():
    global current_question

    current_question += 1

    feedback_label.config(text="")

    for btn in buttons:
        btn.config(state="normal")

    load_question()


def start_timer():
    global time_left
    time_left = 10
    update_timer()


def update_timer():
    global time_left, timer_id

    timer_label.config(text=f"Time: {time_left}")

    if time_left > 0:
        time_left -= 1
        root.after(1000, update_timer)
    else:
        handle_timeout()

def handle_timeout():
    global current_question

    if current_question >= len(question_order):
        return

    q_index = question_order[current_question]
    q_data = question_list[q_index]

    feedback_label.config(text="Time's up!", fg="orange")

    incorrect_questions.append({
        "question": q_data["question"],
        "correct": q_data["answer"],
        "your_answer": "No answer"
    })

    root.after(1000, next_question)

def show_results():
    quiz_frame.pack_forget()
    result_frame.pack()

    result_text = f"Score: {score}/{len(question_list)}\n\n"

    if incorrect_questions:
        result_text += "Incorrect Questions:\n\n"

        for q in incorrect_questions:
            result_text += f"Q: {q['question']}\n"
            result_text += f"Your answer: {q['your_answer']}\n"
            result_text += f"Correct answer: {q['correct']}\n\n"
    else:
        result_text += "Perfect Score!"

    result_label.config(text=result_text)

def restart_quiz():
    result_frame.pack_forget()
    start_frame.pack()


# --- UI ---
root = tk.Tk()
root.title("Quiz APP")

# Start screen
start_frame = tk.Frame(root)
start_frame.pack()

tk.Label(start_frame, text="Quiz Game", font=("Arial", 20)).pack(pady=20)
tk.Button(start_frame, text="Start", command=start_quiz).pack()

# Quiz screen
quiz_frame = tk.Frame(root)

question_label = tk.Label(quiz_frame, text="", font=("Arial", 14), wraplength=400)
question_label.pack(pady=20)

buttons = []
for i in range(4):
    btn = tk.Button(quiz_frame, text="", width=30, command=lambda i=i: check_answer(buttons[i].cget("text")))
    btn.pack(pady=5)
    buttons.append(btn)

feedback_label = tk.Label(quiz_frame, text="", font=("Arial", 12))
feedback_label.pack()

timer_label = tk.Label(quiz_frame, text="Time: 30")
timer_label.pack()

# Result screen
result_frame = tk.Frame(root)

result_label = tk.Label(result_frame, text="", justify="left", wraplength=400)
result_frame.pack(pady=20)

tk.Button(result_frame, text="Restart", command=restart_quiz).pack()

# Resolution Scaling
root.geometry("1920x1080")
root.minsize(600, 800)

root.rowconfigure(0, weight=1)
root.columnconfigure(0, weight=1)

# Closing the mainloop
root.mainloop()