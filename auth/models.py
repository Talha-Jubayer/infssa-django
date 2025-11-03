from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver

class Profile(models.Model):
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
        ("Master's","Master's"),
        ("Mphil","MPhil"),
        ("PhD","PhD"),
    ]
    INFS_BATCH = [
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
    ]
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
    ('2020-21', '2020-21')
    ]
    HALL_CHOICES = [
    ('Fazlul Huq Muslim Hall', 'Fazlul Huq Muslim Hall'),
    ('Dr. Muhammad Shahidullah Hall', 'Dr. Muhammad Shahidullah Hall'),
    ('Kabi Sufia Kamal Hall', 'Kabi Sufia Kamal Hall'),
    ('Ruqayyah Hall', 'Ruqayyah Hall'),
    ('Shamsun Nahar Hall', 'Shamsun Nahar Hall'),
    ('Amar Ekushey Hall', 'Amar Ekushey Hall'),
    ('Salimullah Muslim Hall', 'Salimullah Muslim Hall'),
    ('Jagannath Hall', 'Jagannath Hall'),
    ('Shahid Sergeant Zahurul Huq Hall', 'Shahid Sergeant Zahurul Huq Hall'),
    ('Surja Sen Hall', 'Surja Sen Hall'),
    ('Haji Muhammad Mohsin Hall', 'Haji Muhammad Mohsin Hall'),
    ('Kabi Jasimuddin Hall', 'Kabi Jasimuddin Hall'),
    ('A.F. Rahman Hall', 'A.F. Rahman Hall'),
    ('Muktijoddha Ziaur Rahman Hall', 'Muktijoddha Ziaur Rahman Hall'),
    ('Jatir Janak Bangabandhu Sheikh Mujibur Rahman Hall', 'Jatir Janak Bangabandhu Sheikh Mujibur Rahman Hall'),
    ('Bangladesh-Kuwait Maitree Hall', 'Bangladesh-Kuwait Maitree Hall'),
    ('Sir P.J. Hartog International Hall', 'Sir P.J. Hartog International Hall'),
    ('Bangamata Sheikh Fazilatunnesa Mujib Hall', 'Bangamata Sheikh Fazilatunnesa Mujib Hall'),
    ('Bijoy Ekattor Hall', 'Bijoy Ekattor Hall'),
    ('Nawab Faizunnessa Chowdhurani Chhatrinibash', 'Nawab Faizunnessa Chowdhurani Chhatrinibash'),
    ('Nabab Foyzunnessa Chowdhurani Hostel', 'Nabab Foyzunnessa Chowdhurani Hostel'),
    ('IBA Hostel', 'IBA Hostel'),
    ('Dr. Qudrat-E-Khuda Hostel', 'Dr. Qudrat-E-Khuda Hostel'),
    ('Shahid Athlet Sultana Kamal Hostel', 'Shahid Athlet Sultana Kamal Hostel'),
    ]
    COUNTRY_CHOICES = [
    ('Australia', 'Australia'),
    ('Bangladesh', 'Bangladesh'),
    ('Belarus', 'Belarus'),
    ('Brazil', 'Brazil'),
    ('Canada', 'Canada'),
    ('China', 'China'),
    ('France', 'France'),
    ('Germany', 'Germany'),
    ('India', 'India'),
    ('Indonesia', 'Indonesia'),
    ('Italy', 'Italy'),
    ('Japan', 'Japan'),
    ('Korea', 'Korea, Republic of'),
    ('Mexico', 'Mexico'),
    ('Philippines', 'Philippines'),
    ('Russia', 'Russian Federation'),
    ('South Africa', 'South Africa'),
    ('Thailand', 'Thailand'),
    ('Turkey', 'Turkey'),
    ('Ukraine', 'Ukraine'),
    ('United Arab Emirates', 'United Arab Emirates'),
    ('United Kingdom', 'United Kingdom'),
    ('United States', 'United States'),
]
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    email_token = models.CharField(max_length=100, blank=True, null=True)
    forget_password_token = models.CharField(max_length=100, blank=True, null=True)
    is_verified = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    username = models.CharField(max_length=100, blank=True, null=False)
    email = models.EmailField(max_length=100, unique=True)  # Use unique=True for unique email addresses
    mobile = models.CharField(max_length=15, blank=True, null=True)
    # date_of_birth = models.DateField(blank=True, null=True)
    # gender = models.CharField(max_length=10, choices=GENDER_CHOICES,blank=True, null=True)
    # blood_group = models.CharField(max_length=3, choices=BLOOD_GROUP_CHOICES,blank=True, null=True)
    # father_name = models.CharField(max_length=100, blank=True, null=True)
    # mother_name = models.CharField(max_length=100, blank=True, null=True)
    # present_address = models.CharField(max_length=100, blank=True, null=True)
    # permanent_address = models.CharField(max_length=100, blank=True, null=True)

    # hall = models.CharField(max_length=80, choices=HALL_CHOICES, blank=True, null=True)
    # infs_batch = models.CharField(max_length=80, choices= INFS_BATCH, blank=True, null=True)
    # du_session = models.CharField(max_length=80, choices= DU_SESSION, blank=True, null=True)
    # degree_earned = models.CharField(max_length=80,choices= DEGREE_EARNED ,blank=True, null=True)

    #  # Career info
    # occupation = models.CharField(max_length=100, blank=True, null=True)
    # designation = models.CharField(max_length=100, blank=True, null=True)
    # organization = models.CharField(max_length=100, blank=True, null=True)
    # address = models.CharField(max_length=100, blank=True, null=True)

    # # country = models.CharField(max_length=80, choices=COUNTRY_CHOICES,blank=True, null=True)
    # # comp_name = models.CharField(max_length=100, blank=True, null=True)
    # photo = models.ImageField(upload_to='src/assets/img/photos/', blank=True, null=True)
    # facebook = models.CharField(max_length=80,blank=True, null=True)
    # linkedin = models.CharField(max_length=80,blank=True, null=True)

    def __str__(self):
        return self.user.username

    @receiver(post_save, sender=User)
    def create_profile(sender, instance, created, **kwargs):
        if created:
            Profile.objects.create(user=instance, email=instance.email)


    class Meta:
        verbose_name = "User Profile"
        verbose_name_plural = "User Profiles"
