from django.shortcuts import render, get_object_or_404, redirect
from django.utils import timezone
from .models import Book
from .forms import BookForm


def list_books(request):
    books = Book.objects.order_by('title')
    return render(request, 'books/list.html', {'books': books})


def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)
    return render(request, 'books/detail.html', {'book': book})


def book_create(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('books:list')
    else:
        form = BookForm()
    return render(request, 'books/form.html', {'form': form, 'title': 'Add Book'})


def book_edit(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            return redirect('books:detail', pk=book.pk)
    else:
        form = BookForm(instance=book)
    return render(request, 'books/form.html', {'form': form, 'title': 'Edit Book'})


def book_delete(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == 'POST':
        book.delete()
        return redirect('books:list')
    return render(request, 'books/confirm_delete.html', {'book': book})


def check_out(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == 'POST':
        user_name = request.POST.get('user', '')
        book.check_out(user_name=user_name)
    return redirect('books:detail', pk=pk)


def check_in(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == 'POST':
        book.check_in()
    return redirect('books:detail', pk=pk)
