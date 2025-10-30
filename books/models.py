from django.db import models
from django.utils import timezone


class Book(models.Model):
    title = models.CharField(max_length=255)
    author = models.CharField(max_length=255)
    genre = models.CharField(max_length=100, blank=True)
    isbn = models.CharField(max_length=50, unique=True)
    publisher = models.CharField(max_length=255, blank=True)
    publication_year = models.PositiveIntegerField(null=True, blank=True)
    condition = models.CharField(max_length=50, blank=True)
    summary = models.TextField(blank=True)
    location_identifier = models.CharField(max_length=50, blank=True)

    # checkout tracking
    is_checked_out = models.BooleanField(default=False)
    checked_out_by = models.CharField(max_length=255, blank=True)
    checked_out_at = models.DateTimeField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def check_out(self, user_name: str | None = None):
        self.is_checked_out = True
        self.checked_out_by = user_name or ''
        self.checked_out_at = timezone.now()
        self.save()

    def check_in(self):
        self.is_checked_out = False
        self.checked_out_by = ''
        self.checked_out_at = None
        self.save()

    def __str__(self):
        return f"{self.title} by {self.author} ({self.isbn})"
