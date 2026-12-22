from models import Base, engine, Session, Student, Course, Enrollment
from faker import Faker
import random

def create_students(session, fake):
    students = []
    for x in range(1, 21):
        student = Student(first_name=fake.first_name(), last_name=fake.last_name(), age=random.randint(18, 45))
        session.add(student)
        students.append(student)

    return students

def create_courses(session, fake):
    courses = []
    course_names = ['Python Basics', 'QA Automation', 'SQL and Databases', 'API Testing', 'Embedded Systems']
    for course_name in course_names:
        course = Course(name=course_name, teacher=fake.name())
        session.add(course)
        courses.append(course)
    return courses

def create_enrollments(students, courses, session):
    for student in students:
        count_courses = random.randint(1, 5)
        student_courses = random.sample(courses, k=count_courses)
        for course in student_courses:
            enrollment = Enrollment(student_id=student.id, course_id=course.id)
            session.add(enrollment)


if __name__ == "__main__":
    random.seed(42)
    Faker.seed(42)
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    session = Session()
    fake = Faker()

    # Students
    students = create_students(session, fake)

    # Courses
    courses = create_courses(session, fake)

    session.commit()

    # Enrollments
    create_enrollments(students, courses, session)

    session.commit()
