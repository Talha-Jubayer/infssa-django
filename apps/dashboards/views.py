from django.views.generic import TemplateView
from web_project import TemplateLayout
from django.shortcuts import render, redirect
from .forms import ContactFormModelForm
from django.contrib import messages
from django.conf import settings

# from apps.profiles.models import UserProfile
from django.urls import reverse_lazy,reverse
from django.views.generic.edit import FormView
from .forms import UserProfileForm

from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from .serializers import ContactFormSerializer

# Mail
from django.core.mail import send_mail,EmailMessage
from django.conf import settings
from django.template.loader import render_to_string
from django.utils.html import strip_tags

from apps.profiles.models import UserProfile
from django.contrib.auth.models import User,Group
from django.utils.encoding import force_bytes
from django.utils.http import urlsafe_base64_encode,urlsafe_base64_decode
from .tokens import account_activation_token
from django.utils.encoding import force_str
from django.db import IntegrityError

"""
This file is a view controller for multiple pages as a module.
Here you can override the page view layout.
Refer to dashboards/urls.py file for more pages.
"""


class DashboardsView(TemplateView):
    # Predefined function
    def get_context_data(self, **kwargs):
        # A function to init the global layout. It is defined in web_project/__init__.py file
        context = TemplateLayout.init(self, super().get_context_data(**kwargs))

        return context

def index(request):
    return render(request, 'index.html')

def about(request):
    return render(request, 'about.html')

# def contact(request):
#     return render(request, 'contact.html')

def faq(request):
    return render(request, 'faq.html')

# def members(request):
#     return render(request, 'members.html')
def members(request):
    context = {
        'BASE_URL': settings.BASE_URL
    }
    return render(request, 'members.html', context)

def mision_vision(request):
    return render(request, 'mision-vision.html')

def executive_committee(request):
    return render(request, 'executive-committee.html')

def notice(request):
    return render(request, 'notice.html')

def single_profile(request):
    context = {
        'BASE_URL': settings.BASE_URL
    }
    return render(request, 'single-profile.html', context)

def registration(request):
    context = {
        'BASE_URL': settings.BASE_URL
    }
    return render(request, 'registration.html',context)

def membership_card(request):
    return render(request, 'membership_card.html')

def greetings(request):
    return render(request, 'greetings.html')

def error(request):
    return render(request, 'error.html')

def contact_view(request):
    if request.method == "POST":
        form = ContactFormModelForm(request.POST)
        if form.is_valid():
            form.save()  # Save the form data to the database
            messages.success(request, 'Your message has been sent successfully! One of our Admin will reach you soon.')
            return redirect('contact')  # Redirect to a success page
        else:
            messages.error(request, 'There was an error with your submission. Please check the form.')
            print(form.errors)
    else:
        form = ContactFormModelForm()

    return render(request, 'contact.html', {'form': form})

# class ContactFormAPIView(APIView):
#     def post(self, request):
#         serializer = ContactFormSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()  # Save the form data to the database
#             return Response({'message': 'Your message has been sent successfully! One of our Admin will reach you soon.'}, status=status.HTTP_201_CREATED)
#         else:
#             return Response({'errors': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)
#         return render(request, 'contact.html', {'form': form})


