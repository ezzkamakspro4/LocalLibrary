from django.test import TestCase
from django.urls import reverse


class CatalogSearchTests(TestCase):
    fixtures = ["demo"]

    def test_title_fragment(self):
        response = self.client.get(reverse("books"), {"q": "дочка"})
        self.assertContains(response, "Капитанская дочка")
        self.assertNotContains(response, "Шинель")

    def test_no_match(self):
        response = self.client.get(reverse("books"), {"q": "xyz"})
        self.assertContains(response, "Книги не найдены")
