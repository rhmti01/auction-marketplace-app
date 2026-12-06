import {
  ACCOUNTS_ENDPOINTS,
  type ErrorEnvelope,
  type FieldErrorItem,
  type LoginRequest,
  type PasswordChangeRequest,
  type ProfileUpdateRequest,
  type RegisterRequest,
  type SafeUser,
  type SuccessEnvelope,
} from "./contracts";
import {
  MOCK_CSRF_TOKEN,
  MOCK_ERROR_AUTH_INVALID,
  MOCK_ERROR_AUTH_REQUIRED,
  MOCK_ERROR_PERMISSION_DENIED,
  MOCK_LOGOUT_SUCCESS,
  MOCK_PASSWORD_CHANGE_SUCCESS,
  MOCK_SAFE_USER,
} from "./fixtures";

type MockUserRecord = SafeUser & {
  password: string;
};

export type AccountsMockState = {
  csrfToken: string;
  currentUserId: number | null;
  users: MockUserRecord[];
  nextId: number;
};

const PHONE_REGEX = /^[0-9]{11}$/;
const EMAIL_REGEX = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

function jsonResponse<T>(body: T, status: number): Response {
  return new Response(JSON.stringify(body), {
    status,
    headers: { "Content-Type": "application/json" },
  });
}

function successEnvelope<T>(data: T): SuccessEnvelope<T> {
  return { data, meta: null, error: null };
}

function fieldInvalidEnvelope(
  fieldErrors: Record<string, FieldErrorItem[]>,
  message = "لطفاً خطاهای مشخص‌شده در فرم را برطرف کنید.",
): ErrorEnvelope {
  return {
    data: null,
    error: { code: "FIELD_INVALID", message },
    field_errors: fieldErrors,
  };
}

function toSafeUser(record: MockUserRecord): SafeUser {
  return {
    id: record.id,
    first_name: record.first_name,
    last_name: record.last_name,
    email: record.email,
    phone_number: record.phone_number,
    date_joined: record.date_joined,
  };
}

function parseJsonBody<T>(init?: RequestInit): T | null {
  if (typeof init?.body !== "string") {
    return null;
  }
  try {
    return JSON.parse(init.body) as T;
  } catch {
    return null;
  }
}

function getHeader(headers: HeadersInit | undefined, name: string): string | null {
  if (!headers) {
    return null;
  }
  return new Headers(headers).get(name);
}

export function createInitialMockState(): AccountsMockState {
  return {
    csrfToken: MOCK_CSRF_TOKEN,
    currentUserId: null,
    users: [
      {
        ...MOCK_SAFE_USER,
        password: "StrongPassword!94",
      },
    ],
    nextId: 13,
  };
}

/**
 * هندلر ایزوله Mock برای توسعه موازی فرانت‌اند مطابق OP-ACC-01..07.
 */
