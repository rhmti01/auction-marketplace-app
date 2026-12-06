/**
 * آداپتور ارتباطی Native Fetch مطابق ADR-001 و DEC-33.
 * پشتیبانی از کوکی نشست (`credentials: "include"`)، هدر `X-CSRFToken`
 * و اطلاع‌رسانی خطای `401 AUTH_REQUIRED` بدون بازپخش خودکار عملیات مسدودشده.
 */
export class HttpTransportError extends Error {
  readonly status: number;
  readonly statusText: string;
  readonly body: unknown;

  constructor(status: number, statusText: string, body: unknown) {
    super(`HTTP request failed with status ${status}${statusText ? ` (${statusText})` : ""}`);
    this.name = "HttpTransportError";
    this.status = status;
    this.statusText = statusText;
    this.body = body;
  }
}

export interface HttpJsonRequestInit extends Omit<RequestInit, "headers"> {
  headers?: HeadersInit;
}

const UNSAFE_METHODS = new Set(["POST", "PUT", "PATCH", "DELETE"]);

type AuthRequiredListener = () => void;
const authRequiredListeners = new Set<AuthRequiredListener>();

export function subscribeAuthRequired(listener: AuthRequiredListener): () => void {
  authRequiredListeners.add(listener);
  return () => {
    authRequiredListeners.delete(listener);
  };
}

export function isAuthRequiredError(error: unknown): boolean {
  if (!(error instanceof HttpTransportError) || error.status !== 401) {
    return false;
  }
  if (typeof error.body === "object" && error.body !== null) {
    const candidate = error.body as { error?: { code?: unknown } };
    if (candidate.error?.code !== undefined) {
      return candidate.error.code === "AUTH_REQUIRED";
    }
  }
  return true;
}

export function getCookie(name: string): string | null {
  if (typeof document === "undefined" || !document.cookie) {
    return null;
  }
  const prefix = `${encodeURIComponent(name)}=`;
  const parts = document.cookie.split(";");
  for (const part of parts) {
    const trimmed = part.trim();
    if (trimmed.startsWith(prefix)) {
      return decodeURIComponent(trimmed.slice(prefix.length));
    }
  }
  return null;
}

/**
 * Executes a JSON request using the browser Native Fetch API.
 */
export async function requestJson<TResponse>(
  input: string | URL | Request,
  init: HttpJsonRequestInit = {},
): Promise<TResponse> {
  const headers = new Headers(init.headers);
  if (!headers.has("Accept")) {
    headers.set("Accept", "application/json");
  }

  const method = (init.method ?? "GET").toUpperCase();
  if (typeof init.body === "string" && !headers.has("Content-Type")) {
    headers.set("Content-Type", "application/json");
  }
  if (UNSAFE_METHODS.has(method) && !headers.has("X-CSRFToken")) {
    const csrfToken = getCookie("csrftoken");
    if (csrfToken) {
      headers.set("X-CSRFToken", csrfToken);
    }
  }

  const response = await globalThis.fetch(input, {
    ...init,
    credentials: init.credentials ?? "include",
    headers,
  });

  const text = await response.text();
  let parsedBody: unknown = null;
  if (text.length > 0) {
    try {
      parsedBody = JSON.parse(text) as unknown;
    } catch {
      parsedBody = text;
    }
  }

  if (!response.ok) {
    const error = new HttpTransportError(response.status, response.statusText, parsedBody);
    if (isAuthRequiredError(error)) {
      for (const listener of authRequiredListeners) {
        listener();
      }
    }
    throw error;
  }

  return parsedBody as TResponse;
}
