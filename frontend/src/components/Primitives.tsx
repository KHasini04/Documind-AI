import type { ReactNode } from "react";
import {
  ArrowUpRight,
  FileText,
  FileType2,
  MoreHorizontal,
  Sparkles,
  ChevronRight,
} from "lucide-react";
import { motion } from "motion/react";
import { Link } from "react-router";

export interface DocumentRowItem {
  id: string;
  name: string;
  type: "pdf" | "docx" | "txt";
  meta: string;
  date: string;
  status: "Ready" | "Processing" | "Uploaded" | "Failed";
}

export function PageHeading({
  eyebrow,
  title,
  description,
  action,
}: {
  eyebrow?: string;
  title: ReactNode;
  description?: string;
  action?: ReactNode;
}) {
  return (
    <div className="page-heading">
      <div>
        {eyebrow && <p className="page-eyebrow">{eyebrow}</p>}
        <h1>{title}</h1>
        {description && <p className="page-description">{description}</p>}
      </div>
      {action && <div className="page-heading-action">{action}</div>}
    </div>
  );
}
export function Button({
  children,
  variant = "primary",
  onClick,
  className = "",
  type = "button",
  disabled = false,
}: {
  children: ReactNode;
  variant?: "primary" | "secondary" | "ghost";
  onClick?: () => void;
  className?: string;
  type?: "button" | "submit";
  disabled?: boolean;
}) {
  return (
    <motion.button
      type={type}
      whileTap={{ scale: 0.975 }}
      whileHover={{ y: -1 }}
      transition={{ duration: 0.15 }}
      className={`button button--${variant} ${className}`}
      disabled={disabled}
      onClick={onClick}
    >
      {children}
    </motion.button>
  );
}
export function FileGlyph({
  type = "pdf",
  size = "normal",
}: {
  type?: string;
  size?: "normal" | "large";
}) {
  const kind = type === "docx" ? "docx" : type === "txt" ? "txt" : "pdf";
  const Icon = kind === "txt" ? FileType2 : FileText;
  return (
    <span className={`file-glyph file-glyph--${kind} file-glyph--${size}`}>
      <Icon size={size === "large" ? 23 : 18} strokeWidth={1.7} />
      <small>{kind.toUpperCase()}</small>
    </span>
  );
}
export function DocumentRow({
  document,
  onClick,
}: {
  document: DocumentRowItem;
  onClick?: () => void;
}) {
  return (
    <motion.button
      type="button"
      layout
      whileHover={{ backgroundColor: "#faf9f6" }}
      className="document-row"
      onClick={onClick}
    >
      <FileGlyph type={document.type} />
      <span className="document-main">
        <strong>{document.name}</strong>
        <small>{document.meta}</small>
      </span>
      <span className="document-date">{document.date}</span>
      <span
        className={`status-chip status-chip--${document.status.toLowerCase()}`}
      >
        <i />
        {document.status}
      </span>
      <span className="icon-button row-more" aria-hidden="true">
        <MoreHorizontal size={18} />
      </span>
    </motion.button>
  );
}
export function EmptyState({
  icon: Icon = FileText,
  title,
  description,
  action,
}: {
  icon?: typeof FileText;
  title: string;
  description: string;
  action?: ReactNode;
}) {
  return (
    <div className="empty-state">
      <div className="empty-icon">
        <Icon size={22} strokeWidth={1.6} />
      </div>
      <h3>{title}</h3>
      <p>{description}</p>
      {action}
    </div>
  );
}
export function SectionTitle({
  title,
  link,
  href = "#",
}: {
  title: string;
  link?: string;
  href?: string;
}) {
  return (
    <div className="section-title">
      <h2>{title}</h2>
      {link && (
        <Link to={href}>
          {link}
          <ChevronRight size={14} />
        </Link>
      )}
    </div>
  );
}
export function MiniBadge({ children }: { children: ReactNode }) {
  return (
    <span className="mini-badge">
      <Sparkles size={12} />
      {children}
      <ArrowUpRight size={12} />
    </span>
  );
}
