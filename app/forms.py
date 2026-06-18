from django import forms
from django.contrib.auth.forms import UserCreationForm
from app.models import CustomUser,School,Student
from django import forms




class SignUpForm(UserCreationForm):
    gender_choices = (('male','male'),('female','female'))
    gender=forms.ChoiceField(choices=gender_choices,widget=forms.RadioSelect)
    role_choices = (('student', 'student'), ('admin', 'admin'))
    role=forms.ChoiceField(choices=role_choices)
    class Meta:
        model=CustomUser
        fields=('username','password1','password2','email','first_name','last_name','phone','gender','role')

class LoginForm(forms.Form):
    username = forms.CharField()
    password = forms.CharField(widget=forms.PasswordInput)



class SchoolForm(forms.ModelForm):
    class Meta:
        model = School
        fields='__all__'

class StudentForm(forms.ModelForm):
    class Meta:
        model=Student
        fields=('name','age','place')