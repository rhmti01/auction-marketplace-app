import type {
  ErrorEnvelope,
  LogoutData,
  PasswordChangeData,
  SafeUser,
  SessionStatusData,
  SuccessEnvelope,
} from "./contracts";

export const MOCK_CSRF_TOKEN = "mock-csrftoken-sprint1";

export const MOCK_SAFE_USER: SafeUser = {
  id: 12,
  first_name: "سارا",
  last_name: "احمدی",
  email: "sara.ahmadi@example.com",
  phone_number: "09123456789",
  date_joined: "2026-12-06T10:15:00+03:30",
};

export const MOCK_SESSION_GUEST: SuccessEnvelope<SessionStatusData> = {
  data: {
    authenticated: false,
    user: null,
  },
  meta: null,
  error: null,
};

export const MOCK_SESSION_AUTHENTICATED: SuccessEnvelope<SessionStatusData> = {
  data: {
    authenticated: true,
    user: MOCK_SAFE_USER,
  },
  meta: null,
  error: null,
};

export const MOCK_SAFE_USER_SUCCESS: SuccessEnvelope<SafeUser> = {
  data: MOCK_SAFE_USER,
  meta: null,
  error: null,
};

export const MOCK_LOGOUT_SUCCESS: SuccessEnvelope<LogoutData> = {
  data: {
    logged_out: true,
  },
  meta: null,
  error: null,
};

export const MOCK_PASSWORD_CHANGE_SUCCESS: SuccessEnvelope<PasswordChangeData> = {
  data: {
    password_changed: true,
  },
  meta: null,
  error: null,
};

export const MOCK_ERROR_FIELD_INVALID: ErrorEnvelope = {
  data: null,
  error: {
    code: "FIELD_INVALID",
    message: "لطفاً خطاهای مشخص‌شده در فرم را برطرف کنید.",
  },
  field_errors: {
    phone_number: [
      {
        message: "شماره موبایل باید دقیقاً ۱۱ رقم انگلیسی باشد.",
        code: "invalid",
      },
    ],
  },
};

export const MOCK_ERROR_AUTH_REQUIRED: ErrorEnvelope = {
  data: null,
  error: {
    code: "AUTH_REQUIRED",
    message: "برای انجام این عملیات باید وارد حساب کاربری شوید.",
  },
  field_errors: {},
};

export const MOCK_ERROR_AUTH_INVALID: ErrorEnvelope = {
  data: null,
  error: {
    code: "AUTH_INVALID",
    message: "ایمیل/شماره موبایل یا گذرواژه نامعتبر است.",
  },
  field_errors: {},
};

export const MOCK_ERROR_PERMISSION_DENIED: ErrorEnvelope = {
  data: null,
  error: {
    code: "PERMISSION_DENIED",
    message: "اعتبارسنجی CSRF ناموفق بود یا دسترسی مجاز نیست.",
  },
  field_errors: {},
};

export const MOCK_ERROR_CONCURRENT_CONFLICT: ErrorEnvelope = {
  data: null,
  error: {
    code: "CONCURRENT_CONFLICT",
    message: "این ایمیل یا شماره موبایل قبلاً ثبت شده است.",
  },
  field_errors: {},
};

export const MOCK_ERROR_DATABASE_FAILURE: ErrorEnvelope = {
  data: null,
  error: {
    code: "DATABASE_FAILURE",
    message: "خطای غیرمنتظره‌ای در سرور رخ داد. لطفاً دوباره تلاش کنید.",
  },
  field_errors: {},
};
