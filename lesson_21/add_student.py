from models import Session, Student, Course, Enrollment
from faker import Faker
import random

session = Session()
fake = Faker()

new_student = Student(first_name=fake.first_name(), last_name=fake.last_name(), age=random.randint(18, 45))
session.add(new_student)

found_course = session.query(Course).filter_by(name="Embedded Systems").first()
new_enrollment = Enrollment(student_id=new_student.id, course_id=found_course.id)
session.add(new_enrollment)
session.commit()