import {
  useCallback,
  useEffect,
  useMemo,
  useState,
  type ReactNode,
} from "react";
import {
  configureAuth,
  loginAccount,
  logoutAccount,
  refreshAuthSession,
  registerAccount,
  updateProfile,
  type AuthUser,
  type LoginPayload,
  type RegistrationPayload,
} from "../lib/api";
import { AuthContext, type AuthStatus } from "./auth-context";

export function AuthProvider({ children }: { children: ReactNode }) {
  const [status, setStatus] = useState<AuthStatus>("loading");
  const [user, setUser] = useState<AuthUser | null>(null);
  const [access, setAccess] = useState<{
    token: string;
    expiresIn: number;
  } | null>(null);

  const acceptSession = useCallback(
    (result: { access_token: string; expires_in: number; user: AuthUser }) => {
      configureAuth(result.access_token);
      setAccess({ token: result.access_token, expiresIn: result.expires_in });
      setUser(result.user);
      setStatus("authenticated");
    },
    [],
  );

  const clearSession = useCallback(() => {
    configureAuth(null);
    setAccess(null);
    setUser(null);
    setStatus("unauthenticated");
  }, []);

  useEffect(() => {
    let mounted = true;
    configureAuth(null, {
      onRefresh: (result) => mounted && acceptSession(result),
      onExpire: () => mounted && clearSession(),
    });
    refreshAuthSession()
      .then((result) => mounted && acceptSession(result))
      .catch(() => mounted && clearSession());
    return () => {
      mounted = false;
    };
  }, [acceptSession, clearSession]);

  useEffect(() => {
    if (!access || status !== "authenticated") return;
    const refreshIn = Math.max(1000, (access.expiresIn - 60) * 1000);
    const timeout = window.setTimeout(() => {
      refreshAuthSession().then(acceptSession).catch(clearSession);
    }, refreshIn);
    return () => window.clearTimeout(timeout);
  }, [access, status, acceptSession, clearSession]);

  const login = useCallback(
    async (payload: LoginPayload) => acceptSession(await loginAccount(payload)),
    [acceptSession],
  );
  const register = useCallback(
    (payload: RegistrationPayload) => registerAccount(payload),
    [],
  );
  const logout = useCallback(async () => {
    try {
      await logoutAccount();
    } finally {
      clearSession();
    }
  }, [clearSession]);
  const saveProfile = useCallback(
    async (fullName: string) => setUser(await updateProfile(fullName)),
    [],
  );

  const value = useMemo(
    () => ({ status, user, login, register, logout, saveProfile }),
    [status, user, login, register, logout, saveProfile],
  );
  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
}
