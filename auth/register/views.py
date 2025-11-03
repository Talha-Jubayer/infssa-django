from django.shortcuts import redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User, Group
from django.contrib import messages
from django.conf import settings
from auth.views import AuthView
from auth.helpers import send_verification_email
from auth.models import Profile
import uuid


class RegisterView(AuthView):
    # def get(self, request):
    #     if request.user.is_authenticated:
    #         # If the user is already logged in, redirect them to the home page or another appropriate page.
    #         return redirect("index")  # Replace 'index' with the actual URL name for the home page

    #     # Render the login page for users who are not logged in.
    #     return super().get(request)

    def post(self, request):
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = '123456'   #request.POST.get("password")
        mobile = request.POST.get("mobile")
        date_of_birth = request.POST.get("date_of_birth")
        gender = request.POST.get("gender")
        blood_group = request.POST.get("blood_group")
        hall = request.POST.get("hall")
        du_session = request.POST.get("du_session")
        degree_earned = request.POST.get("degree_earned")
        # place_status = request.POST.get('place_status')
        country = request.POST.get('country')
        comp_name = request.POST.get("comp_name")
        facebook = request.POST.get("facebook")
        linkedin = request.POST.get("linkedin")
        isvarified = True

        # Check if a user with the same username or email already exists
        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already exists.")
            isvarified = False
            return redirect("register")


        # Create the user and set their password
        created_user = User.objects.create_user(username=username, email=email, password=password)
        created_user.set_password(password)
        created_user.save()

        # Add the user to the 'client' group (or any other group you want to use as default for new users)
        user_group, created = Group.objects.get_or_create(name="Member")
        created_user.groups.add(user_group)

        # Generate a token and send a verification email here
        token = str(uuid.uuid4())

        # Set the token in the user's profile
        user_profile, created = Profile.objects.get_or_create(user=created_user)
        user_profile.email_token = token
        user_profile.email = email
        user_profile.name = username
        user_profile.mobile = mobile
        user_profile.date_of_birth = date_of_birth
        user_profile.gender = gender
        user_profile.blood_group = blood_group
        user_profile.du_session = du_session
        user_profile.hall = hall
        user_profile.degree_earned = degree_earned
        user_profile.country = country
        user_profile.comp_name = comp_name
        user_profile.facebook = facebook
        user_profile.linkedin = linkedin
        user_profile.save()

        authenticated_user = authenticate(request, email=email, password=password)
        if authenticated_user is not None:
            # Login the user if authentication is successful
            login(request, authenticated_user)


        messages.success(request, "Member Added Successfully")
        return redirect('index')



        # send_verification_email(email, token)

        # if settings.EMAIL_HOST_USER and settings.EMAIL_HOST_PASSWORD:
        #     messages.success(request, "Verification email sent successfully")
        # else:
        #     messages.error(request, "Email settings are not configured. Unable to send verification email.")

        # request.session['email'] = email ## Save email in session
        # # Redirect to the verification page after successful registration
        # return redirect("verify-email-page")
