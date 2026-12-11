import {
  Navigate,
  Route,
  Routes,
  useLocation,
  useNavigate,
  BrowserRouter,
} from "react-router";
import { AnimatePresence, MotionConfig, motion } from "motion/react";
import { AppShell } from "../components/AppShell";
import { LandingPage } from "../features/landing/LandingPage";
import { AuthProvider } from "../auth/AuthContext";
import { useAuth } from "../auth/useAuth";
import { lazy, Suspense, useEffect, useMemo, useRef, useState } from "react";

const OverviewPage = lazy(() =>
  import("../features/overview/OverviewPage").then((module) => ({
    default: module.OverviewPage,
  })),
);
const DocumentsPage = lazy(() =>
  import("../features/documents/DocumentsPage").then((module) => ({
    default: module.DocumentsPage,
  })),
);
const ChatPage = lazy(() =>
  import("../features/chat/ChatPage").then((module) => ({
    default: module.ChatPage,
  })),
);
const RemindersPage = lazy(() =>
  import("../features/reminders/RemindersPage").then((module) => ({
    default: module.RemindersPage,
  })),
);
const ActivityPage = lazy(() =>
  import("../features/activity/ActivityPage").then((module) => ({
    default: module.ActivityPage,
  })),
);
const SettingsPage = lazy(() =>
  import("../features/settings/SettingsPage").then((module) => ({
    default: module.SettingsPage,
  })),
);
const LoginPage = lazy(() =>
  import("../features/auth/AuthPages").then((module) => ({
    default: module.LoginPage,
  })),
);
const RegisterPage = lazy(() =>
  import("../features/auth/AuthPages").then((module) => ({
    default: module.RegisterPage,
  })),
);

const ForgotPasswordPage = lazy(() =>
  import("../features/auth/PasswordResetPages").then((module) => ({
    default: module.ForgotPasswordPage,
  })),
);
const ResetPasswordPage = lazy(() =>
  import("../features/auth/PasswordResetPages").then((module) => ({
    default: module.ResetPasswordPage,
  })),
);

function RouteLoading() {
  return (
    <main className="route-loading" aria-busy="true" aria-live="polite">
      Loading pageâ€¦
    </main>
  );
}

function RoutesWithMotion() {
  const location = useLocation();
  const [apiStatus, setApiStatus] = useState<
    "checking" | "connected" | "unavailable"
  >("checking");
  useEffect(() => {
    const controller = new AbortController();
    fetch(`${import.meta.env.VITE_API_BASE_URL ?? "/api/v1"}/health`, {
      signal: controller.signal,
    })
      .then((response) => {
        if (!response.ok) throw new Error("API unavailable");
        setApiStatus("connected");
      })
      .catch(() => setApiStatus("unavailable"));
    return () => controller.abort();
  }, []);

  return (
    <AnimatePresence mode="wait" initial={false}>
      <motion.div
        key={location.pathname}
        className="route-frame"
        initial={{ opacity: 0, y: 8 }}
        animate={{ opacity: 1, y: 0 }}
        exit={{ opacity: 0, y: -4 }}
        transition={{ duration: 0.2, ease: [0.22, 1, 0.36, 1] }}
      >
        <Suspense fallback={<RouteLoading />}>
          <Routes location={location}>
            <Route path="/" element={<LandingPage />} />
            <Route path="/login" element={<LoginPage />} />
            <Route path="/register" element={<RegisterPage />} />
            <Route path="/forgot-password" element={<ForgotPasswordPage />} />
            <Route path="/reset-password" element={<ResetPasswordPage />} />
            <Route path="/app" element={<RequireAuth apiStatus={apiStatus} />}>
              <Route index element={<OverviewPage />} />
              <Route path="documents" element={<DocumentsPage />} />
              <Route path="chat" element={<ChatPage />} />
              <Route path="reminders" element={<RemindersPage />} />
              <Route path="activity" element={<ActivityPage />} />
              <Route path="settings" element={<SettingsPage />} />
            </Route>
            <Route path="*" element={<Navigate to="/" replace />} />
          </Routes>
        </Suspense>
      </motion.div>
    </AnimatePresence>
  );
}

function RequireAuth({
  apiStatus,
}: {
  apiStatus: "checking" | "connected" | "unavailable";
}) {
  const { status } = useAuth();
  const location = useLocation();
  const navigate = useNavigate();
  const redirectStarted = useRef(false);
  const redirectState = useMemo(() => ({ from: location }), [location]);

  useEffect(() => {
    if (status === "authenticated") {
      redirectStarted.current = false;
      return;
    }
    if (status === "unauthenticated" && !redirectStarted.current) {
      redirectStarted.current = true;
      navigate("/login", { replace: true, state: redirectState });
    }
  }, [navigate, redirectState, status]);

  if (status === "loading") {
    return (
      <main className="auth-page" aria-busy="true">
        Restoring your secure sessionâ€¦
      </main>
    );
  }
  if (status !== "authenticated") {
    return null;
  }
  return <AppShell apiStatus={apiStatus} />;
}

export function App() {
  return (
    <MotionConfig reducedMotion="user">
      <BrowserRouter>
        <AuthProvider>
          <RoutesWithMotion />
        </AuthProvider>
      </BrowserRouter>
    </MotionConfig>
  );
}
