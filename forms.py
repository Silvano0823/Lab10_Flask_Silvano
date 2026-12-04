
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, IntegerField
from wtforms.validators import DataRequired, Email, Length


class RegistrationForm(FlaskForm):
    username = StringField("Username", validators=[DataRequired(), Length(min=3, max=150)])
    email = StringField(
        "Email",
        validators=[DataRequired(), Email(), Length(max=150)],
        description="Enter a valid email address."
    )
    password = PasswordField("Password", validators=[DataRequired(), Length(min=6)])
    submit = SubmitField("Register")


class LoginForm(FlaskForm):
    username = StringField("Username", validators=[DataRequired()])
    password = PasswordField("Password", validators=[DataRequired()])
    submit = SubmitField("Login")


class StudentForm(FlaskForm):
    name = StringField("Full Name", validators=[DataRequired()])
    course = StringField("Course", validators=[DataRequired()])
    year_level = IntegerField("Year Level", validators=[DataRequired()])
    submit = SubmitField("Add Student")
