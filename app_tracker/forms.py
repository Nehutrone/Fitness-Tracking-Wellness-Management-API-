from django  import forms
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm
from django.contrib.auth.models import User
from .models import UserProfile

class RegistrationForm(UserCreationForm):
    email=forms.EmailField(required=True)
    class Meta:
        model=User
        fields=['username','email','password1','password2']

class LoginForm(AuthenticationForm):
    username=forms.CharField()
    password=forms.CharField(widget=forms.PasswordInput)


class  ProfileForm(forms.ModelForm):
    class Meta:
        model= UserProfile
        fields=['profile_pic','full_name','age','gender','height','weight','activity_level','goal','target_weight','daily_calorie_goal']

