from db import db
from models.enrollment import EnrollmentModel

class SubjectModel(db.Model):
    __tablename__ = "subjects"
 
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), nullable=False)

    # Teachers Table - Column id
    teacher_id = db.Column(db.Integer, db.ForeignKey("teachers.id"), nullable=False)

    # Many to One: many subjects belong to one teacher
    teacher = db.relationship("TeacherModel", back_populates="subjects")

    students = db.relationship(
        "StudentModel", back_populates="subjects",
        secondary=EnrollmentModel.__table__
    )

    
