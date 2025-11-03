from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import UserProfilerViewSet, UserProfileDetail,UserProfilesUpdate
from .views import generate_membership_card

# Set up the router for the API viewset
router = DefaultRouter()
router.register(r'userProfiles', UserProfilerViewSet)

# URL patterns
urlpatterns = [
    # Profile form view
    # path(
    #     "",
    #     UserProfilesCreate.as_view(template_name="registration.html"),
    #     name="registration",
    # ),
    path(
        "update/<int:pk>/",
        UserProfilesUpdate.as_view(template_name="update_profile.html"),
        name="Update-profile",
    ),
    # API routes
    path('api/', include(router.urls)),
    path('api/<int:pk>', UserProfileDetail.as_view(), name='userprofile-detail'),
    path('api/userdata/', UserProfileDetail.as_view(), name='user-profile'),
    path('api/generate_membership_card/<int:user_id>/', generate_membership_card, name='membership_card'),
]
