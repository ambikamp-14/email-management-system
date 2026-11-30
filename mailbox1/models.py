from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User


class Email(models.Model):

    FOLDER_CHOICES = [
        ('inbox', 'Inbox'),
        ('sent', 'Sent'),
        ('drafts', 'Drafts'),
        ('archive', 'Archive'),
        ('trash', 'Trash'),
    ]

    CATEGORY_CHOICES = [
        ('personal', 'Personal'),
        ('work', 'Work'),
        ('important', 'Important'),
        ('other', 'Other'),
    ]

    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='emails'
    )

    sender = models.EmailField()

    recipient = models.EmailField()

    subject = models.CharField(
        max_length=255,
        blank=True
    )

    body = models.TextField(blank=True)

    folder = models.CharField(
        max_length=20,
        choices=FOLDER_CHOICES,
        default='inbox'
    )

    category = models.CharField(
        max_length=20,
        choices=CATEGORY_CHOICES,
        default='other'
    )

    starred = models.BooleanField(default=False)

    read = models.BooleanField(default=False)

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return self.subject or "(No Subject)"

    class Meta:
        ordering = ['-created_at']


class Contact(models.Model):

    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='contacts'
    )

    name = models.CharField(max_length=100)

    email = models.EmailField()

    phone = models.CharField(
        max_length=20,
        blank=True
    )

    notes = models.TextField(blank=True)

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.name