class Quiz:
    def __init__(self, questions):
        self.questions = questions
        self.q_index = 0
        self.score = 0

    def current_question(self):
        return self.questions[self.q_index]

    def check_answer(self, choice):
        correct = self.current_question()["answer"]
        if choice == correct:
            self.score += 1
            return True
        return False

    def next_question(self):
        self.q_index += 1
        return self.q_index < len(self.questions)