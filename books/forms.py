from django import forms
from .models import Book


class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = [
            'title', 'author', 'genre', 'isbn', 'publisher', 'publication_year',
            'condition', 'summary', 'location_identifier'
        ]
