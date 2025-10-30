from django.urls import path
from . import views

app_name = 'books'

urlpatterns = [
    path('', views.list_books, name='list'),
    path('add/', views.book_create, name='add'),
    path('<int:pk>/', views.book_detail, name='detail'),
    path('<int:pk>/edit/', views.book_edit, name='edit'),
    path('<int:pk>/delete/', views.book_delete, name='delete'),
    path('<int:pk>/checkout/', views.check_out, name='checkout'),
    path('<int:pk>/checkin/', views.check_in, name='checkin'),
]
