from django import forms
from bloodapp.models import User,BloodDonation,BloodRequest,Stock
from django.contrib.auth.forms import UserCreationForm

class SignUpForm(UserCreationForm):

    class Meta:

        model = User

        fields = ['username','email','phone','password1','password2']

class SignInForm(forms.Form):

    username = forms.CharField()

    password = forms.CharField()

class OtpVerifyForm(forms.Form):

    otp = forms.CharField(max_length=10)


class BloodDonationForm(forms.ModelForm):

    class Meta:

        model = BloodDonation

        fields = ['disease','age','gender','address','bloodgroup','unit']


class BloodRequestForm(forms.ModelForm):

    class Meta:

        model = BloodRequest

        fields = ['patient_name','patient_age','reason','bloodgroup','unit','gender']


class BloodStockForm(forms.ModelForm):

    class Meta:

        model = Stock

        fields = ['bloodgroup','unit']

        widgets ={
            "bloodgroup":forms.Select(attrs={"class":"mt-1 block w-full p-2 rounded-lg border-gray-300 focus:ring-blue-500 focus:border-blue-500 shadow-sm"}),
            "unit":forms.TextInput(attrs={"class":"mt-1 block w-full p-2 rounded-lg border-gray-300 focus:ring-blue-500 focus:border-blue-500 shadow-sm"}),
            
        }
        