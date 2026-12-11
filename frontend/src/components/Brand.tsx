import { BookOpenText } from "lucide-react";
import { Link } from "react-router";

export function Brand({
  compact = false,
  to = "/",
}: {
  compact?: boolean;
  to?: string;
}) {
  return (
    <Link
      className={`brand${compact ? " brand--compact" : ""}`}
      to={to}
      aria-label="DocuMind AI home"
    >
      <span className="brand-mark">
        <BookOpenText size={19} strokeWidth={1.8} />
      </span>
      <span className="brand-wordmark">
        DocuMind<span>AI</span>
      </span>
    </Link>
  );
}
