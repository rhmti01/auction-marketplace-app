import json

from django.contrib.auth import get_user_model
from django.test import Client, TestCase

User = get_user_model()

SAFE_USER_KEYS = {
    "id",
    "first_name",
    "last_name",
    "email",
    "phone_number",
    "date_joined",
}


class AccountsApiIntegrationTests(TestCase):
    """
    Independent API & CSRF integration suite (S1-PB04-TEST-01) covering
    OP-ACC-01..07 and AC-01..05 with enforce_csrf_checks=True on PostgreSQL.
    """

    def setUp(self):
        self.client = Client(enforce_csrf_checks=True)
        self.password = "StrongPass!2026"
        self.user = User.objects.create_user(
            email="sara.ahmadi@example.com",
            phone_number="09123456789",
            first_name="Sara",
            last_name="Ahmadi",
            password=self.password,
        )

    def _bootstrap_csrf(self) -> str:
        response = self.client.get("/api/v1/auth/csrf/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response["Content-Type"], "application/json")
        return response.cookies["csrftoken"].value

    def _json_request(self, method: str, path: str, payload: dict | None = None, csrf: str | None = None):
        headers = {}
        if csrf is not None:
            headers["HTTP_X_CSRFTOKEN"] = csrf
        body = json.dumps(payload) if payload is not None else ""
        return getattr(self.client, method.lower())(
            path,
            data=body,
            content_type="application/json",
            **headers,
        )

    def _assert_safe_user(self, data: dict):
        self.assertEqual(set(data.keys()), SAFE_USER_KEYS)
        self.assertNotIn("username", data)
        self.assertNotIn("password", data)
        self.assertNotIn("is_staff", data)
        self.assertNotIn("is_superuser", data)
        self.assertNotIn("is_active", data)

    def test_op_acc_01_csrf_bootstrap_and_session_status(self):
        guest_res = self.client.get("/api/v1/auth/csrf/")
        self.assertEqual(guest_res.status_code, 200)
        self.assertIn("csrftoken", guest_res.cookies)
        self.assertEqual(
            guest_res.json(),
            {"data": {"authenticated": False, "user": None}, "meta": None, "error": None},
        )

        csrf = guest_res.cookies["csrftoken"].value
        login_res = self._json_request(
            "POST",
            "/api/v1/auth/login/",
            {"identifier": self.user.email, "password": self.password},
            csrf=csrf,
        )
        self.assertEqual(login_res.status_code, 200)

        auth_res = self.client.get("/api/v1/auth/csrf/")
        self.assertEqual(auth_res.status_code, 200)
        body = auth_res.json()
        self.assertTrue(body["data"]["authenticated"])
        self._assert_safe_user(body["data"]["user"])
        self.assertEqual(body["data"]["user"]["email"], self.user.email)

    def test_csrf_and_auth_boundaries_return_json_without_html_leaks(self):
        # Missing CSRF token on unsafe endpoints -> 403 JSON (no HTML 403)
        unsafe_cases = [
            ("POST", "/api/v1/auth/register/", {"email": "x@example.com"}),
            ("POST", "/api/v1/auth/login/", {"identifier": "x@example.com", "password": "p"}),
            ("POST", "/api/v1/auth/logout/", {}),
            ("PATCH", "/api/v1/auth/me/", {"first_name": "A", "last_name": "B"}),
            (
                "POST",
                "/api/v1/auth/password/change/",
                {
                    "current_password": "p",
                    "new_password": "NewStrongPassword!99",
                    "new_password_confirmation": "NewStrongPassword!99",
                },
            ),
        ]
        for method, path, payload in unsafe_cases:
            res = self._json_request(method, path, payload, csrf=None)
            self.assertEqual(res.status_code, 403, f"Expected 403 JSON for {method} {path}")
            self.assertEqual(res["Content-Type"], "application/json")
            body = res.json()
            self.assertIsNone(body["data"])
            self.assertEqual(body["error"]["code"], "PERMISSION_DENIED")

        # Unauthenticated GET /me/ -> 401 JSON (no HTML 302 redirect)
        me_res = self.client.get("/api/v1/auth/me/")
        self.assertEqual(me_res.status_code, 401)
        self.assertEqual(me_res["Content-Type"], "application/json")
        self.assertEqual(me_res.json()["error"]["code"], "AUTH_REQUIRED")

        # GET /logout/ rejected (405)
        logout_get = self.client.get("/api/v1/auth/logout/")
        self.assertEqual(logout_get.status_code, 405)

    def test_op_acc_02_register_ac01_and_ac02(self):
        csrf = self._bootstrap_csrf()
        initial_count = User.objects.count()

        # AC-01: Valid registration creates 1 user, hashes password, no auto-login (DEC-02)
        res = self._json_request(
            "POST",
            "/api/v1/auth/register/",
            {
                "first_name": "Ali",
                "last_name": "Rezaei",
                "email": "  ALI.Rezaei@Example.COM ",
                "phone_number": "09120001122",
                "password": "StrongPassword!99",
                "password_confirmation": "StrongPassword!99",
            },
            csrf=csrf,
        )
        self.assertEqual(res.status_code, 201)
        self.assertEqual(User.objects.count(), initial_count + 1)

        body = res.json()
        self._assert_safe_user(body["data"])
        self.assertEqual(body["data"]["email"], "ali.rezaei@example.com")

        created = User.objects.get(email="ali.rezaei@example.com")
        self.assertTrue(created.check_password("StrongPassword!99"))
        self.assertTrue(bool(created.username))

        # DEC-02: Guest remains unauthenticated
        csrf_res = self.client.get("/api/v1/auth/csrf/")
        self.assertFalse(csrf_res.json()["data"]["authenticated"])

        # AC-02: Duplicate email (case-insensitive) & duplicate phone rejected
        dup_email_res = self._json_request(
            "POST",
            "/api/v1/auth/register/",
            {
                "first_name": "Other",
                "last_name": "User",
                "email": "ALI.REZAEI@EXAMPLE.COM",
                "phone_number": "09120001199",
                "password": "StrongPassword!99",
                "password_confirmation": "StrongPassword!99",
            },
            csrf=csrf,
        )
        self.assertIn(dup_email_res.status_code, (400, 409))
        self.assertEqual(User.objects.count(), initial_count + 1)

        dup_phone_res = self._json_request(
            "POST",
            "/api/v1/auth/register/",
            {
                "first_name": "Other",
                "last_name": "User",
                "email": "other.unique@example.com",
                "phone_number": "09120001122",
                "password": "StrongPassword!99",
                "password_confirmation": "StrongPassword!99",
            },
            csrf=csrf,
        )
        self.assertIn(dup_phone_res.status_code, (400, 409))
        self.assertEqual(User.objects.count(), initial_count + 1)

        # AC-02: Non-ASCII phone, empty first_name, mismatched password -> 400 FIELD_INVALID
        invalid_res = self._json_request(
            "POST",
            "/api/v1/auth/register/",
            {
                "first_name": "   ",
                "last_name": "Rezaei",
                "email": "valid.new@example.com",
                "phone_number": "۰۹۱۲۳۴۵۶۷۸۹",
                "password": "StrongPassword!99",
                "password_confirmation": "DifferentPass!99",
            },
            csrf=csrf,
        )
        self.assertEqual(invalid_res.status_code, 400)
        invalid_body = invalid_res.json()
        self.assertEqual(invalid_body["error"]["code"], "FIELD_INVALID")
        self.assertIn("first_name", invalid_body["field_errors"])
        self.assertIn("phone_number", invalid_body["field_errors"])
        self.assertIn("password_confirmation", invalid_body["field_errors"])
        self.assertEqual(User.objects.count(), initial_count + 1)

    def test_op_acc_03_login_and_op_acc_04_logout_ac03_ac04(self):
        pre_login_csrf = self._bootstrap_csrf()

        # AC-04: Wrong password & inactive account return identical neutral 401 AUTH_INVALID
        bad_login = self._json_request(
            "POST",
            "/api/v1/auth/login/",
            {"identifier": self.user.email, "password": "WrongPassword!99"},
            csrf=pre_login_csrf,
        )
        self.assertEqual(bad_login.status_code, 401)
        self.assertEqual(bad_login.json()["error"]["code"], "AUTH_INVALID")
        self.assertEqual(bad_login.json()["field_errors"], {})

        inactive = User.objects.create_user(
            email="inactive@example.com",
            phone_number="09129998877",
            first_name="Inactive",
            last_name="User",
            password=self.password,
            is_active=False,
        )
        inactive_login = self._json_request(
            "POST",
            "/api/v1/auth/login/",
            {"identifier": inactive.phone_number, "password": self.password},
            csrf=pre_login_csrf,
        )
        self.assertEqual(inactive_login.status_code, 401)
        self.assertEqual(inactive_login.json()["error"]["code"], "AUTH_INVALID")
        self.assertEqual(inactive_login.json()["message"] if "message" in inactive_login.json() else inactive_login.json()["error"]["message"], bad_login.json()["error"]["message"])

        # AC-03: Login with phone_number establishes session and rotates CSRF token
        ok_login = self._json_request(
            "POST",
            "/api/v1/auth/login/",
            {"identifier": self.user.phone_number, "password": self.password},
            csrf=pre_login_csrf,
        )
        self.assertEqual(ok_login.status_code, 200)
        self._assert_safe_user(ok_login.json()["data"])
        rotated_csrf = ok_login.cookies["csrftoken"].value
        self.assertNotEqual(rotated_csrf, pre_login_csrf)

        # Old CSRF token is rejected after rotation
        stale_csrf_logout = self._json_request(
            "POST",
            "/api/v1/auth/logout/",
            {},
            csrf=pre_login_csrf,
        )
        self.assertEqual(stale_csrf_logout.status_code, 403)

        # OP-ACC-04: Valid logout invalidates session
        logout_res = self._json_request(
            "POST",
            "/api/v1/auth/logout/",
            {},
            csrf=rotated_csrf,
        )
        self.assertEqual(logout_res.status_code, 200)
        self.assertEqual(
            logout_res.json(),
            {"data": {"logged_out": True}, "meta": None, "error": None},
        )

        after_logout_me = self.client.get("/api/v1/auth/me/")
        self.assertEqual(after_logout_me.status_code, 401)
        self.assertEqual(after_logout_me.json()["error"]["code"], "AUTH_REQUIRED")

    def test_op_acc_05_and_06_profile_ac05_and_op_acc_07_password_change(self):
        csrf = self._bootstrap_csrf()
        login_res = self._json_request(
            "POST",
            "/api/v1/auth/login/",
            {"identifier": self.user.email, "password": self.password},
            csrf=csrf,
        )
        self.assertEqual(login_res.status_code, 200)
        csrf = login_res.cookies["csrftoken"].value

        # OP-ACC-05: GET /me/
        me_res = self.client.get("/api/v1/auth/me/")
        self.assertEqual(me_res.status_code, 200)
        self._assert_safe_user(me_res.json()["data"])

        # AC-05: PATCH /me/ updates only first_name/last_name, ignores/blocks security & read-only fields
        patch_res = self._json_request(
            "PATCH",
            "/api/v1/auth/me/",
            {
                "first_name": "Negin",
                "last_name": "Karimi",
                "email": "attacker@example.com",
                "phone_number": "09120000000",
                "is_staff": True,
                "is_superuser": True,
                "is_active": False,
                "username": "hacked",
            },
            csrf=csrf,
        )
        self.assertEqual(patch_res.status_code, 200)
        self._assert_safe_user(patch_res.json()["data"])

        self.user.refresh_from_db()
        self.assertEqual(self.user.first_name, "Negin")
        self.assertEqual(self.user.last_name, "Karimi")
        self.assertEqual(self.user.email, "sara.ahmadi@example.com")
        self.assertEqual(self.user.phone_number, "09123456789")
        self.assertFalse(self.user.is_staff)
        self.assertFalse(self.user.is_superuser)
        self.assertTrue(self.user.is_active)

        # OP-ACC-07: Wrong current_password -> 400 FIELD_INVALID
        bad_pwd_res = self._json_request(
            "POST",
            "/api/v1/auth/password/change/",
            {
                "current_password": "WrongPassword!94",
                "new_password": "NewStrongPassword!99",
                "new_password_confirmation": "NewStrongPassword!99",
            },
            csrf=csrf,
        )
        self.assertEqual(bad_pwd_res.status_code, 400)
        self.assertEqual(bad_pwd_res.json()["error"]["code"], "FIELD_INVALID")

        # OP-ACC-07: Valid password change keeps session alive and rotates CSRF token
        new_password = "NewStrongPassword!99"
        ok_pwd_res = self._json_request(
            "POST",
            "/api/v1/auth/password/change/",
            {
                "current_password": self.password,
                "new_password": new_password,
                "new_password_confirmation": new_password,
            },
            csrf=csrf,
        )
        self.assertEqual(ok_pwd_res.status_code, 200)
        self.assertEqual(
            ok_pwd_res.json(),
            {"data": {"password_changed": True}, "meta": None, "error": None},
        )
        csrf_after_pwd = ok_pwd_res.cookies["csrftoken"].value

        # Session still valid (update_session_auth_hash)
        still_me = self.client.get("/api/v1/auth/me/")
        self.assertEqual(still_me.status_code, 200)

        # Logout and verify login with new password works and old password fails
        self._json_request("POST", "/api/v1/auth/logout/", {}, csrf=csrf_after_pwd)
        fresh_csrf = self._bootstrap_csrf()

        old_pwd_login = self._json_request(
            "POST",
            "/api/v1/auth/login/",
            {"identifier": self.user.email, "password": self.password},
            csrf=fresh_csrf,
        )
        self.assertEqual(old_pwd_login.status_code, 401)

        new_pwd_login = self._json_request(
            "POST",
            "/api/v1/auth/login/",
            {"identifier": self.user.email, "password": new_password},
            csrf=fresh_csrf,
        )
        self.assertEqual(new_pwd_login.status_code, 200)
