import { requestJson } from "@/lib/http";
import { ACCOUNTS_ENDPOINTS, type LogoutData, type SuccessEnvelope } from "@/mocks/contracts";

/**
 * اجرای عملیات خروج در سرور (OP-ACC-04: POST /api/v1/auth/logout/ + X-CSRFToken).
 */
export async function logoutSession(): Promise<LogoutData> {
  const response = await requestJson<SuccessEnvelope<LogoutData>>(
    ACCOUNTS_ENDPOINTS.OP_ACC_04.path,
    {
      method: ACCOUNTS_ENDPOINTS.OP_ACC_04.method,
    },
  );
  return response.data;
}
