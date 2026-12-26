from django.db import models

# Create your models here.

from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):

    ROLE_CHOICES=(
        ("employer","Employer"),
        ("job_seeker","Job Seeker"),
    )

    role = models.CharField(max_length=20,choices=ROLE_CHOICES)

    email = models.EmailField(unique=True)

    phone = models.CharField(max_length=15, blank=True, null=True)


class EmployerProfile(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='employer_profile'
    )

    company_name = models.CharField(max_length=200, blank=True)

    company_description = models.TextField(blank=True)

    location = models.CharField(max_length=200, blank=True)

    created_at = models.DateTimeField(auto_now_add=True, null=True)
    
    updated_at = models.DateTimeField(auto_now=True, null=True)


class JobSeekerProfile(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='job_seeker_profile'
    )

    headline = models.CharField(max_length=200, blank=True)

    skills = models.TextField(blank=True)

    education = models.TextField(blank=True)

    experience = models.TextField(blank=True)

    resume = models.FileField(upload_to='resumes/', blank=True)

    created_at = models.DateTimeField(auto_now_add=True, null=True)

    updated_at = models.DateTimeField(auto_now=True, null=True)

from django.db.models.signals import post_save

def create_profile(sender,instance,created,**kwargs):

    if created:

        if instance.role=="employer":

            EmployerProfile.objects.create(user=instance)

        elif instance.role=="job_seeker":

            JobSeekerProfile.objects.create(user=instance)

post_save.connect(create_profile,User)


from django.core.mail import send_mail
from django.conf import settings

def send_email_after_signup(sender, instance, created, **kwargs):

    if created:

        send_mail(
            subject="Welcome to Job Portal",
            message="Your account has been created successfully.",
           from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[instance.email],
            fail_silently=False
        )

post_save.connect(send_email_after_signup, User)