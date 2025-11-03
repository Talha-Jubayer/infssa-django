
# # Register your models here.
# from django.utils.html import format_html
# from django.contrib import admin
# from .models import UserProfile

# class UserProfileAdmin(admin.ModelAdmin):
#     list_display = ('f_name', 'email', 'photo', 'du_session','degree_earned', 'designation', 'organization', 'present_address')
#     search_fields = ('f_name', 'mobile', 'hall', 'du_session')
#     list_filter = ('f_name', 'du_session','degree_earned')

#     # Add ordering to your admin interface
#     ordering = ('f_name','du_session')

#     def photo(self, obj):
#         if obj.photo:
#             return format_html('<img src="{}" style="width: 100px; height:100px;" />'.format(obj.photo.url))
#         else:
#             return 'No Image Found'

#     photo.short_description = 'Profile Photo'

# admin.site.register(UserProfile, UserProfileAdmin)
