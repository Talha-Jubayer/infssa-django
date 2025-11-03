from django import forms
from .models import UserProfile  # Import your model
# from captcha.fields import ReCaptchaField

class UserProfileForm(forms.ModelForm):
    # recaptcha = ReCaptchaField()
    class Meta:
        model = UserProfile
        fields = [
            'full_name', 'email', 'mobile', 'user_name', 'password', 'present_address', 'permanent_address',
            'hall', 'degree_earned', 'du_session','registration_number',
            'designation', 'organization', 'photo'
        ]
        # fields = [
        #     'name', 'email', 'mobile', 'date_of_birth', 'gender', 'blood_group',
        #     'father_name', 'mother_name', 'present_address', 'permanent_address',
        #     'hall', 'degree_earned', 'du_session','details',
        #     'designation', 'organization', 'photo', 'facebook'
        # ]
        # widgets = {
        #     'date_of_birth': forms.TextInput(attrs={'placeholder': 'Day-Month-Year'}),
        # }
    # Optional custom validation or methods can go here if needed
