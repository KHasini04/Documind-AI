import { createContext } from "react";
import type { AuthUser, LoginPayload, RegistrationPayload } from "../lib/api";

export type AuthStatus = "loading" | "authenticated" | "unauthenticated";
export interface AuthContextValue {
  status: AuthStatus;
  user: AuthUser | null;
  login: (payload: LoginPayload) => Promise<void>;
  register: (payload: RegistrationPayload) => Promise<AuthUser>;
  logout: () => Promise<void>;
  saveProfile: (fullName: string) => Promise<void>;
}

export const AuthContext = createContext<AuthContextValue | null>(null);
