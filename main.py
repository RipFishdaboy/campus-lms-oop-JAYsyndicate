from student import StudentProfile
from portal import CoursePortal

print("Campus LMS System")

my_student = StudentProfile("Justinas Lekavicius", "2024")
print(f"Student Created: {my_student.student_name} (ID: {my_student.student_id})")

portal = CoursePortal("Computer Science 3")
print(f"Portal Created for: {portal.course_name}")

my_student.add_points(10)
print("Score after addition of points:", my_student.get_current_score())

portal.lock_portal()
