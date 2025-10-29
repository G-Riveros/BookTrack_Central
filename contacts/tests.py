from django.test import TestCase
from django.urls import reverse
from .models import Contact


class ContactModelTest(TestCase):
    def test_create_contact(self):
        c = Contact.objects.create(name='Alice', email='alice@example.com')
        self.assertEqual(str(c), 'Alice <alice@example.com>')


class ContactViewsTest(TestCase):
    def test_list_empty(self):
        resp = self.client.get(reverse('contacts:list'))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, 'No contacts yet', status_code=200)

    def test_create_and_list(self):
        resp = self.client.post(reverse('contacts:create'), {'name': 'Bob', 'email': 'bob@example.com'})
        # CreateView redirects to list on success
        self.assertIn(resp.status_code, (302, 303))
        self.assertTrue(Contact.objects.filter(email='bob@example.com').exists())
