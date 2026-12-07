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

    def __init__(self, *args, **kwargs):
        event = kwargs.pop("event")
        super().__init__(*args, **kwargs)
        self.fields["url"].widget.attrs["placeholder"] = event.settings.venueless_url or ""
        self.fields["secret"].widget.attrs["placeholder"] = "****" if event.settings.venueless_secret else ""
        self.fields["issuer"].widget.attrs["placeholder"] = event.settings.venueless_issuer or ""
        self.fields["audience"].widget.attrs["placeholder"] = event.settings.venueless_audience or ""

    def save(self, commit=True):
        self.instance.subevent = self.subevent
        super().save(commit)
        if commit:
            # when bulk creating subevents, save is called multiple times.
            # to create a new config instance each time, we clear the id
            self.instance.id = None
