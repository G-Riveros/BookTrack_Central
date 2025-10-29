from django.urls import path
from . import views

# urlpatterns = [
#     path('', views.index, name='index'),
# ]

app_name = 'contacts'

urlpatterns = [
    path('', views.ContactListView.as_view(), name='list'),
    path('create/', views.ContactCreateView.as_view(), name='create'),
    path('<int:pk>/edit/', views.ContactUpdateView.as_view(), name='edit'),
    path('<int:pk>/delete/', views.ContactDeleteView.as_view(), name='delete'),
]