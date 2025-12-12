from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, TextAreaField, DateField, SelectField, EmailField
from wtforms.validators import DataRequired, Email, Length, EqualTo

class RegistrationForm(FlaskForm):
    username = StringField("Username", validators=[DataRequired(), Length(3,80)])
    email = StringField("Email", validators=[DataRequired(), Email()])
    password = PasswordField("Password", validators=[DataRequired(), Length(6,128)])
    confirm_password = PasswordField("Confirm", validators=[DataRequired(), EqualTo("password")])
    role = SelectField("Role", choices=[("employee","Employee"), ("manager","Manager")])
    submit = SubmitField("Register")

class LoginForm(FlaskForm):
    email = EmailField("Email", validators=[DataRequired()])
    password = PasswordField("Password", validators=[DataRequired()])
    submit = SubmitField("Login")

class LeaveForm(FlaskForm):
    leave_type = SelectField("Leave Type", choices=[("Annual","Annual"), ("Sick","Sick"), ("Casual","Casual"), ("Other","Other")])
    start_date = DateField("Start Date", validators=[DataRequired()], format='%Y-%m-%d')
    end_date = DateField("End Date", validators=[DataRequired()], format='%Y-%m-%d')
    reason = TextAreaField("Reason")
    submit = SubmitField("Apply")