export function createAccountsMockFetch(initialState?: AccountsMockState) {
  const state = initialState ?? createInitialMockState();

  return async function mockFetch(
    input: RequestInfo | URL,
    init?: RequestInit,
  ): Promise<Response> {
    const rawUrl = typeof input === "string" ? input : input instanceof URL ? input.pathname : input.url;
    const pathname = rawUrl.startsWith("http") ? new URL(rawUrl).pathname : rawUrl.split("?")[0];
    const method = (init?.method ?? "GET").toUpperCase();

    // OP-ACC-01: GET /api/v1/auth/csrf/
    if (pathname === ACCOUNTS_ENDPOINTS.OP_ACC_01.path && method === "GET") {
      const currentUser =
        state.currentUserId === null
          ? null
          : state.users.find((u) => u.id === state.currentUserId) ?? null;

      return jsonResponse(
        successEnvelope({
          authenticated: currentUser !== null,
          user: currentUser ? toSafeUser(currentUser) : null,
        }),
        200,
      );
    }

    // OP-ACC-05: GET /api/v1/auth/me/
    if (pathname === ACCOUNTS_ENDPOINTS.OP_ACC_05.path && method === "GET") {
      const currentUser = state.users.find((u) => u.id === state.currentUserId) ?? null;
      if (!currentUser) {
        return jsonResponse(MOCK_ERROR_AUTH_REQUIRED, 401);
      }
      return jsonResponse(successEnvelope(toSafeUser(currentUser)), 200);
    }

    // Enforce X-CSRFToken on unsafe methods (POST / PATCH)
    if (method === "POST" || method === "PATCH") {
      const csrfHeader = getHeader(init?.headers, "X-CSRFToken");
      if (!csrfHeader || csrfHeader !== state.csrfToken) {
        return jsonResponse(MOCK_ERROR_PERMISSION_DENIED, 403);
      }
    }

    // OP-ACC-02: POST /api/v1/auth/register/
    if (pathname === ACCOUNTS_ENDPOINTS.OP_ACC_02.path && method === "POST") {
      const payload = parseJsonBody<Partial<RegisterRequest>>(init);
      if (!payload) {
        return jsonResponse(fieldInvalidEnvelope({}, "بدنه درخواست نامعتبر است."), 400);
      }

      const fieldErrors: Record<string, FieldErrorItem[]> = {};
      const firstName = payload.first_name?.trim() ?? "";
      const lastName = payload.last_name?.trim() ?? "";
      const email = payload.email?.trim().toLowerCase() ?? "";
      const phone = payload.phone_number ?? "";
      const password = payload.password ?? "";
      const passwordConfirmation = payload.password_confirmation ?? "";

      if (!firstName) {
        fieldErrors.first_name = [{ message: "نام الزامی است.", code: "required" }];
      }
      if (!lastName) {
        fieldErrors.last_name = [{ message: "نام خانوادگی الزامی است.", code: "required" }];
      }
      if (!email || !EMAIL_REGEX.test(email)) {
        fieldErrors.email = [{ message: "ایمیل معتبر وارد کنید.", code: "invalid" }];
      }
      if (!PHONE_REGEX.test(phone)) {
        fieldErrors.phone_number = [
          { message: "شماره موبایل باید دقیقاً ۱۱ رقم انگلیسی باشد.", code: "invalid" },
        ];
      }
      if (password.length < 8) {
        fieldErrors.password = [
          { message: "گذرواژه باید حداقل ۸ کاراکتر باشد.", code: "min_length" },
        ];
      }
      if (password !== passwordConfirmation) {
        fieldErrors.password_confirmation = [
          { message: "تکرار گذرواژه با گذرواژه مطابقت ندارد.", code: "password_mismatch" },
        ];
      }

      if (Object.keys(fieldErrors).length > 0) {
        return jsonResponse(fieldInvalidEnvelope(fieldErrors), 400);
      }

      const duplicateEmail = state.users.some((u) => u.email === email);
      const duplicatePhone = state.users.some((u) => u.phone_number === phone);
      if (duplicateEmail || duplicatePhone) {
        const conflictErrors: Record<string, FieldErrorItem[]> = {};
        if (duplicateEmail) {
          conflictErrors.email = [
            { message: "کاربری با این ایمیل قبلاً ثبت‌نام کرده است.", code: "unique" },
          ];
        }
        if (duplicatePhone) {
          conflictErrors.phone_number = [
            { message: "کاربری با این شماره موبایل قبلاً ثبت‌نام کرده است.", code: "unique" },
          ];
        }
        return jsonResponse<ErrorEnvelope>(
          {
            data: null,
            error: {
              code: "CONCURRENT_CONFLICT",
              message: "این ایمیل یا شماره موبایل قبلاً ثبت شده است.",
            },
            field_errors: conflictErrors,
          },
          409,
        );
      }

      const created: MockUserRecord = {
        id: state.nextId++,
        first_name: firstName,
        last_name: lastName,
        email,
        phone_number: phone,
        date_joined: "2026-12-06T10:30:00+03:30",
        password,
      };
      state.users.push(created);

      // DEC-02: No auto-login after registration
      return jsonResponse(successEnvelope(toSafeUser(created)), 201);
    }

    // OP-ACC-03: POST /api/v1/auth/login/
    if (pathname === ACCOUNTS_ENDPOINTS.OP_ACC_03.path && method === "POST") {
      const payload = parseJsonBody<Partial<LoginRequest>>(init);
      if (!payload) {
        return jsonResponse(fieldInvalidEnvelope({}, "بدنه درخواست نامعتبر است."), 400);
      }

      const identifier = payload.identifier?.trim() ?? "";
      const password = payload.password ?? "";
      const fieldErrors: Record<string, FieldErrorItem[]> = {};
      if (!identifier) {
        fieldErrors.identifier = [{ message: "ایمیل یا شماره موبایل الزامی است.", code: "required" }];
      }
      if (!password) {
        fieldErrors.password = [{ message: "گذرواژه الزامی است.", code: "required" }];
      }
      if (Object.keys(fieldErrors).length > 0) {
        return jsonResponse(fieldInvalidEnvelope(fieldErrors), 400);
      }

      const normalizedIdentifier = identifier.toLowerCase();
      const matched = state.users.find(
        (u) =>
          (u.email === normalizedIdentifier || u.phone_number === identifier) &&
          u.password === password,
      );

      if (!matched) {
        return jsonResponse(MOCK_ERROR_AUTH_INVALID, 401);
      }

      state.currentUserId = matched.id;
      state.csrfToken = `${MOCK_CSRF_TOKEN}-rotated`;
      return jsonResponse(successEnvelope(toSafeUser(matched)), 200);
    }

    // OP-ACC-04: POST /api/v1/auth/logout/
    if (pathname === ACCOUNTS_ENDPOINTS.OP_ACC_04.path && method === "POST") {
      if (state.currentUserId === null) {
        return jsonResponse(MOCK_ERROR_AUTH_REQUIRED, 401);
      }
      state.currentUserId = null;
      return jsonResponse(MOCK_LOGOUT_SUCCESS, 200);
    }

    // OP-ACC-06: PATCH /api/v1/auth/me/
    if (pathname === ACCOUNTS_ENDPOINTS.OP_ACC_06.path && method === "PATCH") {
      const currentUser = state.users.find((u) => u.id === state.currentUserId) ?? null;
      if (!currentUser) {
        return jsonResponse(MOCK_ERROR_AUTH_REQUIRED, 401);
      }

      const payload = parseJsonBody<Partial<ProfileUpdateRequest>>(init);
      if (!payload) {
        return jsonResponse(fieldInvalidEnvelope({}, "بدنه درخواست نامعتبر است."), 400);
      }

      const firstName = payload.first_name?.trim() ?? "";
      const lastName = payload.last_name?.trim() ?? "";
      const fieldErrors: Record<string, FieldErrorItem[]> = {};
      if (!firstName) {
        fieldErrors.first_name = [{ message: "نام نمی‌تواند خالی باشد.", code: "required" }];
      }
      if (!lastName) {
        fieldErrors.last_name = [
          { message: "نام خانوادگی نمی‌تواند خالی باشد.", code: "required" },
        ];
      }
      if (Object.keys(fieldErrors).length > 0) {
        return jsonResponse(fieldInvalidEnvelope(fieldErrors), 400);
      }

      currentUser.first_name = firstName;
      currentUser.last_name = lastName;
      return jsonResponse(successEnvelope(toSafeUser(currentUser)), 200);
    }

    // OP-ACC-07: POST /api/v1/auth/password/change/
    if (pathname === ACCOUNTS_ENDPOINTS.OP_ACC_07.path && method === "POST") {
      const currentUser = state.users.find((u) => u.id === state.currentUserId) ?? null;
      if (!currentUser) {
        return jsonResponse(MOCK_ERROR_AUTH_REQUIRED, 401);
      }

      const payload = parseJsonBody<Partial<PasswordChangeRequest>>(init);
      if (!payload) {
        return jsonResponse(fieldInvalidEnvelope({}, "بدنه درخواست نامعتبر است."), 400);
      }

      const currentPassword = payload.current_password ?? "";
      const newPassword = payload.new_password ?? "";
      const newPasswordConfirmation = payload.new_password_confirmation ?? "";
      const fieldErrors: Record<string, FieldErrorItem[]> = {};

      if (!currentPassword || currentPassword !== currentUser.password) {
        fieldErrors.current_password = [
          { message: "گذرواژه فعلی نادرست است.", code: "invalid_password" },
        ];
      }
      if (newPassword.length < 8) {
        fieldErrors.new_password = [
          { message: "گذرواژه جدید باید حداقل ۸ کاراکتر باشد.", code: "min_length" },
        ];
      }
      if (newPassword !== newPasswordConfirmation) {
        fieldErrors.new_password_confirmation = [
          { message: "تکرار گذرواژه جدید مطابقت ندارد.", code: "password_mismatch" },
        ];
      }
      if (Object.keys(fieldErrors).length > 0) {
        return jsonResponse(fieldInvalidEnvelope(fieldErrors), 400);
      }

      currentUser.password = newPassword;
      return jsonResponse(MOCK_PASSWORD_CHANGE_SUCCESS, 200);
    }

    return jsonResponse<ErrorEnvelope>(
      {
        data: null,
        error: { code: "RESOURCE_NOT_FOUND", message: "مسیر درخواستی یافت نشد." },
        field_errors: {},
      },
      404,
    );
  };
}
