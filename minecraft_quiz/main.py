import tkinter as tk
from tkinter import messagebox
# import random
from questions import question_list


class QuizApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Quiz App")

        self.q_index = 0
        self.score = 0
        self.time_left = 0

        self.question_label = tk.Label(root, text="", font=("Arial", 16), wraplength=400)
        self.question_label.pack(pady=20)

        self.var = tk.IntVar()

        self.option_buttons = []
        for i in range(4):
            btn = tk.Radiobutton(root, text="", variable=self.var, value=i, font=("Arial", 12))
            btn.pack(anchor="w")
            self.option_buttons.append(btn)

        self.timer_label = tk.Label(root, text="", font=("Arial", 12))
        self.timer_label.pack(pady=10)

        self.next_button = tk.Button(root, text="Next", command=self.next_question)
        self.next_button.pack(pady=10)

        self.feedback_label = tk.Label(root, text="", font=("Arial", 12))
        self.feedback_label.pack()

        self.load_question()


    def load_question(self):
        if self.q_index >= len(question_list):
            self.show_result()
            return

        q = question_list[self.q_index]
        self.question_label.config(text=q["question"])

        self.var.set(-1)

        for i, option in enumerate(q["options"]):
            self.option_buttons[i].config(text=option)

        self.time_left = 10
        self.update_timer()


    def update_timer(self):
        self.timer_label.config(text=f"Time left: {self.time_left}s")

        if self.time_left > 0:
            self.time_left -= 1
            self.root.after(1000, self.update_timer)
        else:
            self.next_question()


    def next_question(self):
        result = self.check_answer()

        if result == "correct":
            self.feedback_label.config(text="Correct!", fg="green")
        elif result == "incorrect":
            self.feedback_label.config(text="Incorrect!", fg="red")
        else:
            self.feedback_label.config(text="No answer selected!", fg="orange")

        self.q_index += 1
        self.root.after(1000, self.load_question)

    def check_answer(self):
        selected = self.var.get()
        if self.q_index >= len(question_list):
            self.show_result()
            return

        #No answer selected
        if selected == -1:
            return "no_answer"

        #Correct answer
        if selected == correct:
            return "correct"
        else:
            return "incorrect"

    def show_result(self):
        messagebox.showinfo("Quiz Finished", f"Your score: {self.score}/{len(question_list)}")
        self.root.quit()


if __name__ == "__main__":
    root = tk.Tk()
    app = QuizApp(root)
    root.mainloop()