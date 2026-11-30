# -*- coding: utf-8 -*-
from django import forms
from django.contrib.auth.models import User


class RegisterForm(forms.ModelForm):

    class Meta:
        model = User
        fields = ['username', 'email', 'password']

    def save(self, commit=True):
        user = super(RegisterForm, self).save(commit=False)
        user.set_password(self.cleaned_data["password"])

        user.is_staff = False
        user.is_superuser = False

        if commit:
            user.save()

        return user