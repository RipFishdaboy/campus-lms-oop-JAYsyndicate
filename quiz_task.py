from base_task import AcademicTask

class Quiz(AcademicTask):

    def __init__(self, title, max_points, total_questions):
        super().__init__(title, max_points)

        self.__total_questions = total_questions
        self.correct_answers = 0

    def submit_work(self, correct_answers):
        if correct_answers < 0 or correct_answers > self.__total_questions:
            raise ValueError("Invalid number of correct answers.")

        self.correct_answers = correct_answers
        print(f"Quiz submitted: {self.title}")

    def grade_work(self):
        self.is_graded = True

        return (
            self.correct_answers / self.__total_questions
        ) * self.max_points

    def get_details(self):
        print(f"[QUIZ] {self.title}")
        print(f"Total Questions: {self.__total_questions}")
        print(f"Correct Answers: {self.correct_answers}")
        print(f"Maximum Points: {self.max_points}")
        print(f"Graded: {self.is_graded}")