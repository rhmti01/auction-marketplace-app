import json
from unittest.mock import patch

from django.contrib import admin
from django.contrib.auth import authenticate, get_user_model
from django.contrib.auth.models import AnonymousUser, Group, Permission
from django.core.exceptions import ValidationError
from django.db import IntegrityError, transaction
from django.test import Client, RequestFactory, TestCase
from django.urls import reverse

from apps.core.api import api_login_required, json_success

from .admin import CustomUserAdmin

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


class CustomUserAdminTests(TestCase):
    """Django Admin tests for MCR-001 User management without username."""

    @classmethod
    def setUpTestData(cls):
        cls.staff_admin = User.objects.create_superuser(
            email="admin@example.com",
            phone_number="09120000901",
            first_name="Admin",
            last_name="Manager",
            password="StrongPassword123!",
        )
        cls.regular_user = User.objects.create_user(
            email="regular@example.com",
            phone_number="09120000902",
            first_name="Regular",
            last_name="Buyer",
            password="StrongPassword123!",
        )

    def test_admin_config_excludes_username(self):
        registered_admin = admin.site._registry[User]
        self.assertIsInstance(registered_admin, CustomUserAdmin)
        self.assertNotIn("username", registered_admin.list_display)
        self.assertNotIn("username", registered_admin.search_fields)
        self.assertNotIn("username", registered_admin.ordering)

        for _, opts in registered_admin.fieldsets:
            self.assertNotIn("username", opts.get("fields", ()))
        for _, opts in registered_admin.add_fieldsets:
            self.assertNotIn("username", opts.get("fields", ()))

    def test_non_staff_user_is_blocked_from_admin(self):
        self.client.force_login(self.regular_user)
        changelist_url = reverse("admin:accounts_user_changelist")
        add_url = reverse("admin:accounts_user_add")

        res_list = self.client.get(changelist_url)
        res_add = self.client.get(add_url)
        self.assertEqual(res_list.status_code, 302)
        self.assertEqual(res_add.status_code, 302)

    def test_staff_admin_can_create_and_edit_user_without_username(self):
        self.client.force_login(self.staff_admin)
        add_url = reverse("admin:accounts_user_add")
        changelist_url = reverse("admin:accounts_user_changelist")

        add_get = self.client.get(add_url)
        self.assertEqual(add_get.status_code, 200)
        self.assertNotIn("username", add_get.context["adminform"].form.fields)

        add_post = self.client.post(
            add_url,
            data={
                "email": "  New.AdminUser@Example.COM ",
                "phone_number": "09120000903",
                "first_name": "Neda",
                "last_name": "Karimi",
                "usable_password": "true",
                "password1": "StrongPassword123!",
                "password2": "StrongPassword123!",
            },
        )
        self.assertEqual(add_post.status_code, 302)
        created = User.objects.get(email="new.adminuser@example.com")
        self.assertTrue(created.username.startswith("u_"))
        self.assertEqual(created.phone_number, "09120000903")
        self.assertEqual(created.first_name, "Neda")
        self.assertEqual(created.last_name, "Karimi")

        change_url = reverse("admin:accounts_user_change", args=[created.pk])
        change_get = self.client.get(change_url)
        self.assertEqual(change_get.status_code, 200)
        self.assertNotIn("username", change_get.context["adminform"].form.fields)

        change_post = self.client.post(
            change_url,
            data={
                "email": "new.adminuser@example.com",
                "phone_number": "09120000903",
                "first_name": "NedaEdited",
                "last_name": "KarimiEdited",
                "is_active": "on",
                "date_joined_0": created.date_joined.strftime("%Y-%m-%d"),
                "date_joined_1": created.date_joined.strftime("%H:%M:%S"),
            },
        )
        self.assertEqual(change_post.status_code, 302)
        created.refresh_from_db()
        self.assertEqual(created.first_name, "NedaEdited")
        self.assertEqual(created.last_name, "KarimiEdited")

        list_get = self.client.get(changelist_url)
        self.assertEqual(list_get.status_code, 200)
        self.assertContains(list_get, "new.adminuser@example.com")


