from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """An account that signs in with a unique email address."""

    email = models.EmailField(unique=True)
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']


class MemberProfile(models.Model):
    class MemberType(models.TextChoices):
        STUDENT = 'student', 'Student'
        PROFESSIONAL = 'professional', 'Working professional'

    user = models.OneToOneField(
        'accounts.User',
        on_delete=models.CASCADE,
        related_name='profile',
    )
    display_name = models.CharField(max_length=100, blank=True)
    member_type = models.CharField(
        max_length=20,
        choices=MemberType.choices,
        blank=True,
    )
    broad_location = models.CharField(
        max_length=100,
        blank=True,
        help_text='Use a city or region only; do not enter a street address.',
    )
    field_of_study_or_work = models.CharField(max_length=120, blank=True)
    skills = models.CharField(max_length=300, blank=True)
    bio = models.CharField(max_length=500, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['display_name', 'id']
        verbose_name = 'member profile'
        verbose_name_plural = 'member profiles'

    def __str__(self):
        return self.display_name or self.user.email

# Create your models here.
