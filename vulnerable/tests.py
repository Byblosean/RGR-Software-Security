# -*- coding: utf-8 -*-
from __future__ import unicode_literals

from django.test import TestCase


class ApplicationSmokeTests(TestCase):

    def test_home_page_available(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)