class EmailOrPhoneBackendTests(TestCase):
    """Unit tests for EmailOrPhoneBackend (MCR-001 / DEC-01)."""

    @classmethod
    def setUpTestData(cls):
        cls.active_user = User.objects.create_user(
            email="active.user@example.com",
            phone_number="09120000701",
            first_name="Active",
            last_name="User",
            password="StrongPassword!94",
        )
        cls.inactive_user = User.objects.create_user(
            email="inactive.user@example.com",
            phone_number="09120000702",
            first_name="Inactive",
            last_name="User",
            password="StrongPassword!94",
            is_active=False,
        )

    def test_authenticate_with_normalized_email_succeeds(self):
        user_by_identifier = authenticate(
            identifier="  Active.User@Example.COM  ",
            password="StrongPassword!94",
        )
        self.assertEqual(user_by_identifier, self.active_user)

        # Standard Django username kwarg compatibility (e.g., Django Admin login)
        user_by_username_kwarg = authenticate(
            username="active.user@example.com",
            password="StrongPassword!94",
        )
        self.assertEqual(user_by_username_kwarg, self.active_user)

    def test_authenticate_with_valid_phone_number_succeeds(self):
        user = authenticate(
            identifier="09120000701",
            password="StrongPassword!94",
        )
        self.assertEqual(user, self.active_user)

    def test_authenticate_rejects_inactive_user_wrong_password_and_internal_username(self):
        cases = [
            ("inactive_email", "inactive.user@example.com", "StrongPassword!94"),
            ("inactive_phone", "09120000702", "StrongPassword!94"),
            ("wrong_password_email", "active.user@example.com", "WrongPassword!94"),
            ("wrong_password_phone", "09120000701", "WrongPassword!94"),
            ("internal_username", self.active_user.username, "StrongPassword!94"),
            ("phone_with_whitespace", " 09120000701 ", "StrongPassword!94"),
            ("persian_digits_phone", "۰۹۱۲۰۰۰۰۷۰۱", "StrongPassword!94"),
            ("unknown_email", "missing@example.com", "StrongPassword!94"),
            ("unknown_phone", "09129999999", "StrongPassword!94"),
        ]
        for label, identifier, password in cases:
            with self.subTest(case=label):
                self.assertIsNone(authenticate(identifier=identifier, password=password))
                self.assertIsNone(authenticate(username=identifier, password=password))


