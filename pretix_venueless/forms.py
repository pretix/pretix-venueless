from django import forms
from pretix.base.forms import SecretKeySettingsField

from .models import VenuelessSubeventConfig


class VenuelessSubeventConfigForm(forms.ModelForm):
    class Meta:
        model = VenuelessSubeventConfig
        fields = [
            "url",
            "secret",
            "issuer",
            "audience",
        ]
        field_classes = {
            "secret": SecretKeySettingsField,
        }

    def save(self, commit=True):
        self.instance.subevent = self.subevent
        super().save(commit)
        if commit:
            # when bulk creating subevents, save is called multiple times.
            # to create a new config instance each time, we clear the id
            self.instance.id = None
