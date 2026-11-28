from marshmallow import Schema, fields


# PLAIN Schema: Wala pang relationship
class PlainTeacherSchema(Schema):
    id = fields.Int(dump_only=True)
    name = fields.Str(required=True)

class PlainSubjectSchema(Schema):
    id = fields.Int(dump_only=True)
    name = fields.Str(required=True)

class PlainStudentSchema(Schema):
    id = fields.Int(dump_only=True)
    name = fields.Str(required=True)
    email = fields.Email(required=True)


# FULL Schema
# dump_only = GET (No need sa POST)
class TeacherSchema(PlainTeacherSchema):
    subjects = fields.List(
        fields.Nested(PlainSubjectSchema()), dump_only=True
    )

class StudentSchema(PlainStudentSchema):
    subjects = fields.List(
        fields.Nested(PlainSubjectSchema()), dump_only=True
    )

class SubjectSchema(PlainSubjectSchema):
    teacher_id = fields.Int(required=True, load_only=True)
    teacher = fields.Nested(PlainTeacherSchema(), dump_only=True)

    # students
    students = fields.List(
        fields.Nested(PlainStudentSchema()), dump_only=True
    )

# dump_only - GET (No need sa POST)
# load_only - POST (Di siya lalabas sa GET)
class UserSchema(Schema):
    id = fields.Int(dump_only=True)
    username = fields.Str(required=True)
    password = fields.Str(required=True, load_only=True)