class RegisterApiTests(TestCase):
    """OP-ACC-02 (POST /api/v1/auth/register/) tests with enforce_csrf_checks=True."""

    @classmethod
    def setUpTestData(cls):
        cls.existing_user = User.objects.create_user(
            email="existing.api@example.com",
            phone_number="09120000801",
            first_name="Existing",
            last_name="User",
            password="StrongPassword!94",
        )
        cls.register_url = reverse("accounts:register")

    def setUp(self):
        super().setUp()
        self.csrf_client = Client(enforce_csrf_checks=True)
        # Obtain a valid CSRF cookie via a safe GET request.
        self.csrf_client.get("/admin/login/")
        self.csrf_token = self.csrf_client.cookies["csrftoken"].value

    def _post_register(self, payload, *, include_csrf=True):
        headers = {"HTTP_X_CSRFTOKEN": self.csrf_token} if include_csrf else {}
        return self.csrf_client.post(
            self.register_url,
            data=json.dumps(payload),
            content_type="application/json",
            **headers,
        )

    def test_register_requires_csrf_token(self):
        response = self._post_register(
            {
                "first_name": "Sara",
                "last_name": "Ahmadi",
                "email": "sara.nocsrf@example.com",
                "phone_number": "09123456780",
                "password": "StrongPassword!94",
                "password_confirmation": "StrongPassword!94",
            },
            include_csrf=False,
        )
        self.assertEqual(response.status_code, 403)
        self.assertFalse(User.objects.filter(email="sara.nocsrf@example.com").exists())

    def test_register_success_returns_201_safe_user_without_auto_login(self):
        response = self._post_register(
            {
                "first_name": "  Sara  ",
                "last_name": "  Ahmadi  ",
                "email": "  Sara.Ahmadi@Example.COM ",
                "phone_number": "09123456789",
                "password": "StrongPassword!94",
                "password_confirmation": "StrongPassword!94",
            }
        )
        self.assertEqual(response.status_code, 201)
        body = response.json()
        self.assertIsNone(body["meta"])
        self.assertIsNone(body["error"])
        data = body["data"]
        self.assertEqual(data["first_name"], "Sara")
        self.assertEqual(data["last_name"], "Ahmadi")
        self.assertEqual(data["email"], "sara.ahmadi@example.com")
        self.assertEqual(data["phone_number"], "09123456789")
        self.assertIn("id", data)
        self.assertIn("date_joined", data)
        self.assertNotIn("username", data)
        self.assertNotIn("password", data)

        # DEC-02: No auto-login after registration.
        self.assertNotIn("_auth_user_id", self.csrf_client.session)

        created = User.objects.get(pk=data["id"])
        self.assertTrue(created.username.startswith("u_"))
        self.assertTrue(created.check_password("StrongPassword!94"))

    def test_register_rejects_invalid_json_and_invalid_fields_without_partial_rows(self):
        initial_count = User.objects.count()

        bad_json = self.csrf_client.post(
            self.register_url,
            data="{not-json",
            content_type="application/json",
            HTTP_X_CSRFTOKEN=self.csrf_token,
        )
        self.assertEqual(bad_json.status_code, 400)
        self.assertEqual(bad_json.json()["error"]["code"], "FIELD_INVALID")

        invalid_cases = [
            (
                "blank_names",
                {
                    "first_name": "   ",
                    "last_name": "",
                    "email": "valid1@example.com",
                    "phone_number": "09123456781",
                    "password": "StrongPassword!94",
                    "password_confirmation": "StrongPassword!94",
                },
                ("first_name", "last_name"),
            ),
            (
                "non_ascii_phone",
                {
                    "first_name": "Ali",
                    "last_name": "Karimi",
                    "email": "valid2@example.com",
                    "phone_number": "۰۹۱۲۳۴۵۶۷۸۹",
                    "password": "StrongPassword!94",
                    "password_confirmation": "StrongPassword!94",
                },
                ("phone_number",),
            ),
            (
                "phone_with_whitespace",
                {
                    "first_name": "Ali",
                    "last_name": "Karimi",
                    "email": "valid3@example.com",
                    "phone_number": " 0912345678",
                    "password": "StrongPassword!94",
                    "password_confirmation": "StrongPassword!94",
                },
                ("phone_number",),
            ),
            (
                "password_mismatch",
                {
                    "first_name": "Ali",
                    "last_name": "Karimi",
                    "email": "valid4@example.com",
                    "phone_number": "09123456782",
                    "password": "StrongPassword!94",
                    "password_confirmation": "DifferentPassword!94",
                },
                ("password_confirmation",),
            ),
            (
                "numeric_only_password_validator",
                {
                    "first_name": "Ali",
                    "last_name": "Karimi",
                    "email": "valid5@example.com",
                    "phone_number": "09123456783",
                    "password": "1234567890",
                    "password_confirmation": "1234567890",
                },
                ("password",),
            ),
            (
                "duplicate_email_and_phone",
                {
                    "first_name": "Ali",
                    "last_name": "Karimi",
                    "email": "EXISTING.API@EXAMPLE.COM",
                    "phone_number": "09120000801",
                    "password": "StrongPassword!94",
                    "password_confirmation": "StrongPassword!94",
                },
                ("email", "phone_number"),
            ),
        ]

        for label, payload, expected_fields in invalid_cases:
            with self.subTest(case=label):
                res = self._post_register(payload)
                self.assertEqual(res.status_code, 400)
                body = res.json()
                self.assertIsNone(body["data"])
                self.assertEqual(body["error"]["code"], "FIELD_INVALID")
                for field in expected_fields:
                    self.assertIn(field, body["field_errors"])

        self.assertEqual(User.objects.count(), initial_count)

    def test_register_handles_integrity_error_as_409_conflict(self):
        with patch.object(User.objects, "create_user", side_effect=IntegrityError("duplicate")):
            res = self._post_register(
                {
                    "first_name": "Race",
                    "last_name": "Condition",
                    "email": "race@example.com",
                    "phone_number": "09123456788",
                    "password": "StrongPassword!94",
                    "password_confirmation": "StrongPassword!94",
                }
            )
        self.assertEqual(res.status_code, 409)
        body = res.json()
        self.assertIsNone(body["data"])
        self.assertEqual(body["error"]["code"], "CONCURRENT_CONFLICT")
        self.assertEqual(body["field_errors"], {})


