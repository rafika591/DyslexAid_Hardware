class StrokeCapture:
    
    def __init__(self):

        self.points = []

        self.current_stroke = []

    def add_point(self, x, y):

        self.current_stroke.append((x, y))

    def end_stroke(self):

        if self.current_stroke:

            self.points.append(self.current_stroke)

            self.current_stroke = []

    def clear(self):

        self.points = []

        self.current_stroke = []

    def get_strokes(self):

        return self.points