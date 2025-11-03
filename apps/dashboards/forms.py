from django import forms
from .models import ContactForm
from apps.profiles.models import UserProfile
from django_recaptcha.fields import ReCaptchaField

class ContactFormModelForm(forms.ModelForm):
    # captcha = ReCaptchaField(label='')
    class Meta:
        model = ContactForm
        fields = ['name', 'email', 'mobile', 'subject', 'message']

class UserProfileForm(forms.ModelForm):
    # captcha = ReCaptchaField(label='')
    class Meta:
        model = UserProfile
        fields = [
            'full_name', 'email', 'mobile', 'user_name', 'password', 'present_address', 'permanent_address',
            'hall', 'degree_earned', 'du_session','registration_number',
            'designation', 'organization', 'photo',
        ]
        # widgets = {
        #     'date_of_birth': forms.TextInput(attrs={'placeholder': 'Day-Month-Year'}),
        # }
    # Optional custom validation or methods can go here if needed
