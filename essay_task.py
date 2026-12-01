from base_task import AcademicTask


class Essay(AcademicTask):
    def __init__(self, title, max_points, minimum_words):
        super().__init__(title, max_points)
        self.__minimum_words = minimum_words
        self.submitted_word_count = 0

    def submit_work(self, word_count):
        self.submitted_word_count = word_count
        print(f"Essay submitted: {self.title}")

    def grade_work(self):
        self.is_graded = True
        if self.submitted_word_count >= self.__minimum_words:
            return self.max_points
        else:
            return self.max_points * 0.80

    def get_details(self):
        print(f"[ESSAY] {self.title} - Max Points: {self.max_points} Min Words: {self.__minimum_words} Submitted Words: {self.submitted_word_count} Graded: {self.is_graded}")