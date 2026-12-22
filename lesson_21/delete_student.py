from models import Session, Student, Enrollment

session = Session()

find_student = session.query(Student).filter_by(first_name="Michelle", last_name="Ray").first()
print(find_student.id)

all_students_enrollments = session.query(Enrollment).filter_by(student_id=find_student.id).all()

for enrollment in all_students_enrollments:
    session.delete(enrollment)

session.delete(find_student)
session.commit()