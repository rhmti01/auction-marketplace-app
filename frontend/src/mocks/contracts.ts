/**
 * قراردادهای تایپ‌اسکریپت اسپرینت ۱ مطابق docs/contracts/openapi.yaml (OP-ACC-01..07).
 * منبع حقیقت HTTP همچنان docs/contracts/openapi.yaml است.
 */

export const ACCOUNTS_ENDPOINTS = {
  OP_ACC_01: { method: "GET", path: "/api/v1/auth/csrf/" },
  OP_ACC_02: { method: "POST", path: "/api/v1/auth/register/" },
  OP_ACC_03: { method: "POST", path: "/api/v1/auth/login/" },
  OP_ACC_04: { method: "POST", path: "/api/v1/auth/logout/" },
  OP_ACC_05: { method: "GET", path: "/api/v1/auth/me/" },
  OP_ACC_06: { method: "PATCH", path: "/api/v1/auth/me/" },
  OP_ACC_07: { method: "POST", path: "/api/v1/auth/password/change/" },
} as const;

export type SafeUser = {
  id: number;
  first_name: string;
  last_name: string;
  email: string;
  phone_number: string;
  date_joined: string;
};

export type RegisterRequest = {
  first_name: string;
  last_name: string;
  email: string;
  phone_number: string;
  password: string;
  password_confirmation: string;
};

export type LoginRequest = {
  identifier: string;
  password: string;
};

export type ProfileUpdateRequest = {
  first_name: string;
  last_name: string;
};

export type PasswordChangeRequest = {
  current_password: string;
  new_password: string;
  new_password_confirmation: string;
};

export type SessionStatusData = {
  authenticated: boolean;
  user: SafeUser | null;
};

export type LogoutData = {
  logged_out: true;
};

export type PasswordChangeData = {
  password_changed: true;
};

export type SuccessEnvelope<T> = {
  data: T;
  meta: null;
  error: null;
};

export type ErrorCode =
  | "AUTH_REQUIRED"
  | "AUTH_INVALID"
  | "PERMISSION_DENIED"
  | "RESOURCE_NOT_FOUND"
  | "FIELD_INVALID"
  | "CONCURRENT_CONFLICT"
  | "DATABASE_FAILURE";

export type FieldErrorItem = {
  message: string;
  code: string;
};

export type ErrorDetail = {
  code: ErrorCode;
  message: string;
};

export type ErrorEnvelope = {
  data: null;
  error: ErrorDetail;
  field_errors: Record<string, FieldErrorItem[]>;
};
