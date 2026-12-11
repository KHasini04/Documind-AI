import { useEffect, useState } from "react";
import {
  Bell,
  Check,
  Globe2,
  Laptop2,
  Moon,
  Sun,
  UserRound,
} from "lucide-react";
import { motion } from "motion/react";
import { PageHeading } from "../../components/Primitives";
import { useAuth } from "../../auth/useAuth";

const sections = ["Profile", "Preferences", "Appearance", "Notifications"];
export function SettingsPage() {
  const { user, saveProfile } = useAuth();
  const [fullName, setFullName] = useState(user?.full_name ?? "");
  const [language, setLanguage] = useState("English");
  const [theme, setTheme] = useState("Light");
  const [saved, setSaved] = useState(false);
  const [saving, setSaving] = useState(false);
  const [saveError, setSaveError] = useState("");
  useEffect(
    () => setFullName(user?.full_name ?? ""),
    [user?.id, user?.full_name],
  );
  const [notifications, setNotifications] = useState({
    deadlines: true,
    documents: true,
  });
  return (
    <div>
      <PageHeading
        eyebrow="Make it yours"
        title="Settings"
        description="A few details to make your workspace feel right."
        action={
          <button
            className="button button--primary"
            disabled={saving}
            onClick={async () => {
              setSaving(true);
              setSaveError("");
              try {
                await saveProfile(fullName.trim());
                setSaved(true);
                window.setTimeout(() => setSaved(false), 2200);
              } catch {
                setSaveError(
                  "Your profile could not be saved. Please try again.",
                );
              } finally {
                setSaving(false);
              }
            }}
          >
            {saving ? (
              "Saving…"
            ) : saved ? (
              <>
                <Check size={16} /> Profile saved
              </>
            ) : (
              "Save profile"
            )}
          </button>
        }
      />
      <div className="settings-layout">
        <nav className="settings-nav" aria-label="Settings sections">
          {sections.map((item, index) => (
            <a
              href={`#settings-${index}`}
              className={index === 0 ? "settings-nav-active" : ""}
              key={item}
            >
              {item}
            </a>
          ))}
        </nav>
        <div className="settings-sections">
          <motion.section
            className="settings-card"
            id="settings-0"
            initial={{ opacity: 0, y: 8 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.25 }}
          >
            <div className="settings-section-heading">
              <span className="settings-section-icon">
                <UserRound size={17} />
              </span>
              <div>
                <h2>Profile information</h2>
                <p>Your name and workspace identity.</p>
              </div>
            </div>
            <div className="profile-preview">
              <span className="avatar avatar--large">HK</span>
              <div>
                <strong>{user?.full_name}</strong>
                <span>{user?.email}</span>
              </div>
              <button className="button button--secondary button--compact">
                Change photo
              </button>
            </div>
            <div className="form-grid">
              <label>
                Full name
                <input
                  value={fullName}
                  onChange={(event) => setFullName(event.target.value)}
                  maxLength={120}
                  required
                />
              </label>
              <label>
                Email address
                <input value={user?.email ?? ""} readOnly />
              </label>
            </div>
            <p className="preview-helper">
              Your name is saved to your account. Email changes are not
              available yet.
            </p>
            {saveError && (
              <p className="auth-error" role="alert">
                {saveError}
              </p>
            )}
          </motion.section>
          <motion.section
            className="settings-card"
            id="settings-1"
            initial={{ opacity: 0, y: 8 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.25, delay: 0.04 }}
          >
            <div className="settings-section-heading">
              <span className="settings-section-icon">
                <Globe2 size={17} />
              </span>
              <div>
                <h2>Language & region</h2>
                <p>Choose how dates and responses are displayed.</p>
              </div>
            </div>
            <div className="form-grid">
              <label>
                Interface language
                <select
                  value={language}
                  onChange={(e) => setLanguage(e.target.value)}
                >
                  <option>English</option>
                  <option>తెలుగు (Telugu)</option>
                  <option>हिन्दी (Hindi)</option>
                </select>
              </label>
              <label>
                Timezone
                <select defaultValue="Asia/Kolkata">
                  <option value="Asia/Kolkata">
                    India Standard Time (IST)
                  </option>
                  <option>UTC</option>
                  <option>Eastern Time</option>
                </select>
              </label>
            </div>
          </motion.section>
          <motion.section
            className="settings-card"
            id="settings-2"
            initial={{ opacity: 0, y: 8 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.25, delay: 0.08 }}
          >
            <div className="settings-section-heading">
              <span className="settings-section-icon">
                <Laptop2 size={17} />
              </span>
              <div>
                <h2>Appearance</h2>
                <p>Keep things comfortable for your eyes.</p>
              </div>
            </div>
            <div className="theme-options">
              {[
                { name: "Light", icon: Sun },
                { name: "Dark", icon: Moon },
                { name: "System", icon: Laptop2 },
              ].map(({ name, icon: Icon }) => (
                <button
                  key={name}
                  onClick={() => setTheme(name)}
                  className={`theme-option${theme === name ? " theme-option--selected" : ""}`}
                  aria-pressed={theme === name}
                >
                  <span className="theme-swatch">
                    <Icon size={16} />
                  </span>
                  <strong>{name}</strong>
                  {theme === name && <Check size={14} />}
                </button>
              ))}
            </div>
            <p className="preview-helper">
              Appearance selection is preview-only in this phase.
            </p>
          </motion.section>
          <motion.section
            className="settings-card"
            id="settings-3"
            initial={{ opacity: 0, y: 8 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.25, delay: 0.12 }}
          >
            <div className="settings-section-heading">
              <span className="settings-section-icon">
                <Bell size={17} />
              </span>
              <div>
                <h2>Notifications</h2>
                <p>Choose the updates you’d like to see.</p>
              </div>
            </div>
            <div className="preference-row">
              <div>
                <strong>Deadline reminders</strong>
                <span>Important dates found in your documents.</span>
              </div>
              <button
                className={`toggle-switch${notifications.deadlines ? " is-on" : ""}`}
                aria-label="Deadline reminders"
                aria-pressed={notifications.deadlines}
                onClick={() =>
                  setNotifications((state) => ({
                    ...state,
                    deadlines: !state.deadlines,
                  }))
                }
              >
                <i />
              </button>
            </div>
            <div className="preference-row">
              <div>
                <strong>Document activity</strong>
                <span>When a document finishes processing.</span>
              </div>
              <button
                className={`toggle-switch${notifications.documents ? " is-on" : ""}`}
                aria-label="Document activity"
                aria-pressed={notifications.documents}
                onClick={() =>
                  setNotifications((state) => ({
                    ...state,
                    documents: !state.documents,
                  }))
                }
              >
                <i />
              </button>
            </div>
          </motion.section>
        </div>
      </div>
    </div>
  );
}
