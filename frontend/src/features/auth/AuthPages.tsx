import { useState, type FormEvent } from "react";
import axios from "axios";
import { Eye, EyeOff, LockKeyhole, Mail, UserRound } from "lucide-react";
import { Link, Navigate, useLocation, useNavigate } from "react-router";
import { useAuth } from "../../auth/useAuth";
import { Brand } from "../../components/Brand";

function errorMessage(error: unknown) {
  if (axios.isAxiosError(error)) {
    const detail = error.response?.data?.detail;
    if (typeof detail === "string") return detail;
    if (Array.isArray(detail)) return "Please check the details and try again.";
  }
  return "We couldnâ€™t complete that request. Check your connection and try again.";
}

function AuthLoading() {
  return (
    <main className="auth-page" aria-busy="true" aria-live="polite">
      <div className="auth-card auth-loading">
        Restoring your secure sessionâ€¦
      </div>
    </main>
  );
}

export function LoginPage() {
  const { status, login } = useAuth();
  const location = useLocation();
  const navigate = useNavigate();
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [showPassword, setShowPassword] = useState(false);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");
  const registrationComplete = Boolean(
    (location.state as { registered?: boolean } | null)?.registered,
  );

  if (status === "loading") return <AuthLoading />;
  if (status === "authenticated") return <Navigate to="/app" replace />;

  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setError("");
    setBusy(true);
    try {
      await login({ email: email.trim(), password });
      const from = (location.state as { from?: { pathname?: string } } | null)
        ?.from;
      navigate(from?.pathname ?? "/app", { replace: true });
    } catch (requestError) {
      setError(errorMessage(requestError));
    } finally {
      setBusy(false);
    }
  }

  return (
    <main className="auth-page">
      <section className="auth-card">
        <div className="auth-brand">
          <Brand compact />
        </div>
        <p className="page-eyebrow">WELCOME BACK</p>
        <h1>Sign in to your workspace</h1>
        <p className="auth-description">
          Your documents and answers are right where you left them.
        </p>
        {registrationComplete && (
          <div className="auth-success" role="status">
            Your account is ready. Sign in to continue.
          </div>
        )}
        {error && (
          <div className="auth-error" role="alert">
            {error}
          </div>
        )}
        <form className="auth-form" onSubmit={submit}>
          <label htmlFor="login-email">Email address</label>
          <span className="auth-input-wrap">
            <Mail size={18} />
            <input
              id="login-email"
              type="email"
              autoComplete="email"
              required
              maxLength={320}
              value={email}
              onChange={(event) => setEmail(event.target.value)}
            />
          </span>
          <label htmlFor="login-password">Password</label>
          <span className="auth-input-wrap">
            <LockKeyhole size={18} />
            <input
              id="login-password"
              type={showPassword ? "text" : "password"}
              autoComplete="current-password"
              required
              maxLength={128}
              value={password}
              onChange={(event) => setPassword(event.target.value)}
            />
            <button
              type="button"
              className="auth-password-toggle"
              onClick={() => setShowPassword((shown) => !shown)}
              aria-label={showPassword ? "Hide password" : "Show password"}
            >
              {showPassword ? <EyeOff size={18} /> : <Eye size={18} />}
            </button>
          </span>
          <button
            className="button button--primary auth-submit"
            type="submit"
            disabled={busy}
          >
            {busy ? "Signing inâ€¦" : "Sign in"}
          </button>
        </form>
        <p className="auth-switch">
          <Link to="/forgot-password">Forgot Password?</Link>
        </p>
        <p className="auth-switch">
          New to DocuMind? <Link to="/register">Create an account</Link>
        </p>
      </section>
    </main>
  );
}

export function RegisterPage() {
  const { status, register } = useAuth();
  const navigate = useNavigate();
  const [fullName, setFullName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [confirmPassword, setConfirmPassword] = useState("");
  const [showPassword, setShowPassword] = useState(false);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");

  if (status === "loading") return <AuthLoading />;
  if (status === "authenticated") return <Navigate to="/app" replace />;

  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setError("");
    if (password !== confirmPassword) {
      setError("Passwords do not match.");
      return;
    }
    if (password.length < 12) {
      setError("Use at least 12 characters for your password.");
      return;
    }
    setBusy(true);
    try {
      await register({
        full_name: fullName.trim(),
        email: email.trim(),
        password,
      });
      navigate("/login", { replace: true, state: { registered: true } });
    } catch (requestError) {
      setError(errorMessage(requestError));
    } finally {
      setBusy(false);
    }
  }

  return (
    <main className="auth-page">
      <section className="auth-card">
        <div className="auth-brand">
          <Brand compact />
        </div>
        <p className="page-eyebrow">YOUR DOCUMENTS, IN CONTEXT</p>
        <h1>Create your account</h1>
        <p className="auth-description">
          One secure workspace for the information that matters.
        </p>
        {error && (
          <div className="auth-error" role="alert">
            {error}
          </div>
        )}
        <form className="auth-form" onSubmit={submit}>
          <label htmlFor="register-name">Full name</label>
          <span className="auth-input-wrap">
            <UserRound size={18} />
            <input
              id="register-name"
              autoComplete="name"
              required
              minLength={1}
              maxLength={120}
              value={fullName}
              onChange={(event) => setFullName(event.target.value)}
            />
          </span>
          <label htmlFor="register-email">Email address</label>
          <span className="auth-input-wrap">
            <Mail size={18} />
            <input
              id="register-email"
              type="email"
              autoComplete="email"
              required
              maxLength={320}
              value={email}
              onChange={(event) => setEmail(event.target.value)}
            />
          </span>
          <label htmlFor="register-password">Password</label>
          <span className="auth-input-wrap">
            <LockKeyhole size={18} />
            <input
              id="register-password"
              type={showPassword ? "text" : "password"}
              autoComplete="new-password"
              required
              minLength={12}
              maxLength={128}
              value={password}
              onChange={(event) => setPassword(event.target.value)}
            />
            <button
              type="button"
              className="auth-password-toggle"
              onClick={() => setShowPassword((shown) => !shown)}
              aria-label={showPassword ? "Hide password" : "Show password"}
            >
              {showPassword ? <EyeOff size={18} /> : <Eye size={18} />}
            </button>
          </span>
          <label htmlFor="register-confirm-password">Confirm password</label>
          <span className="auth-input-wrap">
            <LockKeyhole size={18} />
            <input
              id="register-confirm-password"
              type={showPassword ? "text" : "password"}
              autoComplete="new-password"
              required
              minLength={12}
              maxLength={128}
              value={confirmPassword}
              onChange={(event) => setConfirmPassword(event.target.value)}
            />
          </span>
          <p className="auth-password-hint">
            Use 12 or more characters. A longer passphrase is easier to
            remember.
          </p>
          <button
            className="button button--primary auth-submit"
            type="submit"
            disabled={busy}
          >
            {busy ? "Creating accountâ€¦" : "Create account"}
          </button>
        </form>
        <p className="auth-switch">
          Already have an account? <Link to="/login">Sign in</Link>
        </p>
      </section>
    </main>
  );
}
