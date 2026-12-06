import { useCallback, useEffect, useMemo, useState, type ReactNode } from "react";

import { AuthContext, type AuthContextValue, type AuthStatus } from "@/app/auth-context";
import { requestJson, subscribeAuthRequired } from "@/lib/http";
import {
  ACCOUNTS_ENDPOINTS,
  type SafeUser,
  type SessionStatusData,
  type SuccessEnvelope,
} from "@/mocks/contracts";

export type AuthProviderProps = {
  children: ReactNode;
};

/**
 * مدیریت وضعیت احراز هویت کلاینت و بوت‌استرپ نشست با OP-ACC-01.
 */
export function AuthProvider({ children }: AuthProviderProps) {
  const [status, setStatus] = useState<AuthStatus>("loading");
  const [user, setUser] = useState<SafeUser | null>(null);

  const refreshSession = useCallback(async () => {
    try {
      const response = await requestJson<SuccessEnvelope<SessionStatusData>>(
        ACCOUNTS_ENDPOINTS.OP_ACC_01.path,
      );
      if (response.data.authenticated && response.data.user) {
        setUser(response.data.user);
        setStatus("authenticated");
      } else {
        setUser(null);
        setStatus("guest");
      }
    } catch {
      setUser(null);
      setStatus("guest");
    }
  }, []);

  const setAuthenticatedUser = useCallback((nextUser: SafeUser) => {
    setUser(nextUser);
    setStatus("authenticated");
  }, []);

  const clearSession = useCallback(() => {
    setUser(null);
    setStatus("guest");
  }, []);

  useEffect(() => {
    let active = true;
    async function bootstrapSession() {
      try {
        const response = await requestJson<SuccessEnvelope<SessionStatusData>>(
          ACCOUNTS_ENDPOINTS.OP_ACC_01.path,
        );
        if (!active) {
          return;
        }
        if (response.data.authenticated && response.data.user) {
          setUser(response.data.user);
          setStatus("authenticated");
        } else {
          setUser(null);
          setStatus("guest");
        }
      } catch {
        if (!active) {
          return;
        }
        setUser(null);
        setStatus("guest");
      }
    }
    void bootstrapSession();
    return () => {
      active = false;
    };
  }, []);

  useEffect(() => {
    return subscribeAuthRequired(() => {
      clearSession();
    });
  }, [clearSession]);

  const value = useMemo<AuthContextValue>(
    () => ({
      status,
      user,
      isAuthenticated: status === "authenticated",
      refreshSession,
      setAuthenticatedUser,
      clearSession,
    }),
    [status, user, refreshSession, setAuthenticatedUser, clearSession],
  );

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
}
