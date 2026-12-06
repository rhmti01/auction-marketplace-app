from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group, Permission
from django.core.exceptions import ValidationError
from django.db import IntegrityError, transaction
from django.test import TestCase

User = get_user_model()


class UserModelConstraintTests(TestCase):
    """Database constraint and MCR-001 identity tests for ``accounts.User``."""

    @classmethod
    def setUpTestData(cls):
        cls.existing_user = User.objects.create_user(
            email="existing@example.com",
            phone_number="09120000001",
            first_name="Ali",
            last_name="Rezaei",
            password="StrongPassword123!",
        )

    def _build_unsaved_user(self, **overrides):
        defaults = {
            "email": "candidate@example.com",
            "phone_number": "09120000099",
            "first_name": "Candidate",
            "last_name": "User",
            "password": "StrongPassword123!",
        }
        defaults.update(overrides)
        return User(**defaults)

    def test_valid_user_and_superuser_creation_without_user_facing_username(self):
        user = User.objects.create_user(
            email="  Buyer.User@Example.COM  ",
            phone_number="09120000002",
            first_name="  Sara  ",
            last_name="  Mohammadi  ",
            password="StrongPassword123!",
        )
        user.full_clean()

        self.assertEqual(user.email, "buyer.user@example.com")
        self.assertEqual(str(user), "buyer.user@example.com")
        self.assertNotEqual(str(user), user.username)
        self.assertTrue(user.username.startswith("u_"))
        self.assertEqual(user.first_name, "Sara")
        self.assertEqual(user.last_name, "Mohammadi")
        self.assertEqual(user.phone_number, "09120000002")
        self.assertTrue(user.check_password("StrongPassword123!"))
        self.assertTrue(user.is_active)
        self.assertFalse(user.is_staff)
        self.assertFalse(user.is_superuser)
        self.assertIsNotNone(user.date_joined)

        superuser = User.objects.create_superuser(
            email="Admin.User@Example.COM",
            phone_number="09120000003",
            first_name="Admin",
            last_name="Owner",
            password="StrongPassword123!",
        )
        superuser.full_clean()

        self.assertEqual(superuser.email, "admin.user@example.com")
        self.assertEqual(str(superuser), "admin.user@example.com")
        self.assertTrue(superuser.username.startswith("u_"))
        self.assertTrue(superuser.is_active)
        self.assertTrue(superuser.is_staff)
        self.assertTrue(superuser.is_superuser)

    def test_groups_and_permissions_preserved(self):
        group = Group.objects.create(name="sellers")
        perm = Permission.objects.first()
        self.existing_user.groups.add(group)
        if perm is not None:
            self.existing_user.user_permissions.add(perm)

        self.assertIn(group, self.existing_user.groups.all())
        if perm is not None:
            self.assertIn(perm, self.existing_user.user_permissions.all())

    def test_unique_username_enforced_by_database_and_validation(self):
        duplicate_user = self._build_unsaved_user(
            username=self.existing_user.username,
            email="unique_email@example.com",
            phone_number="09120000010",
        )
        with self.assertRaises(ValidationError) as ctx:
            duplicate_user.full_clean()
        self.assertIn("username", ctx.exception.message_dict)

        with self.assertRaises(IntegrityError), transaction.atomic():
            User.objects.create(
                username=self.existing_user.username,
                email="unique_email@example.com",
                phone_number="09120000011",
                first_name="Unique",
                last_name="Email",
                password="StrongPassword123!",
            )

    def test_unique_normalized_email_enforced_by_database_and_validation(self):
        duplicate_user = self._build_unsaved_user(
            email="  EXISTING@EXAMPLE.COM ",
            phone_number="09120000012",
        )
        with self.assertRaises(ValidationError) as ctx:
            duplicate_user.full_clean()
        self.assertIn("email", ctx.exception.message_dict)

        with self.assertRaises(IntegrityError), transaction.atomic():
            User.objects.create_user(
                email="  EXISTING@EXAMPLE.COM ",
                phone_number="09120000013",
                first_name="Dup",
                last_name="Email",
                password="StrongPassword123!",
            )

    def test_unique_and_valid_phone_number_enforced(self):
        duplicate_phone_user = self._build_unsaved_user(
            email="dupphone_val@example.com",
            phone_number=self.existing_user.phone_number,
        )
        with self.assertRaises(ValidationError) as ctx:
            duplicate_phone_user.full_clean()
        self.assertIn("phone_number", ctx.exception.message_dict)

        with self.assertRaises(IntegrityError), transaction.atomic():
            User.objects.create_user(
                email="dupphone_db@example.com",
                phone_number=self.existing_user.phone_number,
                first_name="Dup",
                last_name="Phone",
                password="StrongPassword123!",
            )

        invalid_phones = [
            "",
            "0912000000",         # 10 digits
            "091200000001",       # 12 digits
            " 09120000001",       # leading space
            "09120000001 ",       # trailing space
            "0912 000001",        # inner space
            "+989120000001",      # country code
            "0912000000a",        # letter
            "۰۹۱۲۰۰۰۰۰۰۱",        # non-ASCII Persian digits
        ]
        for bad_phone in invalid_phones:
            with self.subTest(phone=bad_phone):
                with self.assertRaises(ValueError):
                    User.objects.create_user(
                        email="badphone@example.com",
                        phone_number=bad_phone,
                        first_name="Bad",
                        last_name="Phone",
                        password="StrongPassword123!",
                    )

                candidate = self._build_unsaved_user(
                    email="badphone_clean@example.com",
                    phone_number=bad_phone,
                )
                with self.assertRaises(ValidationError) as ctx:
                    candidate.full_clean()
                self.assertIn("phone_number", ctx.exception.message_dict)

    def test_required_fields_enforced_by_model_manager_and_database(self):
        self.assertEqual(User.USERNAME_FIELD, "email")
        self.assertEqual(User.REQUIRED_FIELDS, ["first_name", "last_name", "phone_number"])

        manager_error_cases = [
            ("missing_email", {"email": "   "}),
            ("missing_first_name", {"first_name": "   "}),
            ("missing_last_name", {"last_name": ""}),
            ("missing_phone_number", {"phone_number": None}),
        ]
        for label, overrides in manager_error_cases:
            with self.subTest(manager_case=label):
                kwargs = {
                    "email": "valid@example.com",
                    "phone_number": "09120000020",
                    "first_name": "Valid",
                    "last_name": "User",
                    "password": "StrongPassword123!",
                }
                kwargs.update(overrides)
                with self.assertRaises(ValueError):
                    User.objects.create_user(**kwargs)

        invalid_validation_cases = [
            ("blank_email", {"email": ""}, "email"),
            ("invalid_email", {"email": "not-an-email"}, "email"),
            ("blank_first_name", {"first_name": "   "}, "first_name"),
            ("blank_last_name", {"last_name": "   "}, "last_name"),
            ("blank_phone_number", {"phone_number": ""}, "phone_number"),
            ("blank_password", {"password": ""}, "password"),
        ]
        for label, overrides, expected_field in invalid_validation_cases:
            with self.subTest(validation_case=label):
                candidate = self._build_unsaved_user(**overrides)
                with self.assertRaises(ValidationError) as ctx:
                    candidate.full_clean()
                self.assertIn(expected_field, ctx.exception.message_dict)

        with self.subTest(db_case="null_username"):
            with self.assertRaises(IntegrityError), transaction.atomic():
                User.objects.filter(pk=self.existing_user.pk).update(username=None)

        not_null_fields = [
            ("null_email", {"email": None}),
            ("null_password", {"password": None}),
            ("null_is_active", {"is_active": None}),
            ("null_is_staff", {"is_staff": None}),
            ("null_is_superuser", {"is_superuser": None}),
            ("null_date_joined", {"date_joined": None}),
        ]
        for index, (label, overrides) in enumerate(not_null_fields):
            with self.subTest(db_case=label):
                data = {
                    "username": f"null_test_{index}",
                    "email": f"null_test_{index}@example.com",
                    "phone_number": f"091200001{index:02d}",
                    "first_name": "Null",
                    "last_name": "Test",
                    "password": "StrongPassword123!",
                }
                data.update(overrides)
                with self.assertRaises(IntegrityError), transaction.atomic():
                    User.objects.create(**data)
