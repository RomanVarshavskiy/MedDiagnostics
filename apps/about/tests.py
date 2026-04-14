from django.test import TestCase
from django.urls import reverse


class AboutViewsTest(TestCase):
    def test_history_page(self):
        """Проверка страницы истории"""
        response = self.client.get(reverse("about:history"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "about/history.html")

    def test_mission_page(self):
        """Проверка страницы миссии"""
        response = self.client.get(reverse("about:mission"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "about/mission.html")

    def test_team_page(self):
        """Проверка страницы команды"""
        response = self.client.get(reverse("about:team"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "about/team.html")
