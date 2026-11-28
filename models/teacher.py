from db import db
 
 
class TeacherModel(db.Model):
    __tablename__ = "teachers"
 
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), unique=True, nullable=False)


    # One to Many: one teacher has many subjects
    subjects = db.relationship(
        "SubjectModel", back_populates="teacher", cascade="all, delete"
    )