class CsrfAndAuthInfraTests(TestCase):
    """OP-ACC-01 and Core JSON Error/CSRF boundary tests (S1-PB02-BE-02)."""

    @classmethod
    def setUpTestData(cls):
        cls.user = User.objects.create_user(
            email="infra.user@example.com",
            phone_number="09120000601",
            first_name="Infra",
            last_name="Tester",
            password="StrongPassword!94",
        )
        cls.csrf_url = reverse("accounts:csrf")
        cls.register_url = reverse("accounts:register")

    def test_csrf_endpoint_guest_and_authenticated(self):
        client = Client(enforce_csrf_checks=True)
        guest_res = client.get(self.csrf_url)
        self.assertEqual(guest_res.status_code, 200)
        self.assertIn("csrftoken", client.cookies)
        self.assertFalse(client.cookies["csrftoken"]["httponly"])
        self.assertEqual(
            guest_res.json(),
            {
                "data": {"authenticated": False, "user": None},
                "meta": None,
                "error": None,
            },
        )

        client.force_login(self.user)
        auth_res = client.get(self.csrf_url)
        self.assertEqual(auth_res.status_code, 200)
        body = auth_res.json()
        self.assertIsNone(body["meta"])
        self.assertIsNone(body["error"])
        self.assertTrue(body["data"]["authenticated"])
        self.assertEqual(body["data"]["user"]["email"], "infra.user@example.com")
        self.assertNotIn("username", body["data"]["user"])

    def test_csrf_bootstrap_allows_subsequent_post_request(self):
        client = Client(enforce_csrf_checks=True)
        client.get(self.csrf_url)
        token = client.cookies["csrftoken"].value

        res = client.post(
            self.register_url,
            data=json.dumps(
                {
                    "first_name": "Boot",
                    "last_name": "Strapped",
                    "email": "bootstrapped@example.com",
                    "phone_number": "09120000602",
                    "password": "StrongPassword!94",
                    "password_confirmation": "StrongPassword!94",
                }
            ),
            content_type="application/json",
            HTTP_X_CSRFTOKEN=token,
        )
        self.assertEqual(res.status_code, 201)

    def test_api_csrf_failure_returns_json_while_admin_preserves_html(self):
        client = Client(enforce_csrf_checks=True)

        api_res = client.post(
            self.register_url,
            data=json.dumps({}),
            content_type="application/json",
        )
        self.assertEqual(api_res.status_code, 403)
        self.assertTrue(api_res["Content-Type"].startswith("application/json"))
        self.assertEqual(
            api_res.json(),
            {
                "data": None,
                "error": {
                    "code": "PERMISSION_DENIED",
                    "message": "CSRF verification failed or permission denied.",
                },
                "field_errors": {},
            },
        )

        admin_res = client.post("/admin/login/", data={"username": "x", "password": "y"})
        self.assertEqual(admin_res.status_code, 403)
        self.assertTrue(admin_res["Content-Type"].startswith("text/html"))

    def test_api_login_required_returns_json_401_without_html_redirect(self):
        factory = RequestFactory()

        @api_login_required
        def protected_view(request):
            return json_success({"ok": True})

        anon_req = factory.get("/api/v1/auth/me/")
        anon_req.user = AnonymousUser()
        anon_res = protected_view(anon_req)
        self.assertEqual(anon_res.status_code, 401)
        self.assertEqual(
            json.loads(anon_res.content),
            {
                "data": None,
                "error": {
                    "code": "AUTH_REQUIRED",
                    "message": "Authentication credentials were not provided.",
                },
                "field_errors": {},
            },
        )

        auth_req = factory.get("/api/v1/auth/me/")
        auth_req.user = self.user
        auth_res = protected_view(auth_req)
        self.assertEqual(auth_res.status_code, 200)
        self.assertEqual(json.loads(auth_res.content)["data"], {"ok": True})


