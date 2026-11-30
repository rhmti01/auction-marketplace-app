/**
 * Minimal Native Fetch API transport foundation (ADR-001).
 *
 * Intentionally avoids inventing base URLs, API paths, CSRF headers,
 * credentials policy, or JSON envelope schemas until P2-06 closes the
 * blocking Layer 2 decisions (DEC-14, DEC-28, DEC-31, DEC-32, DEC-33).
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

  const response = await globalThis.fetch(input, {
    ...init,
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
