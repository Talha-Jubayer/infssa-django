# Create your models here.
import uuid
from django.db import models
from django.utils.html import format_html
from django.contrib.auth.models import User
# from django.db.models.signals import post_save
# from django.dispatch import receiver
# from django.utils.safestring import mark_safe

class UserProfile(models.Model):
    BLOOD_GROUP_CHOICES = [
        ('A+', 'A+'),
        ('A-', 'A-'),
        ('B+', 'B+'),
        ('B-', 'B-'),
        ('AB+', 'AB+'),
        ('AB-', 'AB-'),
        ('O+', 'O+'),
        ('O-', 'O-'),
    ]
    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
    ]
    DEGREE_EARNED =[
        ("Graduation","Graduation"),
        ("Masters","Masters"),
        ("M.Phil","M.Phil"),
        ("Ph.D","Ph.D"),
    ]
    # INFS_BATCH = [
    # ('1st batch', '1st batch'),
    # ('2nd batch', '2nd batch'),
    # ('3rd batch', '3rd batch'),
    # ('4th batch', '4th batch'),
    # ('5th batch', '5th batch'),
    # ('6th batch', '6th batch'),
    # ('7th batch', '7th batch'),
    # ('8th batch', '8th batch'),
    # ('9th batch', '9th batch'),
    # ('10th batch', '10th batch'),
    # ('11th batch', '11th batch'),
    # ('12th batch', '12th batch'),
    # ('13th batch', '13th batch'),
    # ('14th batch', '14th batch'),
    # ('15th batch', '15th batch'),
    # ('16th batch', '16th batch'),
    # ('17th batch', '17th batch'),
    # ('18th batch', '18th batch'),
    # ('19th batch', '19th batch'),
    # ('20th batch', '20th batch'),
    # ('21st batch', '21st batch'),
    # ('22nd batch', '22nd batch'),
    # ('23rd batch', '23rd batch'),
    # ('24th batch', '24th batch'),
    # ('25th batch', '25th batch'),
    # ('26th batch', '26th batch'),
    # ]
    DU_SESSION = [
    ('1997-98', '1997-98'),
    ('1998-99', '1998-99'),
    ('1999-00', '1999-00'),
    ('2000-01', '2000-01'),
    ('2001-02', '2001-02'),
    ('2002-03', '2002-03'),
    ('2003-04', '2003-04'),
    ('2004-05', '2004-05'),
    ('2005-06', '2005-06'),
    ('2006-07', '2006-07'),
    ('2007-08', '2007-08'),
    ('2008-09', '2008-09'),
    ('2009-10', '2009-10'),
    ('2010-11', '2010-11'),
    ('2011-12', '2011-12'),
    ('2012-13', '2012-13'),
    ('2013-14', '2013-14'),
    ('2014-15', '2014-15'),
    ('2015-16', '2015-16'),
    ('2016-17', '2016-17'),
    ('2017-18', '2017-18'),
    ('2018-19', '2018-19'),
    ('2019-20', '2019-20'),
    ('2020-21', '2020-21'),
    ('2022-23', '2022-23'),
    ('2023-24', '2023-24'),
    ]
    HALL_CHOICES = [
    ('Fazlul Huq Muslim Hall', 'Fazlul Huq Muslim Hall'),
    ('Dr. Muhammad Shahidullah Hall', 'Dr. Muhammad Shahidullah Hall'),
    ('Amar Ekushey Hall', 'Amar Ekushey Hall'),
    ('Kabi Sufia Kamal Hall', 'Kabi Sufia Kamal Hall'),
    ('Shamsun Nahar Hall', 'Shamsun Nahar Hall'),
    ('Ruqayyah Hall', 'Ruqayyah Hall'),
    ]
    created_at = models.DateTimeField(auto_now_add=True)
    # is_verified = models.BooleanField(default=False)
    # email_token = models.CharField(max_length=100, blank=True, null=True)
    # forget_password_token = models.CharField(max_length=100, blank=True, null=True)

    # account details
    profile_id = models.CharField(max_length=30, unique=True, blank=True, null=True)
    full_name = models.CharField(max_length=100, blank=True, null=False)
    email = models.EmailField(max_length=100, blank=True, null=False)
    # user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True, related_name='userprofile')
    mobile = models.CharField(max_length=15, blank=True, null=False)
    user_name = models.CharField(max_length=100, blank=True, null=False)
    password = models.CharField(max_length=128, blank=True, null=False)
    # date_of_birth = models.DateField(blank=True, null=True)
    # gender = models.CharField(max_length=10, choices=GENDER_CHOICES,blank=True, null=True)
    # blood_group = models.CharField(max_length=3, choices=BLOOD_GROUP_CHOICES,blank=True, null=True)
    # father_name = models.CharField(max_length=100, blank=True, null=True)
    # mother_name = models.CharField(max_length=100, blank=True, null=True)
    present_address = models.CharField(max_length=255, blank=True, null=True)
    permanent_address = models.CharField(max_length=255, blank=True, null=True)
    hall = models.CharField(max_length=80, choices=HALL_CHOICES, blank=True, null=True)
    # infs_batch = models.CharField(max_length=80, choices= INFS_BATCH, blank=True, null=True)
    du_session = models.CharField(max_length=80, choices= DU_SESSION, blank=True, null=True)
    degree_earned = models.CharField(max_length=80,choices= DEGREE_EARNED ,blank=True, null=True)
    registration_number = models.CharField(max_length=15, blank=True, null=True)
    # Career info

    # occupation = models.CharField(max_length=100, blank=True, null=True)
    EMPLOYMENT_STATUS_CHOICES = [
        ('employed', 'Employed'),
        ('unemployed', 'Unemployed'),
    ]

    employment_status = models.CharField(
        max_length=10,
        choices=EMPLOYMENT_STATUS_CHOICES,
        default='unemployed',
        verbose_name="Employment Status"
    )
    designation = models.CharField(max_length=100, blank=True, null=True)
    organization = models.CharField(max_length=100, blank=True, null=True)
    job_search = models.BooleanField(default=False)
    # organization_address = models.CharField(max_length=100, blank=True, null=True)

    # Social links
    facebook = models.CharField(max_length=80,blank=True, null=True)
    # linkedin = models.CharField(max_length=80,blank=True, null=True)
    photo = models.ImageField(upload_to='photos/', blank=True, null=True)
    details = models.TextField(blank=True, null=True)

    def save(self, *args, **kwargs):
        # If profile_id is not already set, generate it
        if not self.profile_id:
            self.profile_id = self.generate_profile_id()  # Make sure you have this method implemented

        # Hash the password if it's not already hashed
        # if self.password:
        #     from django.contrib.auth.hashers import make_password
        #     self.password = make_password(self.password)

        # Call the parent class's save method
        super().save(*args, **kwargs)

    def generate_profile_id(self):
        prefix = 'INFS'
        session = self.du_session  # Use the selected session from user input
        serial = self.get_next_serial(session)  # Get the next available serial for this session
        return f'{prefix}-{session}-{serial}'  # Combine prefix, session, and serial for the profile ID

    def get_next_serial(self, session):
        # Try to get the last profile for the selected session
        last_profile = UserProfile.objects.filter(du_session=session).order_by('-profile_id').first()

        if last_profile is None or not last_profile.profile_id:
            # If no profiles exist for the selected session, start with 001
            return '001'

        try:
            # Extract the last serial number and increment it
            last_serial = int(last_profile.profile_id.split('-')[-1])
            next_serial = f'{last_serial + 1:03}'  # Ensure the serial is always 3 digits (e.g., 001)
        except (ValueError, IndexError):
            # If there's an issue parsing the profile_id, start from 001
            next_serial = '001'

        return next_serial

    def photo_tag(self):
        if self.photo:
            return format_html('<img src="{}" width="100" />'.format(self.photo.url))
        return "No Image"

    photo_tag.short_description = 'Profile Photo'
    photo_tag.allow_tags = True

    def __str__(self):
        return self.full_name

    class Meta:
        verbose_name = "Member Profile"
        verbose_name_plural = "Members Profile"
