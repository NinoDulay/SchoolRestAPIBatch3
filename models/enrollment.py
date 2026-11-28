from db import db


class EnrollmentModel(db.Model):
    __tablename__ = "enrollments"
 
    id = db.Column(db.Integer, primary_key=True)

    student_id = db.Column(db.Integer, db.ForeignKey("students.id"))
    subject_id = db.Column(db.Integer, db.ForeignKey("subjects.id"))