class LoginApiTests(TestCase):
    """OP-ACC-03 (POST /api/v1/auth/login/) tests with enforce_csrf_checks=True."""

    @classmethod
    def setUpTestData(cls):
        cls.active_user = User.objects.create_user(
            email="login.user@example.com",
            phone_number="09120000501",
            first_name="Login",
            last_name="Tester",
            password="StrongPassword!94",
        )
        cls.inactive_user = User.objects.create_user(
            email="inactive.login@example.com",
            phone_number="09120000502",
            first_name="Inactive",
            last_name="Tester",
            password="StrongPassword!94",
            is_active=False,
        )
        cls.csrf_url = reverse("accounts:csrf")
        cls.login_url = reverse("accounts:login")

    def setUp(self):
        super().setUp()
        self.client = Client(enforce_csrf_checks=True)
        self.client.get(self.csrf_url)
        self.csrf_token = self.client.cookies["csrftoken"].value

    def _post_login(self, payload, *, include_csrf=True):
        headers = {"HTTP_X_CSRFTOKEN": self.csrf_token} if include_csrf else {}
        return self.client.post(
            self.login_url,
            data=json.dumps(payload),
            content_type="application/json",
            **headers,
        )

    def test_login_requires_csrf_token(self):
        res = self._post_login(
            {"identifier": "login.user@example.com", "password": "StrongPassword!94"},
            include_csrf=False,
        )
        self.assertEqual(res.status_code, 403)
        self.assertEqual(res.json()["error"]["code"], "PERMISSION_DENIED")

    def test_login_with_email_sets_session_rotates_csrf_and_returns_safe_user(self):
        old_csrf = self.csrf_token
        res = self._post_login(
            {"identifier": "  Login.User@Example.COM ", "password": "StrongPassword!94"}
        )
        self.assertEqual(res.status_code, 200)
        body = res.json()
        self.assertIsNone(body["meta"])
        self.assertIsNone(body["error"])
        self.assertEqual(body["data"]["email"], "login.user@example.com")
        self.assertEqual(body["data"]["phone_number"], "09120000501")
        self.assertNotIn("username", body["data"])
        self.assertNotIn("password", body["data"])
        self.assertIn("sessionid", self.client.cookies)
        self.assertEqual(str(self.active_user.pk), self.client.session["_auth_user_id"])
        self.assertIn("csrftoken", self.client.cookies)
        self.assertNotEqual(self.client.cookies["csrftoken"].value, old_csrf)

    def test_login_with_11_digit_phone_succeeds(self):
        res = self._post_login(
            {"identifier": "09120000501", "password": "StrongPassword!94"}
        )
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.json()["data"]["id"], self.active_user.id)
        self.assertIn("sessionid", self.client.cookies)

    def test_login_rejects_invalid_payload_with_400(self):
        res = self._post_login({"identifier": "   ", "password": ""})
        self.assertEqual(res.status_code, 400)
        body = res.json()
        self.assertIsNone(body["data"])
        self.assertEqual(body["error"]["code"], "FIELD_INVALID")
        self.assertIn("identifier", body["field_errors"])
        self.assertIn("password", body["field_errors"])

    def test_login_returns_neutral_401_for_invalid_credentials_and_inactive_user(self):
        cases = [
            ("wrong_password", "login.user@example.com", "WrongPassword!94"),
            ("unknown_identifier", "nobody@example.com", "StrongPassword!94"),
            ("inactive_user", "inactive.login@example.com", "StrongPassword!94"),
            ("internal_username", self.active_user.username, "StrongPassword!94"),
        ]
        for label, identifier, password in cases:
            with self.subTest(case=label):
                res = self._post_login({"identifier": identifier, "password": password})
                self.assertEqual(res.status_code, 401)
                self.assertEqual(
                    res.json(),
                    {
                        "data": None,
                        "error": {
                            "code": "AUTH_INVALID",
                            "message": "Invalid login credentials.",
                        },
                        "field_errors": {},
                    },
                )
                self.assertNotIn("sessionid", self.client.cookies)


