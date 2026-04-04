# This is a quiz about facts in minecraft

import tkinter as tk
from questions import question_list
from quiz_logic import Quiz

class QuizApp:
    def __init__(self, root):
        self.quiz = Quiz(question_list)

        self.root = root
        self.root.title("Quiz App")

        self.question_label = tk.Label(root, text="", font=("Arial", 16))
        self.question_label.pack(pady=20)

        self.buttons = []
        for i in range(4):
            btn = tk.Button(root, text="", width=20, command=lambda i=i: self.answer(i))

            btn.pack(pady=5)
            self.buttons.append(btn)

        self.load_question()

    def load_question(self):
        q = self.quiz.current_question()
        self.question_label.config(text=q["question"])

        for i, option in enumerate(q["options"]):
            self.buttons[i].config(text=option)

    def answer(self, index):
        selected = self.buttons[index]["text"]
        self.quiz.check_answer(selected)

        if self.quiz.next_question():
            self.load_question()
        else:
            self.show_result()

    def show_result(self):
        self.question_label.config(text=f"Quiz Finished! Score: {self.quiz.score}")

        for btn in self.buttons:
            btn.destroy()

root = tk.Tk()
app = QuizApp(root)
root.mainloop()