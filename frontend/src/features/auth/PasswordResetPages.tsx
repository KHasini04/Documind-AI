import { useEffect, useState, type FormEvent, type ReactNode } from "react";
import axios from "axios";
import { Eye, EyeOff, LockKeyhole, Mail } from "lucide-react";
import { Link, useLocation, useNavigate } from "react-router";
import { Brand } from "../../components/Brand";
import { requestPasswordReset, resetPassword } from "../../lib/api";

function failure(error: unknown): string {
  // Only allow known messages. Never render provider responses or request data.
  if (axios.isAxiosError(error)) {
    if (error.response?.status === 429)
      return "Too many requests. Please try again later.";
    if (error.response?.status === 503)
      return "Password recovery is temporarily unavailable. Please try again later.";
  }
  return "We could not complete that request. Check your connection and try again.";
}

function RecoveryCard({
  title,
  children,
}: {
  title: string;
  children: ReactNode;
}) {
  return (
    <main className="auth-page">
      <section className="auth-card">
        <div className="auth-brand">
          <Brand compact />
        </div>
        <p className="page-eyebrow">SECURE ACCOUNT RECOVERY</p>
        <h1>{title}</h1>
        {children}
        <p className="auth-switch">
          <a href="/login">Back to Login</a>
        </p>
      </section>
    </main>
  );
}

export function ForgotPasswordPage() {
  const [email, setEmail] = useState("");
  const [busy, setBusy] = useState(false);
  const [submitted, setSubmitted] = useState(false);
  const [error, setError] = useState("");
  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (busy) return;
    setBusy(true);
    setError("");
    try {
      await requestPasswordReset(email.trim());
      setSubmitted(true);
    } catch (error) {
      setError(failure(error));
    } finally {
      setBusy(false);
    }
  }
  return (
    <RecoveryCard title="Forgot your password?">
      <p className="auth-description">
        Enter your registered email to request a secure reset link.
      </p>
      {submitted ? (
        <div className="auth-success" role="status">
          Request accepted. If an active account matches, a reset email will be
          queued. Delivery may take a few minutes; this is not a delivery
          confirmation. Check your spam folder, or try again later if no email
          arrives.
        </div>
      ) : (
        <form className="auth-form" onSubmit={submit} aria-busy={busy}>
          {error && (
            <div className="auth-error" role="alert">
              {error}
            </div>
          )}
          <label htmlFor="recovery-email">Email address</label>
          <span className="auth-input-wrap">
            <Mail size={18} aria-hidden="true" />
            <input
              id="recovery-email"
              type="email"
              autoComplete="email"
              maxLength={320}
              required
              value={email}
              onChange={(event) => setEmail(event.target.value)}
            />
          </span>
          <button
            className="button button--primary auth-submit"
            disabled={busy}
            type="submit"
          >
            {busy ? "Requesting link…" : "Send reset link"}
          </button>
        </form>
      )}
    </RecoveryCard>
  );
}

export function ResetPasswordPage() {
  const location = useLocation();
  const navigate = useNavigate();
  const [token, setToken] = useState(
    () => new URLSearchParams(location.hash.slice(1)).get("token") ?? "",
  );
  const [password, setPassword] = useState("");
  const [confirmation, setConfirmation] = useState("");
  const [shown, setShown] = useState(false);
  const [confirmShown, setConfirmShown] = useState(false);
  const [busy, setBusy] = useState(false);
  const [success, setSuccess] = useState(false);
  const [invalid, setInvalid] = useState(!/^[A-Za-z0-9_-]{43}$/.test(token));
  const [error, setError] = useState("");
  useEffect(() => {
    // Keep the token only in component memory; remove it from the current history entry.
    if (location.hash || location.search)
      navigate(location.pathname, { replace: true });
  }, [location.hash, location.search, location.pathname, navigate]);
  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (busy || invalid) return;
    setError("");
    if (password !== confirmation) {
      setError("Passwords do not match.");
      return;
    }
    if ([...password].length < 12 || [...password].length > 128) {
      setError("Use 12–128 characters for your password.");
      return;
    }
    setBusy(true);
    try {
      await resetPassword(token, password);
      setSuccess(true);
      setToken("");
      setPassword("");
      setConfirmation("");
    } catch (error) {
      if (axios.isAxiosError(error) && error.response?.status === 400) {
        setInvalid(true);
        setToken("");
        setPassword("");
        setConfirmation("");
      } else setError(failure(error));
    } finally {
      setBusy(false);
    }
  }
  return (
    <RecoveryCard title="Reset your password">
      {success ? (
        <div className="auth-success" role="status">
          Your password has been reset. Sign in with your new password. Previous
          sessions have been signed out.
        </div>
      ) : invalid ? (
        <div className="auth-error" role="alert">
          This reset link is invalid, expired, or already used.{" "}
          <Link to="/forgot-password">Request a new link</Link>.
        </div>
      ) : (
        <form className="auth-form" onSubmit={submit} aria-busy={busy}>
          <p className="auth-description">
            Use 12–128 characters. A longer passphrase is easier to remember.
          </p>
          {error && (
            <div className="auth-error" role="alert">
              {error}
            </div>
          )}
          <label htmlFor="new-password">New password</label>
          <span className="auth-input-wrap">
            <LockKeyhole size={18} aria-hidden="true" />
            <input
              id="new-password"
              type={shown ? "text" : "password"}
              autoComplete="new-password"
              required
              value={password}
              onChange={(e) => setPassword(e.target.value)}
            />
            <button
              type="button"
              className="auth-password-toggle"
              aria-label={shown ? "Hide new password" : "Show new password"}
              aria-pressed={shown}
              onClick={() => setShown(!shown)}
            >
              {shown ? <EyeOff size={18} /> : <Eye size={18} />}
            </button>
          </span>
          <label htmlFor="confirm-password">Confirm password</label>
          <span className="auth-input-wrap">
            <LockKeyhole size={18} aria-hidden="true" />
            <input
              id="confirm-password"
              type={confirmShown ? "text" : "password"}
              autoComplete="new-password"
              required
              value={confirmation}
              onChange={(e) => setConfirmation(e.target.value)}
            />
            <button
              type="button"
              className="auth-password-toggle"
              aria-label={
                confirmShown ? "Hide confirmation" : "Show confirmation"
              }
              aria-pressed={confirmShown}
              onClick={() => setConfirmShown(!confirmShown)}
            >
              {confirmShown ? <EyeOff size={18} /> : <Eye size={18} />}
            </button>
          </span>
          <button
            type="submit"
            className="button button--primary auth-submit"
            disabled={busy}
          >
            {busy ? "Resetting password…" : "Reset password"}
          </button>
        </form>
      )}
    </RecoveryCard>
  );
}