class LogoutApiTests(TestCase):
    """OP-ACC-04 (POST /api/v1/auth/logout/) tests with enforce_csrf_checks=True."""

    @classmethod
    def setUpTestData(cls):
        cls.user = User.objects.create_user(
            email="logout.user@example.com",
            phone_number="09120000401",
            first_name="Logout",
            last_name="Tester",
            password="StrongPassword!94",
        )
        cls.csrf_url = reverse("accounts:csrf")
        cls.login_url = reverse("accounts:login")
        cls.logout_url = reverse("accounts:logout")

    def setUp(self):
        super().setUp()
        self.client = Client(enforce_csrf_checks=True)
        self.client.get(self.csrf_url)
        self.csrf_token = self.client.cookies["csrftoken"].value

    def test_logout_rejects_get_with_405(self):
        self.client.force_login(self.user)
        res = self.client.get(self.logout_url)
        self.assertEqual(res.status_code, 405)

    def test_logout_requires_csrf_and_authenticated_session(self):
        no_csrf = self.client.post(self.logout_url)
        self.assertEqual(no_csrf.status_code, 403)
        self.assertEqual(no_csrf.json()["error"]["code"], "PERMISSION_DENIED")

        unauth = self.client.post(
            self.logout_url,
            HTTP_X_CSRFTOKEN=self.csrf_token,
        )
        self.assertEqual(unauth.status_code, 401)
        self.assertEqual(unauth.json()["error"]["code"], "AUTH_REQUIRED")

    def test_logout_terminates_session_and_subsequent_auth_fails(self):
        login_res = self.client.post(
            self.login_url,
            data=json.dumps(
                {"identifier": "logout.user@example.com", "password": "StrongPassword!94"}
            ),
            content_type="application/json",
            HTTP_X_CSRFTOKEN=self.csrf_token,
        )
        self.assertEqual(login_res.status_code, 200)
        rotated_csrf = self.client.cookies["csrftoken"].value

        logout_res = self.client.post(
            self.logout_url,
            HTTP_X_CSRFTOKEN=rotated_csrf,
        )
        self.assertEqual(logout_res.status_code, 200)
        self.assertEqual(
            logout_res.json(),
            {
                "data": {"logged_out": True},
                "meta": None,
                "error": None,
            },
        )
        self.assertNotIn("_auth_user_id", self.client.session)

        csrf_after = self.client.get(self.csrf_url)
        self.assertEqual(csrf_after.status_code, 200)
        self.assertFalse(csrf_after.json()["data"]["authenticated"])
        self.assertIsNone(csrf_after.json()["data"]["user"])

        new_csrf = self.client.cookies["csrftoken"].value
        second_logout = self.client.post(
            self.logout_url,
            HTTP_X_CSRFTOKEN=new_csrf,
        )
        self.assertEqual(second_logout.status_code, 401)
        self.assertEqual(second_logout.json()["error"]["code"], "AUTH_REQUIRED")


