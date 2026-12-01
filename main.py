from student import StudentProfile
from portal import CoursePortal
from quiz_task import Quiz
from essay_task import Essay
from auto_grader import BatchGrader

print("JAYsyndicate System: Finals Week")

my_student = StudentProfile("Justinas Lekavicius", "2024")
print(f"Student Created: {my_student.student_name} (ID: {my_student.student_id})")

portal = CoursePortal("Computer Science 3")
print(f"Portal Created for: {portal.course_name}")

portal.accept_submission(my_student.student_name)

# Create a mixed list of assignments
assignments = [
    Quiz("Python Basics Quiz", 20, 10),
    Quiz("OOP Principles Quiz", 20, 20),
    Essay("Inheritance Reflection", 35, 150),
    Essay("Polymorphism Analysis", 20, 100)
]

# Simulate work submissions
assignments[0].submit_work(9)   # 9 correct out of 10
assignments[1].submit_work(12)  # 12 correct out of 15
assignments[2].submit_work(200) # Meets minimum words (200 >= 150)
assignments[3].submit_work(80)  # Falls short of minimum words (80 < 100)

# Run the batch grader polymorphically
grader = BatchGrader()
grader.process_grades(assignments, my_student)
