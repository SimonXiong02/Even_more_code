import tkinter as tk
from tkinter import messagebox
from tkinter import font
from questions import question_list
from typing import Final

# A second is 1000 milliseconds
SECOND: Final = 1000

# Timer count for each question
TIMER_COUNTER: Final = 10

# Font Name
FONT_QUESTION: Final = "Arial"

# The main quiz app
class QuizApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Minecraft Quiz")

        self.q_index = 0
        self.score = 0
        self.time_left = 0
        self.timer_id = None
        self.answered = False

        self.question_label = tk.Label(root, text="", font=(FONT_QUESTION, 25, "bold"), wraplength=400)
        self.question_label.pack(pady=20)

        self.var = tk.IntVar()

        self.option_buttons = []
        for i in range(4):
            btn = tk.Radiobutton(root, text="", variable=self.var, value=i, font=(FONT_QUESTION, 20))
            btn.pack(anchor="w")
            self.option_buttons.append(btn)

        self.timer_label = tk.Label(root, text="", font=(FONT_QUESTION, 20))
        self.timer_label.pack(pady=10)

        self.next_button = tk.Button(root, text="Next", command=self.next_question)
        self.next_button.pack(pady=10)

        self.feedback_label = tk.Label(root, text="", font=(FONT_QUESTION, 20))
        self.feedback_label.pack()

        self.root.attributes("-fullscreen", True)
        self.root.bind("<Escape>", lambda e: self.root.attributes("-fullscreen", False))
        self.root.bind("<F11>", self.toggle_fullscreen)

        self.load_question()

        # Switches to fullscreen
    def toggle_fullscreen(self, event=None):
        is_fullscreen = self.root.attributes("-fullscreen")
        self.root.attributes("-fullscreen", not is_fullscreen)

    # Loads in the question
    def load_question(self):
        # Clears the correction text
        self.feedback_label.config(text="")

        if self.timer_id is not None:
            self.root.after_cancel(self.timer_id)

        if self.q_index >= len(question_list):
            self.show_result()
            return

        q = question_list[self.q_index]
        self.question_label.config(text=q["question"])

        self.var.set(-1)

        for btn in self.option_buttons:
            btn.pack_forget()

        for i, option in enumerate(q["options"]):
            if i >= len(self.option_buttons):
                btn = tk.Radiobutton(self.root, variable=self.var, value=i, font=(FONT_QUESTION, 20))
                self.option_buttons.append(btn)

            self.option_buttons[i].config(text=option)
            self.option_buttons[i].pack(anchor="w")


        # Timer Loop Counts
        self.time_left = TIMER_COUNTER
        self.update_timer()
        self.answered = False
        self.next_button.config(state="normal")

    # Updates the timer
    def update_timer(self):
        if self.q_index >= len(question_list):
            return

        self.timer_label.config(text=f"Time left: {self.time_left}s")

        if self.time_left > 0:
            self.time_left -= 1
            self.timer_id = self.root.after((1 * SECOND), self.update_timer)
        else:
            self.next_question()

    # Error detection function
    def check_answer(self):
        if self.q_index >= len(question_list):
            return None

        selected = self.var.get()
        correct = question_list[self.q_index]["answer"]

        if selected == -1:
            return "no_answer"

        if selected == correct:
            self.score += 1
            return "correct"
        else:
            return "incorrect"

    # Goes to the next question
    def next_question(self):
        if self.answered:
            return

        self.answered = True

        # Check answer first
        result = self.check_answer()

        if result == "correct":
            self.feedback_label.config(text="Correct!", fg="green")
            delay = (0.8 * SECOND)
        elif result == "incorrect":
            self.feedback_label.config(text="Incorrect!", fg="red")
            delay = (2.5 * SECOND)
        else:
            self.feedback_label.config(text="No answer selected!", fg="orange")
            delay = (3 * SECOND)

        self.next_button.config(state="disabled")
        self.root.after(delay, self.finished_question)

    def finished_question(self):
        self.q_index += 1

        if self.q_index >= len(question_list):
            self.show_result()
            return

        self.load_question()

    # Shows the result at the end of the quiz
    def show_result(self):
        if self.timer_id is not None:
            self.root.after_cancel(self.timer_id)

        messagebox.showinfo("Quiz Finished", f"Your question correction: {self.score}/{len(question_list)}")
        self.root.quit()

# Closes the root
if __name__ == "__main__":
    root = tk.Tk()
    app = QuizApp(root)
    root.mainloop()