from models import Session, Student

session = Session()

take_student = session.query(Student).filter_by(first_name="Susan", last_name="Rogers").first()
print(take_student.age)
take_student.age = 40
session.commit()
print(take_student.age)