# Register your models here.
from django.contrib import admin
from .models import ContactForm
from apps.profiles.models import UserProfile
from django.utils.html import format_html

# ContactFormAdmin Configuration
class ContactFormAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'mobile', 'subject', 'message')  # Added mobile and subject
    search_fields = ('name', 'email', 'mobile', 'subject', 'message') # Added mobile and subject and message

admin.site.register(ContactForm,ContactFormAdmin)

# UserProfileAdmin Configuration
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'photo_tag', 'du_session', 'degree_earned', 'designation', 'organization', 'present_address')
    search_fields = ('full_name', 'mobile', 'hall', 'du_session')
    list_filter = ('full_name', 'du_session', 'degree_earned')

    # Add ordering to your admin interface
    ordering = ('full_name', 'du_session')

    # Display profile photo
    def photo_tag(self, obj):
        if obj.photo:
            return format_html('<img src="{}" style="width: 100px; height:100px;" />'.format(obj.photo.url))
        else:
            return 'No Image Found'
    photo_tag.short_description = 'Profile Photo'

admin.site.register(UserProfile, UserProfileAdmin)
