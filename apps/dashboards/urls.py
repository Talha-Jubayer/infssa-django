from django.urls import path
from .views import DashboardsView
from . import views
from .views import contact_view,UserProfilesCreate,send_custom_email
# from django.contrib.auth.decorators import login_required



urlpatterns = [
    # path(
    #     "index",(DashboardsView.as_view(template_name="index.html")),
    #     name="index",
    # ),

    path('', views.index, name='index'),
    path('about', views.about, name='about'),
    path('executive-committee', views.executive_committee, name='executive-committee'),
    # path('contact', views.contact, name='contact'),
    path('faq', views.faq, name='faq'),
    path('members', views.members, name='members'),
    path('single_profile/', views.single_profile, name='single-profile'),
    path('mision-vision', views.mision_vision, name='mision_vision'),
    path('notice', views.notice, name='notice'),
    path('membership_card', views.membership_card, name='membership_card'),
    # path('greetings', views.send_custom_email, name='greetings'),
    # path('greetings', views.greetings, name='greetings'),

    path('error', views.error, name='error'),

    path('registration',UserProfilesCreate.as_view(), name='registration'),
    path('contact',  views.contact_view, name='contact'),
    path('activate/<uidb64>/<token>/', views.activate, name='activate'),
    path('activation_pending/', views.activation_pending, name='activation_pending'),
]
