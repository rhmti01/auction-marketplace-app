import { describe, expect, it } from "vitest";

import {
  ACCOUNTS_ENDPOINTS,
  createAccountsMockFetch,
  MOCK_CSRF_TOKEN,
  MOCK_SAFE_USER,
  type ErrorEnvelope,
  type LogoutData,
  type PasswordChangeData,
  type SafeUser,
  type SessionStatusData,
  type SuccessEnvelope,
} from "@/mocks";

describe("S1-PB01-INT-01 Accounts API Mocks (OP-ACC-01..07)", () => {
  it("OP-ACC-01 returns guest session initially and authenticated session after login", async () => {
    const mockFetch = createAccountsMockFetch();

    const guestRes = await mockFetch(ACCOUNTS_ENDPOINTS.OP_ACC_01.path);
    expect(guestRes.status).toBe(200);
    const guestBody = (await guestRes.json()) as SuccessEnvelope<SessionStatusData>;
    expect(guestBody).toEqual({
      data: { authenticated: false, user: null },
      meta: null,
      error: null,
    });

    await mockFetch(ACCOUNTS_ENDPOINTS.OP_ACC_03.path, {
      method: "POST",
      headers: { "X-CSRFToken": MOCK_CSRF_TOKEN },
      body: JSON.stringify({
        identifier: `  ${MOCK_SAFE_USER.email.toUpperCase()}  `,
        password: "StrongPassword!94",
      }),
    });

    const authRes = await mockFetch(ACCOUNTS_ENDPOINTS.OP_ACC_01.path);
    expect(authRes.status).toBe(200);
    const authBody = (await authRes.json()) as SuccessEnvelope<SessionStatusData>;
    expect(authBody.data.authenticated).toBe(true);
    expect(authBody.data.user?.email).toBe(MOCK_SAFE_USER.email);
  });

  it("enforces X-CSRFToken on unsafe POST and PATCH endpoints", async () => {
    const mockFetch = createAccountsMockFetch();

    const missingCsrf = await mockFetch(ACCOUNTS_ENDPOINTS.OP_ACC_03.path, {
      method: "POST",
      body: JSON.stringify({ identifier: MOCK_SAFE_USER.email, password: "StrongPassword!94" }),
    });
    expect(missingCsrf.status).toBe(403);
    const missingBody = (await missingCsrf.json()) as ErrorEnvelope;
    expect(missingBody.error.code).toBe("PERMISSION_DENIED");
    expect(missingBody.data).toBeNull();

    const wrongCsrf = await mockFetch(ACCOUNTS_ENDPOINTS.OP_ACC_06.path, {
      method: "PATCH",
      headers: { "X-CSRFToken": "invalid-token" },
      body: JSON.stringify({ first_name: "سارا", last_name: "احمدی" }),
    });
    expect(wrongCsrf.status).toBe(403);
  });

  it("OP-ACC-02 validates fields (400), registers without auto-login (201), and detects duplicates (409)", async () => {
    const mockFetch = createAccountsMockFetch();

    // 400 FIELD_INVALID: invalid phone_number & password mismatch
    const invalidRes = await mockFetch(ACCOUNTS_ENDPOINTS.OP_ACC_02.path, {
      method: "POST",
      headers: { "X-CSRFToken": MOCK_CSRF_TOKEN },
      body: JSON.stringify({
        first_name: "",
        last_name: "رضایی",
        email: "ali@example.com",
        phone_number: "۰۹۱۲۳۴۵۶۷۸۹",
        password: "StrongPassword!99",
        password_confirmation: "Mismatch!99",
      }),
    });
    expect(invalidRes.status).toBe(400);
    const invalidBody = (await invalidRes.json()) as ErrorEnvelope;
    expect(invalidBody.error.code).toBe("FIELD_INVALID");
    expect(invalidBody.field_errors.first_name).toBeDefined();
    expect(invalidBody.field_errors.phone_number).toBeDefined();
    expect(invalidBody.field_errors.password_confirmation).toBeDefined();

    // 201 Created without auto-login (DEC-02)
    const regRes = await mockFetch(ACCOUNTS_ENDPOINTS.OP_ACC_02.path, {
      method: "POST",
      headers: { "X-CSRFToken": MOCK_CSRF_TOKEN },
      body: JSON.stringify({
        first_name: "علی",
        last_name: "رضایی",
        email: "Ali.Rezaei@Example.com",
        phone_number: "09120001122",
        password: "StrongPassword!99",
        password_confirmation: "StrongPassword!99",
      }),
    });
    expect(regRes.status).toBe(201);
    const regBody = (await regRes.json()) as SuccessEnvelope<SafeUser>;
    expect(regBody.data.email).toBe("ali.rezaei@example.com");
    expect(regBody.data).not.toHaveProperty("username");
    expect(regBody.data).not.toHaveProperty("password");

    const csrfRes = await mockFetch(ACCOUNTS_ENDPOINTS.OP_ACC_01.path);
    const csrfBody = (await csrfRes.json()) as SuccessEnvelope<SessionStatusData>;
    expect(csrfBody.data.authenticated).toBe(false);

    // 409 CONCURRENT_CONFLICT on duplicate email
    const dupEmailRes = await mockFetch(ACCOUNTS_ENDPOINTS.OP_ACC_02.path, {
      method: "POST",
      headers: { "X-CSRFToken": MOCK_CSRF_TOKEN },
      body: JSON.stringify({
        first_name: "علی",
        last_name: "رضایی",
        email: "ali.rezaei@example.com",
        phone_number: "09120001123",
        password: "StrongPassword!99",
        password_confirmation: "StrongPassword!99",
      }),
    });
    expect(dupEmailRes.status).toBe(409);
    const dupEmailBody = (await dupEmailRes.json()) as ErrorEnvelope;
    expect(dupEmailBody.error.code).toBe("CONCURRENT_CONFLICT");

    // 409 CONCURRENT_CONFLICT on duplicate phone_number
    const dupPhoneRes = await mockFetch(ACCOUNTS_ENDPOINTS.OP_ACC_02.path, {
      method: "POST",
      headers: { "X-CSRFToken": MOCK_CSRF_TOKEN },
      body: JSON.stringify({
        first_name: "علی",
        last_name: "رضایی",
        email: "ali2@example.com",
        phone_number: "09120001122",
        password: "StrongPassword!99",
        password_confirmation: "StrongPassword!99",
      }),
    });
    expect(dupPhoneRes.status).toBe(409);
    const dupPhoneBody = (await dupPhoneRes.json()) as ErrorEnvelope;
    expect(dupPhoneBody.error.code).toBe("CONCURRENT_CONFLICT");
  });

  it("OP-ACC-03..07 handles invalid login, profile view/update validation, password change, and logout", async () => {
    const mockFetch = createAccountsMockFetch();

    // Unauthenticated /me returns 401 AUTH_REQUIRED
    const unauthMe = await mockFetch(ACCOUNTS_ENDPOINTS.OP_ACC_05.path);
    expect(unauthMe.status).toBe(401);

    // Invalid login returns neutral 401 AUTH_INVALID
    const badLogin = await mockFetch(ACCOUNTS_ENDPOINTS.OP_ACC_03.path, {
      method: "POST",
      headers: { "X-CSRFToken": MOCK_CSRF_TOKEN },
      body: JSON.stringify({
        identifier: MOCK_SAFE_USER.phone_number,
        password: "WrongPassword",
      }),
    });
    expect(badLogin.status).toBe(401);
    const badLoginBody = (await badLogin.json()) as ErrorEnvelope;
    expect(badLoginBody.error.code).toBe("AUTH_INVALID");
    expect(badLoginBody.field_errors).toEqual({});

    // Login with phone_number
    const loginRes = await mockFetch(ACCOUNTS_ENDPOINTS.OP_ACC_03.path, {
      method: "POST",
      headers: { "X-CSRFToken": MOCK_CSRF_TOKEN },
      body: JSON.stringify({
        identifier: MOCK_SAFE_USER.phone_number,
        password: "StrongPassword!94",
      }),
    });
    expect(loginRes.status).toBe(200);
    const rotatedCsrf = `${MOCK_CSRF_TOKEN}-rotated`;

    // Profile GET
    const meRes = await mockFetch(ACCOUNTS_ENDPOINTS.OP_ACC_05.path);
    expect(meRes.status).toBe(200);
    const meBody = (await meRes.json()) as SuccessEnvelope<SafeUser>;
    expect(meBody.data.phone_number).toBe(MOCK_SAFE_USER.phone_number);

    // Profile PATCH rejects empty first_name (DEC-03)
    const badPatch = await mockFetch(ACCOUNTS_ENDPOINTS.OP_ACC_06.path, {
      method: "PATCH",
      headers: { "X-CSRFToken": rotatedCsrf },
      body: JSON.stringify({ first_name: "   ", last_name: "محمدی" }),
    });
    expect(badPatch.status).toBe(400);

    // Profile PATCH valid
    const patchRes = await mockFetch(ACCOUNTS_ENDPOINTS.OP_ACC_06.path, {
      method: "PATCH",
      headers: { "X-CSRFToken": rotatedCsrf },
      body: JSON.stringify({ first_name: "سارا", last_name: "محمدی" }),
    });
    expect(patchRes.status).toBe(200);
    const patchBody = (await patchRes.json()) as SuccessEnvelope<SafeUser>;
    expect(patchBody.data.last_name).toBe("محمدی");

    // Password change rejects wrong current_password
    const badPwd = await mockFetch(ACCOUNTS_ENDPOINTS.OP_ACC_07.path, {
      method: "POST",
      headers: { "X-CSRFToken": rotatedCsrf },
      body: JSON.stringify({
        current_password: "WrongCurrentPassword",
        new_password: "NewStrongPassword!99",
        new_password_confirmation: "NewStrongPassword!99",
      }),
    });
    expect(badPwd.status).toBe(400);

    // Password change valid
    const pwdRes = await mockFetch(ACCOUNTS_ENDPOINTS.OP_ACC_07.path, {
      method: "POST",
      headers: { "X-CSRFToken": rotatedCsrf },
      body: JSON.stringify({
        current_password: "StrongPassword!94",
        new_password: "NewStrongPassword!99",
        new_password_confirmation: "NewStrongPassword!99",
      }),
    });
    expect(pwdRes.status).toBe(200);
    const pwdBody = (await pwdRes.json()) as SuccessEnvelope<PasswordChangeData>;
    expect(pwdBody.data.password_changed).toBe(true);

    // Logout
    const logoutRes = await mockFetch(ACCOUNTS_ENDPOINTS.OP_ACC_04.path, {
      method: "POST",
      headers: { "X-CSRFToken": rotatedCsrf },
    });
    expect(logoutRes.status).toBe(200);
    const logoutBody = (await logoutRes.json()) as SuccessEnvelope<LogoutData>;
    expect(logoutBody.data.logged_out).toBe(true);

    // Subsequent /me returns 401 AUTH_REQUIRED
    const afterLogoutMe = await mockFetch(ACCOUNTS_ENDPOINTS.OP_ACC_05.path);
    expect(afterLogoutMe.status).toBe(401);
  });
});
