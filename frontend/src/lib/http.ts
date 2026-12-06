/**
 * آداپتور ارتباطی Native Fetch مطابق ADR-001 و DEC-33.
 * پشتیبانی از کوکی نشست (`credentials: "include"`) و هدر `X-CSRFToken`.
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
    throw new HttpTransportError(response.status, response.statusText, parsedBody);
  }

  return parsedBody as TResponse;
}
