from models import Session, Student, Course, Enrollment

session = Session()

find_course = session.query(Course).filter_by(name="Embedded Systems").first()
all_enrollments_to_course = session.query(Enrollment).filter_by(course_id=find_course.id).all()

for enrollment in all_enrollments_to_course:
    student = session.query(Student).filter_by(id=enrollment.student_id).first()
    print(f"{student.first_name} {student.last_name}")

print("--------------------------")
find_student = session.query(Student).filter_by(first_name="Robert", last_name="Johnson").first()
all_enrollments_to_student = session.query(Enrollment).filter_by(student_id=find_student.id).all()

for enrollment in all_enrollments_to_student:
    course = session.query(Course).filter_by(id=enrollment.course_id).first()
    print(f"{course.name}")