from django.contrib import admin
from .models import Book


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'isbn', 'genre', 'is_checked_out', 'location_identifier')
    search_fields = ('title', 'author', 'isbn')
    list_filter = ('genre', 'is_checked_out')
