from flask.views import MethodView
from flask_smorest import Blueprint, abort
from flask_jwt_extended import jwt_required
from sqlalchemy.exc import IntegrityError, SQLAlchemyError

from db import db
from models import StudentModel
from schemas import StudentSchema

# Blueprint
blp = Blueprint("students", __name__, description="Operations on students.")

# /student - GET POST
# GET /student - GET ALL STUDENTS
# POST /student - Create a new student

@blp.route("/student")
class StudentList(MethodView):
    @blp.response(200, StudentSchema(many=True))
    def get(self):
        return StudentModel.query.all()

    @jwt_required()
    @blp.arguments(StudentSchema)
    @blp.response(201, StudentSchema)
    def post(self, request_body):
        student = StudentModel(**request_body)

        try:
            db.session.add(student)
            db.session.commit()
        except IntegrityError:
            abort(400, message="A student with that name already exists.")
        except SQLAlchemyError:
            abort(500, message="An error occured while creating the student.")


# /student/<id>
# GET /student/<id>
# DELETE /student/<id>
@blp.route("/student/<int:student_id>")
class Student(MethodView):
    @blp.response(200, StudentSchema)
    def get(self, student_id):
        student = StudentModel.query.get_or_404(student_id)
        return student

    @jwt_required()
    def delete(self, student_id):
        student = StudentModel.query.get_or_404(student_id)

        db.session.delete(student)
        db.session.commit()

        return {"message": "Student deleted."}