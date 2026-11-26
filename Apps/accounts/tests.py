from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.db import IntegrityError, transaction
from django.test import TestCase

User = get_user_model()


class UserModelConstraintTests(TestCase):
    """Database constraint and model validation tests for ``accounts.User``."""

    @classmethod
    def setUpTestData(cls):
        cls.existing_user = User.objects.create_user(
            username="existing_user",
            email="existing@example.com",
            password="StrongPassword123!",
            phone_number="09120000001",
            first_name="Ali",
            last_name="Rezaei",
        )

    def _build_unsaved_user(self, **overrides):
        defaults = {
            "username": "candidate_user",
            "email": "candidate@example.com",
            "password": "StrongPassword123!",
        }
        defaults.update(overrides)
        return User(**defaults)

    def test_valid_user_creation_with_and_without_phone_number(self):
        user = User.objects.create_user(
            username="buyer_user",
            email="buyer@example.com",
            password="StrongPassword123!",
            phone_number="09120000002",
            first_name="Sara",
            last_name="Mohammadi",
        )
        user.full_clean()

        self.assertEqual(str(user), "buyer_user")
        self.assertTrue(user.check_password("StrongPassword123!"))
        self.assertTrue(user.is_active)
        self.assertFalse(user.is_staff)
        self.assertFalse(user.is_superuser)
        self.assertIsNotNone(user.date_joined)
        self.assertEqual(user.phone_number, "09120000002")

        minimal_user = User.objects.create_user(
            username="minimal_user",
            email="minimal@example.com",
            password="StrongPassword123!",
        )
        minimal_user.full_clean()

        self.assertIsNone(minimal_user.phone_number)
        self.assertEqual(minimal_user.first_name, "")
        self.assertEqual(minimal_user.last_name, "")

    def test_unique_username_enforced_by_database_and_validation(self):
        duplicate_user = self._build_unsaved_user(
            username=self.existing_user.username,
            email="unique_email@example.com",
        )
        with self.assertRaises(ValidationError) as ctx:
            duplicate_user.full_clean()
        self.assertIn("username", ctx.exception.message_dict)

        with self.assertRaises(IntegrityError), transaction.atomic():
            User.objects.create_user(
                username=self.existing_user.username,
                email="unique_email@example.com",
                password="StrongPassword123!",
            )

    def test_unique_email_enforced_by_database_and_validation(self):
        duplicate_user = self._build_unsaved_user(
            username="unique_username",
            email=self.existing_user.email,
        )
        with self.assertRaises(ValidationError) as ctx:
            duplicate_user.full_clean()
        self.assertIn("email", ctx.exception.message_dict)

        with self.assertRaises(IntegrityError), transaction.atomic():
            User.objects.create_user(
                username="unique_username",
                email=self.existing_user.email,
                password="StrongPassword123!",
            )

    def test_unique_phone_number_enforced_only_when_populated(self):
        first_without_phone = User.objects.create_user(
            username="no_phone_1",
            email="nophone1@example.com",
            password="StrongPassword123!",
            phone_number=None,
        )
        second_without_phone = User.objects.create_user(
            username="no_phone_2",
            email="nophone2@example.com",
            password="StrongPassword123!",
            phone_number=None,
        )
        self.assertIsNone(first_without_phone.phone_number)
        self.assertIsNone(second_without_phone.phone_number)

        duplicate_phone_user = self._build_unsaved_user(
            username="dup_phone_validation",
            email="dupphone_val@example.com",
            phone_number=self.existing_user.phone_number,
        )
        with self.assertRaises(ValidationError) as ctx:
            duplicate_phone_user.full_clean()
        self.assertIn("phone_number", ctx.exception.message_dict)

        with self.assertRaises(IntegrityError), transaction.atomic():
            User.objects.create_user(
                username="dup_phone_db",
                email="dupphone_db@example.com",
                password="StrongPassword123!",
                phone_number=self.existing_user.phone_number,
            )

        with self.assertRaises(IntegrityError), transaction.atomic():
            User.objects.filter(pk=second_without_phone.pk).update(
                phone_number=self.existing_user.phone_number,
            )

    def test_required_fields_enforced_by_model_and_database(self):
        self.assertEqual(User.USERNAME_FIELD, "username")
        self.assertEqual(User.REQUIRED_FIELDS, ["email"])

        with self.assertRaises(ValueError):
            User.objects.create_user(
                username="",
                email="missing_username@example.com",
                password="StrongPassword123!",
            )

        invalid_validation_cases = [
            ("blank_username", {"username": ""}, "username"),
            ("blank_email", {"email": ""}, "email"),
            ("invalid_email", {"email": "not-an-email"}, "email"),
            ("blank_password", {"password": ""}, "password"),
        ]
        for label, overrides, expected_field in invalid_validation_cases:
            with self.subTest(case=label):
                candidate = self._build_unsaved_user(**overrides)
                with self.assertRaises(ValidationError) as ctx:
                    candidate.full_clean()
                self.assertIn(expected_field, ctx.exception.message_dict)

        not_null_fields = [
            ("null_username", {"username": None}),
            ("null_email", {"email": None}),
            ("null_password", {"password": None}),
            ("null_is_active", {"is_active": None}),
            ("null_is_staff", {"is_staff": None}),
            ("null_is_superuser", {"is_superuser": None}),
            ("null_date_joined", {"date_joined": None}),
        ]
        for index, (label, overrides) in enumerate(not_null_fields):
            with self.subTest(case=label):
                data = {
                    "username": f"null_test_{index}",
                    "email": f"null_test_{index}@example.com",
                    "password": "StrongPassword123!",
                }
                data.update(overrides)
                with self.assertRaises(IntegrityError), transaction.atomic():
                    User.objects.create(**data)
