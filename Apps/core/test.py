from django.apps import apps
from django.db import models
from django.test import SimpleTestCase
from django.test.utils import isolate_apps

from .models import TimeStampedModel


class AppLayoutTests(SimpleTestCase):
    def test_domain_app_labels_are_preserved(self):
        for label in ('accounts', 'catalog', 'auctions', 'orders', 'core'):
            with self.subTest(label=label):
                self.assertEqual(
                    apps.get_app_config(label).name,
                    f'Apps.{label}',
                )


class TimeStampedModelTests(SimpleTestCase):
    def test_base_is_abstract_and_does_not_register_a_table_model(self):
        self.assertTrue(TimeStampedModel._meta.abstract)
        self.assertEqual(
            list(apps.get_app_config('core').get_models()),
            [],
        )

    @isolate_apps('Apps.core')
    def test_concrete_subclass_inherits_timestamp_fields(self):
        class Example(TimeStampedModel):
            class Meta:
                app_label = 'core'

        self.assertFalse(Example._meta.abstract)

        created_at = Example._meta.get_field('created_at')
        updated_at = Example._meta.get_field('updated_at')

        self.assertIsInstance(created_at, models.DateTimeField)
        self.assertIsInstance(updated_at, models.DateTimeField)

        self.assertTrue(created_at.auto_now_add)
        self.assertTrue(updated_at.auto_now)

        self.assertFalse(created_at.editable)
        self.assertFalse(updated_at.editable)
