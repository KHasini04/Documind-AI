import { useCallback, useEffect, useMemo, useState } from "react";
import { NavLink, Outlet, useLocation, useNavigate } from "react-router";
import {
  Activity,
  Bell,
  ChevronDown,
  Clock3,
  Command,
  FileText,
  LayoutDashboard,
  LogOut,
  Menu,
  MessageSquareText,
  Search,
  Settings2,
  UserRound,
  X,
} from "lucide-react";
import { Brand } from "./Brand";
import { useAuth } from "../auth/useAuth";
import {
  listDocuments,
  listReminders,
  type DocumentRecord,
  type ScheduledReminderRecord,
} from "../lib/api";
import { groupUpcomingDeadlines } from "../lib/reminders";

const links = [
  { to: "/app", label: "Overview", icon: LayoutDashboard, end: true },
  { to: "/app/documents", label: "My Documents", icon: FileText },
  { to: "/app/chat", label: "AI Chat", icon: MessageSquareText },
  { to: "/app/reminders", label: "Reminders", icon: Clock3 },
  { to: "/app/activity", label: "Activity", icon: Activity },
];
const titles: Record<string, string> = {
  "/app": "Overview",
  "/app/documents": "My Documents",
  "/app/chat": "AI Chat",
  "/app/reminders": "Reminders",
  "/app/activity": "Activity",
  "/app/settings": "Settings",
};

