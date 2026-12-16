from datetime import timedelta

from django.contrib.auth.models import User
from django.core.management import call_command
from django.test import TestCase, override_settings
from django.utils import timezone

from .models import Event, Page, SiteSettings


class SiteTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        import tempfile
        with override_settings(MEDIA_ROOT=tempfile.mkdtemp()):
            call_command("seed", verbosity=0)

    def test_every_page_opens(self):
        for page in Page.objects.all():
            self.assertEqual(self.client.get(page.get_absolute_url()).status_code, 200, page.slug)

    def test_bank_details_hidden_until_enabled(self):
        self.assertNotContains(self.client.get("/contact/"), "12420100056296")
        SiteSettings.objects.update(show_bank=True)
        self.assertContains(self.client.get("/contact/"), "12420100056296")

    def test_credit_link_is_set_from_admin(self):
        SiteSettings.objects.update(credit_url="https://example.com/")
        self.assertContains(self.client.get("/"), 'href="https://example.com/"')

    def test_directions_page_has_map(self):
        response = self.client.get("/vazhi/")
        self.assertContains(response, "output=embed")
        self.assertContains(response, "destination=9.4026852")

    def test_only_superuser_sees_and_uses_animation_selector(self):
        self.assertNotContains(self.client.get("/"), "set-intro")
        self.assertEqual(self.client.post("/set-intro/", {"style": "lamp"}).status_code, 403)
        self.client.force_login(User.objects.create_user("staff", password="x-Temple-9182", is_staff=True))
        self.assertNotContains(self.client.get("/"), "set-intro")
        self.assertEqual(self.client.post("/set-intro/", {"style": "lamp"}).status_code, 403)
        self.client.force_login(User.objects.create_superuser("chief", password="x-Temple-9182"))
        self.assertContains(self.client.get("/"), "set-intro")
        self.client.post("/set-intro/", {"style": "lamp"})
        self.assertContains(self.client.get("/"), "opening-lamp")

    def test_past_dates_are_not_shown(self):
        today = timezone.localdate()
        self.assertEqual(Event(start_date=today - timedelta(days=1)).date_text, "")
        self.assertNotEqual(Event(start_date=today).date_text, "")

    def test_admin_screens_open(self):
        self.client.force_login(User.objects.create_superuser("boss", password="x-Temple-9182"))
        for name in ["sitesettings", "page", "timing", "offering", "event", "notice", "contact"]:
            self.assertEqual(self.client.get(f"/admin/website/{name}/").status_code, 200, name)
        home = Page.objects.get(slug="home")
        self.assertEqual(self.client.get(f"/admin/website/page/{home.pk}/change/").status_code, 200)
