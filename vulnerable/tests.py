# -*- coding: utf-8 -*-
from __future__ import unicode_literals
from vvda import settings as project_settings
from django.test import TestCase
from django.conf import settings
from django.contrib.auth.hashers import get_hasher


class ApplicationSmokeTests(TestCase):

    def test_home_page_available(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)


class SecurityConfigurationTests(TestCase):

    def test_debug_disabled(self):
        self.assertFalse(project_settings.DEBUG)

    def test_secure_password_hasher(self):
        self.assertEqual(get_hasher().algorithm, 'pbkdf2_sha256')

    def test_allowed_hosts_restricted(self):
        self.assertNotIn('*', settings.ALLOWED_HOSTS)

    def test_cors_restricted(self):
        self.assertFalse(
            getattr(settings, 'CORS_ORIGIN_ALLOW_ALL', False)
        )

    def test_secure_file_permissions(self):
        self.assertEqual(settings.FILE_UPLOAD_PERMISSIONS, 0o640)

from vulnerable.forms import RegisterForm


class RegistrationSecurityTests(TestCase):

    def test_registration_fields_are_restricted(self):
        form = RegisterForm()

        allowed_fields = {
            'username',
            'email',
            'password'
        }

        self.assertEqual(
            set(form.fields.keys()),
            allowed_fields
        )

from vulnerable.serializers import ServerSerializer
from vulnerable.views import ServerViewSet
from rest_framework.permissions import IsAdminUser


class ApiSecurityTests(TestCase):

    def test_password_field_configuration(self):
        serializer = ServerSerializer()
        self.assertTrue(
            serializer.fields['password'].write_only
        )

    def test_server_permission_configuration(self):
        self.assertIn(
            IsAdminUser,
            ServerViewSet.permission_classes
        )