class TemporalValidator:

    def __init__(self, window_size=3, threshold=60):
        self.window_size = window_size
        self.threshold = threshold
        self.history = []

    def update(self, risk_score):

        self.history.append(risk_score)

        if len(self.history) > self.window_size:
            self.history.pop(0)

        if len(self.history) == self.window_size:
            if all(score > self.threshold for score in self.history):
                return True

        return False