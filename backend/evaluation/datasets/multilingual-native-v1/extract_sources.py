"""Deterministic extraction for the three added publisher HTML sources.

Offsets refer to UTF-8-decoded original HTML before any newline conversion.
No network access, text corrections, Unicode normalization or model calls.
"""

import re
from html.parser import HTMLParser


class Text(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts = []

    def handle_data(self, data):
        self.parts.append(data)

    def handle_starttag(self, tag, attrs):
        if tag == "br":
            self.parts.append("\n")

    def handle_endtag(self, tag):
        if tag in {"td", "th"}:
            self.parts.append("\t")
        elif tag == "div":
            self.parts.append("\n")


def text(fragment):
    parser = Text()
    parser.feed(fragment)
    return "".join(parser.parts).replace("\r\n", "\n").replace("\r", "\n").strip()


def div_span(html, marker):
    start = html.index(marker)
    depth = 0
    for match in re.finditer(r"</?div\b[^>]*>", html[start:], re.I):
        depth += -1 if match[0].startswith("</") else 1
        if depth == 0:
            return start, start + match.end()
    raise ValueError("Unclosed source division")


def block(html, start, end, tag):
    return {
        "text": text(html[start:end]),
        "html_start": start,
        "html_end": end,
        "html_tag": tag,
    }


def extract(raw, document_id):
    html = raw.decode("utf-8")
    blocks = []
    if document_id == "te-teacher-sustainability":
        for marker in ['<div class="abstract-box">', '<div class="keywords">']:
            start, end = div_span(html, marker)
            blocks.append(block(html, start, end, "div"))
        start, end = div_span(html, '<div class="full-paper">')
        body = html[start:end]
        assert not re.search(r"<(?:img|iframe|blockquote|script)\b", body, re.I)
        # Match a whole table row before any inner paragraphs: keep cell relationships.
        pattern = r"<(tr|h3|p|li)\b[^>]*>.*?</\1>"
        matches = list(re.finditer(pattern, body, re.S))
        for match in matches:
            item = block(html, start + match.start(), start + match.end(), match[1])
            if item["text"]:
                blocks.append(item)
        # Fail if any non-markup article text was silently omitted.
        assert not text(re.sub(pattern, "", body, flags=re.S))
        assert blocks[0]["text"].startswith("Abstract")
        assert blocks[-1]["text"].endswith("https://doi.org/10.1093/applin/amx039")
        assert sum(b["html_tag"] == "tr" for b in blocks) == 7
    elif document_id in {"hi-water-security", "hi-metrology"}:
        start, end = div_span(
            html, "<div style='text-align: justify;line-height:1.6;font-size:110%'>"
        )
        body = html[start:end]
        pattern = r"<p\b[^>]*>.*?</p>"
        matches = list(re.finditer(pattern, body, re.S))
        reached_footer = False
        for match in matches:
            item = block(html, start + match.start(), start + match.end(), "p")
            value = item["text"]
            if value and set(value) == {"*"}:
                reached_footer = True
            if value and not reached_footer:
                assert not re.search(r"<(?:img|iframe|script)\b", match[0], re.I)
                blocks.append(item)
        assert reached_footer
        assert not text(re.sub(pattern, "", body, flags=re.S))
        assert blocks[-1]["text"] in {"धन्यवाद।", "बहुत-बहुत धन्यवाद !"}
        assert blocks[0]["text"].startswith(
            "नमस्कार।" if document_id == "hi-water-security" else "केन्द्रीय मंत्रिमंडल"
        )
    else:
        raise ValueError("Unknown source: refusing generic extraction")
    assert blocks and all(b["text"] for b in blocks)
    return blocks