class ProfileApiTests(TestCase):
    """OP-ACC-05 (GET) & OP-ACC-06 (PATCH) /api/v1/auth/me/ tests."""

    @classmethod
    def setUpTestData(cls):
        cls.user = User.objects.create_user(
            email="profile.user@example.com",
            phone_number="09120000301",
            first_name="Sara",
            last_name="Ahmadi",
            password="StrongPassword!94",
        )
        cls.csrf_url = reverse("accounts:csrf")
        cls.login_url = reverse("accounts:login")
        cls.me_url = reverse("accounts:me")

    def setUp(self):
        super().setUp()
        self.client = Client(enforce_csrf_checks=True)
        self.client.get(self.csrf_url)
        self.csrf_token = self.client.cookies["csrftoken"].value

    def _login_user(self):
        res = self.client.post(
            self.login_url,
            data=json.dumps(
                {"identifier": "profile.user@example.com", "password": "StrongPassword!94"}
            ),
            content_type="application/json",
            HTTP_X_CSRFTOKEN=self.csrf_token,
        )
        self.assertEqual(res.status_code, 200)
        self.csrf_token = self.client.cookies["csrftoken"].value

    def test_guest_receives_401_auth_required_on_get_and_patch(self):
        get_res = self.client.get(self.me_url)
        self.assertEqual(get_res.status_code, 401)
        self.assertEqual(get_res.json()["error"]["code"], "AUTH_REQUIRED")

        patch_res = self.client.patch(
            self.me_url,
            data=json.dumps({"first_name": "X", "last_name": "Y"}),
            content_type="application/json",
            HTTP_X_CSRFTOKEN=self.csrf_token,
        )
        self.assertEqual(patch_res.status_code, 401)
        self.assertEqual(patch_res.json()["error"]["code"], "AUTH_REQUIRED")

    def test_authenticated_get_returns_safe_user_without_username_or_flags(self):
        self._login_user()
        res = self.client.get(self.me_url)
        self.assertEqual(res.status_code, 200)
        body = res.json()
        self.assertIsNone(body["meta"])
        self.assertIsNone(body["error"])
        data = body["data"]
        self.assertEqual(data["first_name"], "Sara")
        self.assertEqual(data["last_name"], "Ahmadi")
        self.assertEqual(data["email"], "profile.user@example.com")
        self.assertEqual(data["phone_number"], "09120000301")
        for forbidden_key in ("username", "password", "is_staff", "is_superuser", "is_active"):
            self.assertNotIn(forbidden_key, data)

    def test_patch_requires_csrf_and_rejects_disallowed_http_methods(self):
        self._login_user()
        no_csrf = self.client.patch(
            self.me_url,
            data=json.dumps({"first_name": "Sara", "last_name": "Updated"}),
            content_type="application/json",
        )
        self.assertEqual(no_csrf.status_code, 403)
        self.assertEqual(no_csrf.json()["error"]["code"], "PERMISSION_DENIED")

        post_res = self.client.post(
            self.me_url,
            data=json.dumps({"first_name": "Sara", "last_name": "Updated"}),
            content_type="application/json",
            HTTP_X_CSRFTOKEN=self.csrf_token,
        )
        self.assertEqual(post_res.status_code, 405)

    def test_patch_updates_only_names_and_ignores_readonly_and_security_fields(self):
        self._login_user()
        original_username = self.user.username

        res = self.client.patch(
            self.me_url,
            data=json.dumps(
                {
                    "first_name": "  SaraEdited  ",
                    "last_name": "  Mohammadi  ",
                    "email": "hacked@example.com",
                    "phone_number": "09999999999",
                    "username": "hacked_username",
                    "is_staff": True,
                    "is_superuser": True,
                    "is_active": False,
                }
            ),
            content_type="application/json",
            HTTP_X_CSRFTOKEN=self.csrf_token,
        )
        self.assertEqual(res.status_code, 200)
        data = res.json()["data"]
        self.assertEqual(data["first_name"], "SaraEdited")
        self.assertEqual(data["last_name"], "Mohammadi")
        self.assertEqual(data["email"], "profile.user@example.com")
        self.assertEqual(data["phone_number"], "09120000301")

        self.user.refresh_from_db()
        self.assertEqual(self.user.first_name, "SaraEdited")
        self.assertEqual(self.user.last_name, "Mohammadi")
        self.assertEqual(self.user.email, "profile.user@example.com")
        self.assertEqual(self.user.phone_number, "09120000301")
        self.assertEqual(self.user.username, original_username)
        self.assertFalse(self.user.is_staff)
        self.assertFalse(self.user.is_superuser)
        self.assertTrue(self.user.is_active)

    def test_patch_rejects_blank_names_with_400(self):
        self._login_user()
        res = self.client.patch(
            self.me_url,
            data=json.dumps({"first_name": "   ", "last_name": ""}),
            content_type="application/json",
            HTTP_X_CSRFTOKEN=self.csrf_token,
        )
        self.assertEqual(res.status_code, 400)
        body = res.json()
        self.assertEqual(body["error"]["code"], "FIELD_INVALID")
        self.assertIn("first_name", body["field_errors"])
        self.assertIn("last_name", body["field_errors"])


