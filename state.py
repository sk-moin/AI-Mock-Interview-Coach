class InterviewState:
    def __init__(self, role, focus, background):
        self.role = role
        self.focus = focus
        self.background = background
        self.history = []
        self.difficulty = "medium"

    def update(self, evaluation):
        scores = evaluation["scores"]
        avg = sum(scores.values()) / len(scores)

        if avg < 2.5:
            self.difficulty = "easy"
        elif avg > 4:
            self.difficulty = "hard"
        else:
            self.difficulty = "medium"