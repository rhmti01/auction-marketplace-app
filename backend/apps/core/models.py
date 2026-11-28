from django.db import models


class TimeStampedModel(models.Model):
    """Optional timestamp fields shared by concrete domain models.

    ``updated_at`` is refreshed by Model.save(), not QuerySet.update() or
    bulk_update(). Those operations must set the timestamp explicitly.
    """

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True