class PasswordChangeApiTests(TestCase):
    """OP-ACC-07 (POST /api/v1/auth/password/change/) tests."""

    @classmethod
    def setUpTestData(cls):
        cls.user = User.objects.create_user(
            email="pwchange.user@example.com",
            phone_number="09120000201",
            first_name="Pw",
            last_name="Changer",
            password="StrongPassword!94",
        )
        cls.csrf_url = reverse("accounts:csrf")
        cls.login_url = reverse("accounts:login")
        cls.me_url = reverse("accounts:me")
        cls.pw_change_url = reverse("accounts:password_change")

    def setUp(self):
        super().setUp()
        self.client = Client(enforce_csrf_checks=True)
        self.client.get(self.csrf_url)
        self.csrf_token = self.client.cookies["csrftoken"].value

    def _login_user(self):
        res = self.client.post(
            self.login_url,
            data=json.dumps(
                {"identifier": "pwchange.user@example.com", "password": "StrongPassword!94"}
            ),
            content_type="application/json",
            HTTP_X_CSRFTOKEN=self.csrf_token,
        )
        self.assertEqual(res.status_code, 200)
        self.csrf_token = self.client.cookies["csrftoken"].value

    def test_guest_and_csrf_and_method_enforcement(self):
        guest_res = self.client.post(
            self.pw_change_url,
            data=json.dumps(
                {
                    "current_password": "StrongPassword!94",
                    "new_password": "NewStrongPassword!99",
                    "new_password_confirmation": "NewStrongPassword!99",
                }
            ),
            content_type="application/json",
            HTTP_X_CSRFTOKEN=self.csrf_token,
        )
        self.assertEqual(guest_res.status_code, 401)
        self.assertEqual(guest_res.json()["error"]["code"], "AUTH_REQUIRED")

        self._login_user()
        no_csrf = self.client.post(
            self.pw_change_url,
            data=json.dumps({}),
            content_type="application/json",
        )
        self.assertEqual(no_csrf.status_code, 403)
        self.assertEqual(no_csrf.json()["error"]["code"], "PERMISSION_DENIED")

        get_res = self.client.get(self.pw_change_url)
        self.assertEqual(get_res.status_code, 405)

    def test_wrong_current_password_or_weak_or_mismatched_new_password_returns_400(self):
        self._login_user()

        invalid_cases = [
            (
                "wrong_current_password",
                {
                    "current_password": "WrongPassword!94",
                    "new_password": "NewStrongPassword!99",
                    "new_password_confirmation": "NewStrongPassword!99",
                },
                "current_password",
            ),
            (
                "mismatch_confirmation",
                {
                    "current_password": "StrongPassword!94",
                    "new_password": "NewStrongPassword!99",
                    "new_password_confirmation": "DifferentPassword!99",
                },
                "new_password_confirmation",
            ),
            (
                "numeric_only_new_password",
                {
                    "current_password": "StrongPassword!94",
                    "new_password": "1234567890",
                    "new_password_confirmation": "1234567890",
                },
                "new_password",
            ),
        ]

        for label, payload, expected_field in invalid_cases:
            with self.subTest(case=label):
                res = self.client.post(
                    self.pw_change_url,
                    data=json.dumps(payload),
                    content_type="application/json",
                    HTTP_X_CSRFTOKEN=self.csrf_token,
                )
                self.assertEqual(res.status_code, 400)
                body = res.json()
                self.assertEqual(body["error"]["code"], "FIELD_INVALID")
                self.assertIn(expected_field, body["field_errors"])

        self.user.refresh_from_db()
        self.assertTrue(self.user.check_password("StrongPassword!94"))

    def test_valid_password_change_keeps_session_and_rotates_csrf(self):
        self._login_user()
        old_csrf = self.csrf_token

        res = self.client.post(
            self.pw_change_url,
            data=json.dumps(
                {
                    "current_password": "StrongPassword!94",
                    "new_password": "NewStrongPassword!99",
                    "new_password_confirmation": "NewStrongPassword!99",
                }
            ),
            content_type="application/json",
            HTTP_X_CSRFTOKEN=old_csrf,
        )
        self.assertEqual(res.status_code, 200)
        self.assertEqual(
            res.json(),
            {
                "data": {"password_changed": True},
                "meta": None,
                "error": None,
            },
        )
        self.assertNotEqual(self.client.cookies["csrftoken"].value, old_csrf)

        # Session hash updated: authenticated /me/ still works without re-login.
        me_res = self.client.get(self.me_url)
        self.assertEqual(me_res.status_code, 200)
        self.assertEqual(me_res.json()["data"]["email"], "pwchange.user@example.com")

        self.user.refresh_from_db()
        self.assertTrue(self.user.check_password("NewStrongPassword!99"))
        self.assertFalse(self.user.check_password("StrongPassword!94"))
