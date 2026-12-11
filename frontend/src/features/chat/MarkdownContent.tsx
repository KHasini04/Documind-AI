import React from "react";
import type { ChatCitation } from "../../lib/api";

interface MarkdownContentProps {
  content: string;
  citations?: ChatCitation[];
  activeCitation?: ChatCitation | null;
  onCitationClick?: (citation: ChatCitation) => void;
}

/**
 * Pure React safe Markdown renderer for DocuMind AI.
 * Parses headings, lists, tables, code blocks, bold/italics, and interactive citation tags.
 * Zero dangerouslySetInnerHTML to prevent script injection.
 */
export const MarkdownContent: React.FC<MarkdownContentProps> = ({
  content,
  citations = [],
  activeCitation = null,
  onCitationClick,
}) => {
  const citationMap = new Map<number, ChatCitation>();
  citations.forEach((c) => citationMap.set(c.citation_id, c));

  // Normalize malformed citations e.g. [Section 3 3] or [1 2]
  const normalizedContent = content
    .replace(/\[(?:Section|Sec\.?|Part)\s*\d+[\s:,-]+(\d+)\]/gi, "[$1]")
    .replace(/\[(?:Section|Sec\.?|Part)\s*(\d+)\]/gi, "[$1]")
    .replace(/\[([0-9\s,]+)\]/g, (match, inside) => {
      const parts = inside.split(/[\s,]+/).filter((p: string) => /^\d+$/.test(p));
      return parts.length > 1 ? `[${parts.join(", ")}]` : match;
    });

  const renderInline = (text: string, keyPrefix: string): React.ReactNode[] => {
    // Split by code `...`, citations [1] or [1, 2], bold **...**, and italic *...*
    const tokens = text.split(/(`[^`]+`|\[\d+(?:\s*,\s*\d+)*\]|\*\*[^*]+\*\*|\*[^*]+\*)/g);

    return tokens.map((token, idx) => {
      const k = `${keyPrefix}-${idx}`;
      if (!token) return null;

      // Inline code
      if (token.startsWith("`") && token.endsWith("`") && token.length >= 2) {
        return (
          <code key={k} className="inline-code">
            {token.slice(1, -1)}
          </code>
        );
      }

      // Interactive citation pill [1] or [1, 2]
      const citMatch = token.match(/^\[(\d+(?:\s*,\s*\d+)*)\]$/);
      if (citMatch) {
        const ids = citMatch[1].split(",").map((s) => parseInt(s.trim(), 10));
        return (
          <span key={k} className="citation-group">
            {ids.map((id, idIdx) => {
              const citation = citationMap.get(id);
              const isSelected = activeCitation?.citation_id === id;
              if (citation) {
                return (
                  <button
                    key={`${k}-${idIdx}`}
                    type="button"
                    className={`citation-pill ${isSelected ? "citation-pill--active" : ""}`}
                    onClick={() => onCitationClick?.(citation)}
                    title={`View Citation [${id}]: Page ${citation.page_number ?? "N/A"}`}
                    aria-label={`Citation ${id}`}
                  >
                    [{id}]
                  </button>
                );
              }
              return (
                <span
                  key={`${k}-${idIdx}`}
                  className="citation-pill citation-pill--unlinked"
                  title={`Citation [${id}]`}
                >
                  [{id}]
                </span>
              );
            })}
          </span>
        );
      }

      // Bold **text**
      if (token.startsWith("**") && token.endsWith("**") && token.length >= 4) {
        return <strong key={k}>{token.slice(2, -2)}</strong>;
      }

      // Italic *text*
      if (token.startsWith("*") && token.endsWith("*") && token.length >= 2) {
        return <em key={k}>{token.slice(1, -1)}</em>;
      }

      return <span key={k}>{token}</span>;
    });
  };

  // Block-level parsing
  const lines = normalizedContent.split("\n");
  const blocks: React.ReactNode[] = [];
  let i = 0;

  while (i < lines.length) {
    const line = lines[i];

    // Fenced Code Block ```
    if (line.trim().startsWith("```")) {
      const lang = line.trim().slice(3).trim();
      const codeLines: string[] = [];
      i++;
      while (i < lines.length && !lines[i].trim().startsWith("```")) {
        codeLines.push(lines[i]);
        i++;
      }
      i++; // skip closing ```
      blocks.push(
        <div key={`code-${i}`} className="chat-code-block">
          {lang && <div className="chat-code-header">{lang}</div>}
          <pre>
            <code>{codeLines.join("\n")}</code>
          </pre>
        </div>
      );
      continue;
    }

    // Headings #, ##, ###
    const h3Match = line.match(/^###\s+(.+)$/);
    if (h3Match) {
      blocks.push(
        <h4 key={`h3-${i}`} className="chat-heading-3">
          {renderInline(h3Match[1], `h3-${i}`)}
        </h4>
      );
      i++;
      continue;
    }

    const h2Match = line.match(/^##\s+(.+)$/);
    if (h2Match) {
      blocks.push(
        <h3 key={`h2-${i}`} className="chat-heading-2">
          {renderInline(h2Match[1], `h2-${i}`)}
        </h3>
      );
      i++;
      continue;
    }

    const h1Match = line.match(/^#\s+(.+)$/);
    if (h1Match) {
      blocks.push(
        <h2 key={`h1-${i}`} className="chat-heading-1">
          {renderInline(h1Match[1], `h1-${i}`)}
        </h2>
      );
      i++;
      continue;
    }

    // Markdown Table: lines starting with |
    if (line.trim().startsWith("|") && line.trim().endsWith("|")) {
      const tableLines: string[] = [];
      while (i < lines.length && lines[i].trim().startsWith("|") && lines[i].trim().endsWith("|")) {
        tableLines.push(lines[i].trim());
        i++;
      }
      if (tableLines.length >= 2) {
        const headerCols = tableLines[0]
          .slice(1, -1)
          .split("|")
          .map((c) => c.trim());
        // line 1 is separator |---|---|
        const rowLines = tableLines.slice(2);
        blocks.push(
          <div key={`tbl-${i}`} className="chat-table-wrapper">
            <table className="chat-table">
              <thead>
                <tr>
                  {headerCols.map((col, cIdx) => (
                    <th key={cIdx}>{renderInline(col, `th-${i}-${cIdx}`)}</th>
                  ))}
                </tr>
              </thead>
              <tbody>
                {rowLines.map((rLine, rIdx) => {
                  const cols = rLine
                    .slice(1, -1)
                    .split("|")
                    .map((c) => c.trim());
                  return (
                    <tr key={rIdx}>
                      {cols.map((col, cIdx) => (
                        <td key={cIdx}>{renderInline(col, `td-${rIdx}-${cIdx}`)}</td>
                      ))}
                    </tr>
                  );
                })}
              </tbody>
            </table>
          </div>
        );
        continue;
      }
    }

    // Unordered List (- or *)
    if (line.trim().match(/^[-*]\s+/)) {
      const listItems: string[] = [];
      while (i < lines.length && lines[i].trim().match(/^[-*]\s+/)) {
        listItems.push(lines[i].trim().replace(/^[-*]\s+/, ""));
        i++;
      }
      blocks.push(
        <ul key={`ul-${i}`} className="chat-list chat-list--bullet">
          {listItems.map((item, idx) => (
            <li key={idx}>{renderInline(item, `li-${i}-${idx}`)}</li>
          ))}
        </ul>
      );
      continue;
    }

    // Numbered List (1., 2.)
    if (line.trim().match(/^\d+\.\s+/)) {
      const listItems: string[] = [];
      while (i < lines.length && lines[i].trim().match(/^\d+\.\s+/)) {
        listItems.push(lines[i].trim().replace(/^\d+\.\s+/, ""));
        i++;
      }
      blocks.push(
        <ol key={`ol-${i}`} className="chat-list chat-list--ordered">
          {listItems.map((item, idx) => (
            <li key={idx}>{renderInline(item, `oli-${i}-${idx}`)}</li>
          ))}
        </ol>
      );
      continue;
    }

    // Empty lines
    if (!line.trim()) {
      i++;
      continue;
    }

    // Normal Paragraph (aggregate lines until next block)
    const pLines: string[] = [];
    while (
      i < lines.length &&
      lines[i].trim() &&
      !lines[i].trim().startsWith("```") &&
      !lines[i].trim().startsWith("#") &&
      !lines[i].trim().match(/^[-*]\s+/) &&
      !lines[i].trim().match(/^\d+\.\s+/) &&
      !(lines[i].trim().startsWith("|") && lines[i].trim().endsWith("|"))
    ) {
      pLines.push(lines[i]);
      i++;
    }

    blocks.push(
      <p key={`p-${i}`} className="chat-paragraph">
        {renderInline(pLines.join(" "), `p-${i}`)}
      </p>
    );
  }

  return <div className="chat-markdown">{blocks}</div>;
};
