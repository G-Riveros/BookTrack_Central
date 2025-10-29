# from django.shortcuts import render
# from django.http import HttpResponse
# # Create your views here.

# def index(request):
#     return HttpResponse("Hello from Contacts!")

from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from .models import Contact
from .forms import ContactForm

class ContactListView(ListView):
    model = Contact
    template_name = 'contacts/list.html'
    context_object_name = 'contacts'
    paginate_by = 20

class ContactCreateView(CreateView):
    model = Contact
    form_class = ContactForm
    template_name = 'contacts/form.html'
    success_url = reverse_lazy('contacts:list')

class ContactUpdateView(UpdateView):
    model = Contact
    form_class = ContactForm
    template_name = 'contacts/form.html'
    success_url = reverse_lazy('contacts:list')

class ContactDeleteView(DeleteView):
    model = Contact
    template_name = 'contacts/confirm_delete.html'
    success_url = reverse_lazy('contacts:list')
