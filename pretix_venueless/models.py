from django.db import models
from django.utils.translation import gettext_lazy as _
from pretix.base.models import SubEvent


class VenuelessSubeventConfig(models.Model):
    subevent = models.OneToOneField(
        SubEvent, on_delete=models.CASCADE, related_name="venueless_config"
    )
    url = models.URLField(
        verbose_name=_("Venueless URL"),
        null=True,
        blank=True,
    )
    secret = models.CharField(
        verbose_name=_("Venueless secret"),
        null=True,
        blank=True,
    )
    issuer = models.CharField(
        verbose_name=_("Venueless issuer"),
        null=True,
        blank=True,
    )
    audience = models.CharField(
        verbose_name=_("Venueless audience"),
        null=True,
        blank=True,
    )
