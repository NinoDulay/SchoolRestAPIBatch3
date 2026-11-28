from flask.views import MethodView
from flask_smorest import Blueprint, abort
from flask_jwt_extended import jwt_required
from sqlalchemy.exc import IntegrityError, SQLAlchemyError

from db import db
from models import TeacherModel
from schemas import TeacherSchema

# Blueprint
blp = Blueprint("teachers", __name__, description="Operations on teachers.")


# /teacher GET/POST
# GET - Get all teachers
# POST - Create a new teacher
@blp.route("/teacher")
class TeacherList(MethodView):
    @blp.response(200, TeacherSchema(many=True))
    def get(self):
        return TeacherModel.query.all()

    @jwt_required()
    @blp.arguments(TeacherSchema)
    @blp.response(201, TeacherSchema)
    def post(self, request_body):
        teacher = TeacherModel(**request_body)

        try:
            db.session.add(teacher)
            db.session.commit()
        except IntegrityError:
            abort(400, message="A teacher with that name already exists.")
        except SQLAlchemyError:
            abort(500, message="An error occured while creating the teacher.")


# /teacher/<id> - GET/DELETE

# GET /teacher/1
# teacher_id = 1
@blp.route("/teacher/<int:teacher_id>")
class Teacher(MethodView):
    @blp.response(200, TeacherSchema)
    def get(self, teacher_id):
        teacher = TeacherModel.query.get_or_404(teacher_id)
        return teacher

    @jwt_required()
    def delete(self, teacher_id):
        teacher = TeacherModel.query.get_or_404(teacher_id)

        db.session.delete(teacher)
        db.session.commit()

        return {"message": "Teacher deleted."}

