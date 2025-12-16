from django.test import SimpleTestCase  # test server............
from django.urls import reverse


class MessagePageTest(SimpleTestCase):

    def test_url(self):
        respons = self.client.get("//")
        self.assertEqual(respons.status_code, 200)


    def test_template_name(self):
        respons = self.client.get(reverse('messege'))
        self.assertTemplateUsed(respons, 'home.html')

    def test_template_content(self):
        respons = self.client.get('//')
        self.assertContains(respons, '<h1>به وب‌سایت ما خوش آمدید 67</h1>')