class UserProfilesCreate(FormView):
    template_name = 'registration.html'
    form_class = UserProfileForm
    success_url = reverse_lazy('index')

    def form_valid(self, form):
        # form.save()
        # messages.success(self.request, 'Profile Added successfully!')
        # # For example, save the data to the database
        # return super().form_valid(form)
        try:
            user_profile = form.save(commit=False)  # Don't create the user yet
            user_profile.is_active = False # initially user is inactive
            user_profile.save()

            # Send activation email
            user = User.objects.create_user(username=user_profile.user_name, email=user_profile.email, password=user_profile.password) #create user with provided information
            user.set_password(user_profile.password)
            user.is_active = False # initially user is inactive
            user.save()

            user_group, created = Group.objects.get_or_create(name="INFSAA-Members")
            user.groups.add(user_group)

            context = {
                'user': user,
                'uid': urlsafe_base64_encode(force_bytes(user.pk)),
                'token': account_activation_token.make_token(user),
                'activation_link': self.request.build_absolute_uri(reverse('activate', kwargs={'uidb64': urlsafe_base64_encode(force_bytes(user.pk)), 'token': account_activation_token.make_token(user)})),
            }
            subject = "INFSAA Account Confirmation"
            template_name = "welcome_email.html"
            recipient_list = [user_profile.email]

            if send_custom_email(subject, template_name, recipient_list, context):
                messages.success(self.request, 'A confirmation email has been sent. Please check your inbox to activate your account.')
                return redirect('activation_pending') # redirect to a page that says activation is pending
            else:
                print(f'ERROR: {subject},{template_name}, {recipient_list}')
                messages.error(self.request, 'Error sending activation email.', {error})
                user.delete() # delete the user if the mail is not sent
                user_profile.delete() # delete the profile if the mail is not sent
                return self.render_to_response(self.get_context_data(form=form))  # Redisplay the form

        except IntegrityError:  # Catch duplicate username/email
            form.add_error('user_name', "A user with that username already exists.")
            messages.error(self.request, 'Username already exists! Try a different user name. ')
            return self.form_invalid(form)  # Return to form with errors

        except Exception as e:  # Catch other potential errors
            form.add_error(None, "An error occurred during registration. Please try again.")
            print(f"Error during registration: {e}") # Log the error for debugging
            return self.form_invalid(form)  # Return to form with errors

    def form_invalid(self, form):
        messages.error(self.request, f'Error: {form.errors}')
        return self.render_to_response(self.get_context_data(form=form))

    def get_context_data(self, **kwargs):
        context = TemplateLayout.init(self, super().get_context_data(**kwargs))
        return context


def send_custom_email(subject, template_name, recipient_list, context=None):
    """
    Sends an email using Zoho Mail server with custom domain.
    """
    try:
        html_message = render_to_string(template_name, context)  # Render HTML template
        plain_message = strip_tags(html_message)  # Create plain text version for non-HTML clients
        print(f"Rendering template: {template_name}")
        print(f"Sending to: {recipient_list}")
        print(settings.EMAIL_HOST_USER)
        send_mail= EmailMessage(
            subject,
            html_message,  # HTML message
            settings.EMAIL_HOST_USER,  # Your custom domain email
            recipient_list,
        )
        send_mail.content_subtype = 'html'  # Important: Set content subtype to HTML
        send_mail.send()
        return True  # Email sent successfully
    except Exception as e:
        print(f"Error sending email: {e}") #Log the error for debugging
        return False # Email sending failed


# # Example usage:
# subject = "INFSAA Account Confirmation"
# template_name = "welcome_email.html"

# context = {
#     "user_name": "Talha",  # Example data for the template
#     "message": "This is a test HTML email sent from your Django application using Zoho Mail.",
#     "link": "https://www.example.com", # Example link
# }
# recipient_list = ["talhajubayer321@gmail.com", "teamb2bsolver@gmail.com"]  # Replace with actual recipient emails

# if send_custom_email(subject, template_name, recipient_list):
#     print("Email sent successfully!")
# else:
#     print("Email sending failed.")


def activate(request, uidb64, token):
    try:
        uid = force_str(urlsafe_base64_decode(uidb64))
        user = User.objects.get(pk=uid)
    except (TypeError, ValueError, OverflowError, User.DoesNotExist):
        user = None

    if user is not None and account_activation_token.check_token(user, token):
        user.is_active = True
        user.is_staff = True
        user.save()
        messages.success(request, 'Thank you for activating your account!')
        return redirect('/admin/')  # Redirect to login or a welcome page
    else:
        messages.error(request, 'The activation link is invalid!')
        return redirect('registration') # redirect to signup page if the link is invalid

def activation_pending(request):
    return render(request, 'activation_pending.html') # renders the activation pending page