export function AppShell({
  apiStatus,
}: {
  apiStatus: "checking" | "connected" | "unavailable";
}) {
  const [menuOpen, setMenuOpen] = useState(false);
  const [profileOpen, setProfileOpen] = useState(false);
  const [searchOpen, setSearchOpen] = useState(false);
  const [searchValue, setSearchValue] = useState("");
  const [documents, setDocuments] = useState<DocumentRecord[]>([]);
  const [reminders, setReminders] = useState<ScheduledReminderRecord[]>([]);
  const { user, logout } = useAuth();
  const location = useLocation();
  const navigate = useNavigate();

  const refreshShellSummary = useCallback(() => {
    if (!user) return;
    if (typeof listDocuments === "function") {
      void listDocuments()
        .then(setDocuments)
        .catch(() => {
          // Shell summary remains silent if request fails; pages show explicit alerts.
        });
    }
    if (typeof listReminders === "function") {
      void listReminders()
        .then((res) => setReminders(res.items))
        .catch(() => {
          // Silent in shell
        });
    }
  }, [user]);

  useEffect(() => {
    refreshShellSummary();
  }, [refreshShellSummary, location.pathname]);

  const upcomingCount = useMemo(
    () => groupUpcomingDeadlines(reminders).length,
    [reminders],
  );

  const totalBytes = useMemo(
    () => documents.reduce((sum, doc) => sum + (doc.file_size_bytes || 0), 0),
    [documents],
  );
  const storageLabel =
    totalBytes < 1024 * 1024
      ? `${Math.max(0, Math.round(totalBytes / 1024))} KB`
      : `${(totalBytes / (1024 * 1024)).toFixed(1)} MB`;
  const storagePercent = Math.min(
    100,
    Math.round((totalBytes / (100 * 1024 * 1024)) * 100),
  );
  const title = titles[location.pathname] ?? "Workspace";
  const initials = user?.full_name
    .split(/\s+/)
    .filter(Boolean)
    .slice(0, 2)
    .map((part) => part[0]?.toUpperCase())
    .join("");
  const signOut = async () => {
    setProfileOpen(false);
    try {
      await logout();
    } catch {
      // Local credentials are cleared even if the server is unreachable.
    }
    navigate("/login", { replace: true });
  };
  return (
    <div className="workspace">
      {menuOpen && (
        <button
          className="sidebar-scrim"
          aria-label="Close navigation"
          onClick={() => setMenuOpen(false)}
        />
      )}
      <aside className={`sidebar${menuOpen ? " sidebar--open" : ""}`}>
        <div className="sidebar-top">
          <Brand compact to="/app" />
          <button
            className="icon-button sidebar-close"
            aria-label="Close navigation"
            onClick={() => setMenuOpen(false)}
          >
            <X size={18} />
          </button>
        </div>
        <button className="workspace-switcher">
          <span className="workspace-avatar">{initials}</span>
          <span className="workspace-copy">
            <strong>{user?.full_name}’s workspace</strong>
            <span>Personal workspace</span>
          </span>
          <ChevronDown size={15} />
        </button>
        <nav className="primary-nav" aria-label="Main navigation">
          <p className="nav-label">WORKSPACE</p>
          {links.map(({ to, label, icon: Icon, end }) => (
            <NavLink
              key={to}
              to={to}
              end={end}
              onClick={() => setMenuOpen(false)}
              className={({ isActive }) =>
                `nav-link${isActive ? " nav-link--active" : ""}`
              }
            >
              <Icon size={18} strokeWidth={1.8} />
              <span>{label}</span>
              {label === "Reminders" && upcomingCount > 0 && (
                <span className="nav-count">{upcomingCount}</span>
              )}
            </NavLink>
          ))}
          <p className="nav-label nav-label--lower">PREFERENCES</p>
          <NavLink
            to="/app/settings"
            onClick={() => setMenuOpen(false)}
            className={({ isActive }) =>
              `nav-link${isActive ? " nav-link--active" : ""}`
            }
          >
            <Settings2 size={18} strokeWidth={1.8} />
            <span>Settings</span>
          </NavLink>
        </nav>
        <div className="sidebar-bottom">
          <div className="storage-card">
            <div className="storage-head">
              <span>Workspace storage</span>
              <span>{documents.length} files</span>
            </div>
            <div className="storage-track">
              <span style={{ width: `${Math.max(totalBytes > 0 ? 4 : 0, storagePercent)}%` }} />
            </div>
            <p>{storageLabel} stored</p>
            <button
              type="button"
              className="text-button"
              onClick={() => {
                setMenuOpen(false);
                navigate("/app/documents");
              }}
            >
              Manage documents <span>↗</span>
            </button>
          </div>
          <div className="sidebar-user">
            <span className="avatar avatar--small">{initials}</span>
            <span className="sidebar-user-copy">
              <strong>{user?.full_name}</strong>
              <span>{user?.email}</span>
            </span>
            <button className="icon-button" aria-label="Profile options">
              <ChevronDown size={16} />
            </button>
          </div>
        </div>
      </aside>
      <div className="workspace-main">
        <header className="topbar">
          <div className="topbar-leading">
            <button
              className="icon-button mobile-menu"
              aria-label="Open navigation"
              onClick={() => setMenuOpen(true)}
            >
              <Menu size={20} />
            </button>
            <div className="breadcrumbs">
              <span>Workspace</span>
              <span className="breadcrumb-slash">/</span>
              <strong>{title}</strong>
            </div>
          </div>
          <div className="topbar-actions">
            <button
              className="search-trigger"
              onClick={() => setSearchOpen(true)}
            >
              <Search size={16} />
              <span>Search anything</span>
              <kbd>
                <Command size={11} /> K
              </kbd>
            </button>
            <span
              className={`api-pill api-pill--${apiStatus}`}
              title="Backend health check"
            >
              <i />
              {apiStatus === "connected"
                ? "System operational"
                : apiStatus === "checking"
                  ? "Connecting"
                  : "Preview mode"}
            </span>
            <button
              className="icon-button notification-button"
              aria-label="Notifications"
            >
              <Bell size={18} />
              <i />
            </button>
            <div className="profile-wrap">
              <button
                className="profile-button"
                onClick={() => setProfileOpen(!profileOpen)}
                aria-expanded={profileOpen}
                aria-label="Open profile menu"
              >
                <span className="avatar">{initials}</span>
                <ChevronDown size={14} />
              </button>
              {profileOpen && (
                <div className="profile-menu">
                  <div className="profile-menu-head">
                    <strong>{user?.full_name}</strong>
                    <span>{user?.email}</span>
                  </div>
                  <NavLink
                    to="/app/settings"
                    onClick={() => setProfileOpen(false)}
                  >
                    <UserRound size={15} /> Profile settings
                  </NavLink>
                  <button onClick={() => void signOut()}>
                    <LogOut size={15} /> Sign out
                  </button>
                </div>
              )}
            </div>
          </div>
        </header>
        <main className="page-content">
          <Outlet />
        </main>
        <footer className="demo-footer">
          <span>
            <i className="sample-spark">✳</i> DocuMind AI · Private Workspace
          </span>
          <span>
            DocuMind AI <i>•</i> {new Date().getFullYear()}
          </span>
        </footer>
      </div>
      {searchOpen && (
        <div
          className="modal-backdrop search-backdrop"
          role="presentation"
          onMouseDown={() => setSearchOpen(false)}
        >
          <div
            className="search-modal"
            role="dialog"
            aria-modal="true"
            aria-label="Search workspace"
            onMouseDown={(event) => event.stopPropagation()}
          >
            <label className="search-modal-input">
              <Search size={18} />
              <input
                autoFocus
                value={searchValue}
                onChange={(event) => setSearchValue(event.target.value)}
                placeholder="Search documents..."
              />
              <kbd>ESC</kbd>
            </label>
            <div className="search-modal-results">
              <p>{searchValue ? "DOCUMENTS" : "QUICK LINKS"}</p>
              {searchValue ? (
                documents
                  .filter((item) =>
                    item.original_filename
                      .toLowerCase()
                      .includes(searchValue.toLowerCase()),
                  )
                  .map((item) => (
                    <button
                      key={item.id}
                      onClick={() => {
                        setSearchOpen(false);
                        setSearchValue("");
                        navigate("/app/documents", {
                          state: { openDocumentId: item.id },
                        });
                      }}
                    >
                      <FileText size={16} />
                      <span>
                        <strong>{item.original_filename}</strong>
                        <small>
                          {item.file_extension.toUpperCase()}
                          {item.page_count != null
                            ? ` · ${item.page_count} ${item.page_count === 1 ? "page" : "pages"}`
                            : ""}
                        </small>
                      </span>
                      <span className="search-result-arrow">↗</span>
                    </button>
                  ))
              ) : (
                <>
                  <button
                    onClick={() => {
                      setSearchOpen(false);
                      navigate("/app/documents");
                    }}
                  >
                    <FileText size={16} />
                    <span>
                      <strong>My Documents</strong>
                      <small>Browse your library</small>
                    </span>
                  </button>
                  <button
                    onClick={() => {
                      setSearchOpen(false);
                      navigate("/app/chat");
                    }}
                  >
                    <Search size={16} />
                    <span>
                      <strong>AI Chat</strong>
                      <small>Ask across your documents</small>
                    </span>
                  </button>
                </>
              )}
              {searchValue &&
                documents.filter((item) =>
                  item.original_filename
                    .toLowerCase()
                    .includes(searchValue.toLowerCase()),
                ).length === 0 && (
                  <div className="search-no-results">
                    No documents match that search.
                  </div>
                )}
            </div>
            <div className="search-modal-footer">
              <span>Search across your uploaded documents.</span>
              <button onClick={() => setSearchOpen(false)}>Close</button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
