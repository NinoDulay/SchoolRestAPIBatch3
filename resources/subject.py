from flask.views import MethodView
from flask_smorest import Blueprint, abort
from flask_jwt_extended import jwt_required
from sqlalchemy.exc import IntegrityError, SQLAlchemyError

from db import db
from models import StudentModel, SubjectModel
from schemas import PlainStudentSchema, SubjectSchema



blp = Blueprint("subjects", __name__, description="Operations on subjects.")

# GET /subject
# POST /subject
@blp.route("/subject")
class SubjectList(MethodView):
    @blp.response(200, SubjectSchema(many=True))
    def get(self):
        return SubjectModel.query.all()

    @jwt_required()
    @blp.arguments(SubjectSchema)
    @blp.response(201, SubjectSchema)
    def post(self, request_body):
        subject = SubjectModel(**request_body)

        try:
            db.session.add(subject)
            db.session.commit()
        except IntegrityError:
            abort(400, message="A subject with that name already exists.")
        except SQLAlchemyError:
            abort(500, message="An error occured while creating the subject.")


# GET /subject/1
# DELETE /subject/1
@blp.route("/subject/<int:subject_id>")
class Subject(MethodView):
    @blp.response(200, SubjectSchema)
    def get(self, subject_id):
        subject = SubjectModel.query.get_or_404(subject_id)
        return subject

    @jwt_required()
    def delete(self, subject_id):
        subject = SubjectModel.query.get_or_404(subject_id)

        db.session.delete(subject)
        db.session.commit()

        return {"message": "Subject deleted."}


# POST /subject/1/student/2

# DELETE /subject/1/student/2
@blp.route("/subject/<int:subject_id>/student/<int:student_id>")
class SubjectStudent(MethodView):
    @jwt_required()
    @blp.response(201, SubjectSchema)
    def post(self, subject_id, student_id):
        subject = SubjectModel.query.get_or_404(subject_id)
        new_student = StudentModel.query.get_or_404(student_id)

        if new_student in subject.students:
            abort(400, message="Student is already enrolled.")

        subject.students.append(new_student)
        db.session.commit()

        return subject

    @jwt_required()
    def delete(self, subject_id, student_id):
        subject = SubjectModel.query.get_or_404(subject_id)
        student = StudentModel.query.get_or_404(student_id)

        if student in subject.students:
            abort(400, message="Student is already enrolled.")

        subject.students.remove(student)
        db.session.commit()

        return {"message": "Student unenrolled."}



@blp.route("/subject/<int:subject_id>/unenrolled")
class SubjectUnenrolled(MethodView):
    @blp.response(200, PlainStudentSchema(many=True))
    def get(self, subject_id):
        subject = SubjectModel.query.get_or_404(subject_id)

        # Students that are NOT enrolled in the subject
        unenrolled_students = StudentModel.query.filter(
            ~StudentModel.subjects.any(SubjectModel.id == subject.id)
        ).all()

        return unenrolled_students

@blp.route("/subject/<int:subject_id>/enrolled")
class SubjectEnrolled(MethodView):
    @blp.response(200, PlainStudentSchema(many=True))
    def get(self, subject_id):
        subject = SubjectModel.query.get_or_404(subject_id)

        # Students that are NOT enrolled in the subject
        enrolled_students = StudentModel.query.filter(
            StudentModel.subjects.any(SubjectModel.id == subject.id)
        ).all()

        return enrolled_students
