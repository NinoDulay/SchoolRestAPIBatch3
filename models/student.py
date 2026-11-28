from db import db
from models.enrollment import EnrollmentModel


class StudentModel(db.Model):
    __tablename__ = "students"
 
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)


    subjects = db.relationship(
        "SubjectModel", back_populates="students",
        secondary=EnrollmentModel.__table__
    )