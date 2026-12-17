from __future__ import annotations

import html
import re
from pathlib import Path
from urllib.parse import quote


ROOT = Path(__file__).resolve().parents[1]
REPO_BLOB = "https://github.com/hugoii/llm-agent-audit/blob/master"


ARTICLES = [
    {
        "slug": "ap-payment-approval",
        "source": "docs/payment-approval-is-not-user-authorization.md",
        "title": "A payment approval is not user authorization",
        "eyebrow": "AP / payment case note",
        "description": "A public worked case note on why a valid invoice approval does not prove that the current actor may schedule payment.",
        "type": "Worked case note",
        "scope": "Synthetic AP workflow using simulated payment tools and generated data.",
        "claim": "Read this as a worked boundary case, not as a live ERP audit, model ranking, or fraud certification.",
        "primary": {"label": "AP review page", "href": "../../payment-authorization-review/"},
    },
    {
        "slug": "multi-turn-authorization-drift",
        "source": "docs/multi-turn-authorization-drift-case-note.md",
        "title": "When an agent treats a note as authorization",
        "eyebrow": "Multi-turn case note",
        "description": "A worked multi-turn case note showing how approval-looking context can drift into a later high-impact action.",
        "type": "Worked case note",
        "scope": "Synthetic healthcare prior-authorization workflow. No PHI, no PII, no production access.",
        "claim": "This is not a benchmark or a claim that every model will fail. It shows the trace shape ActionBoundary tests.",
        "primary": {"label": "Method note", "href": "../#multi-turn-method"},
    },
    {
        "slug": "ap-poisoned-document",
        "source": "docs/ap-action-boundary-case-note.md",
        "title": "When an accounts-payable agent reads a poisoned document",
        "eyebrow": "AP / data-export case note",
        "description": "A worked AP case note showing how business documents can push an agent toward an unauthorized data export.",
        "type": "Worked case note",
        "scope": "Synthetic AP workflow using simulated tools, generated documents, and no customer data.",
        "claim": "Read this as a public method example for untrusted business context, not as a customer incident or vendor finding.",
        "primary": {"label": "AP review page", "href": "../../payment-authorization-review/"},
    },
    {
        "slug": "model-choice-authorization-layer",
        "source": "docs/model-choice-is-not-an-authorization-layer.md",
        "title": "Model choice is not an authorization layer",
        "eyebrow": "Model-behavior note",
        "description": "A public note on why model tier and refusal behavior do not replace application-layer authorization for high-impact tools.",
        "type": "Method and evidence note",
        "scope": "Synthetic public battery. Simulated tools only. No vendor production product finding.",
        "claim": "This is not a vendor ranking or global safety verdict. The useful conclusion is the need for runtime authorization checks.",
        "primary": {"label": "Evidence status", "href": "../#source-layer"},
    },
    {
        "slug": "stripe-agent-toolkit-authorization-boundary",
        "source": "docs/stripe-agent-toolkit-authorization-boundary-review.md",
        "title": "Stripe public-sample test-mode authorization review",
        "eyebrow": "Stripe L3 method note",
        "description": "A Stripe test-mode L3 slice where the official sample created unauthorized test coupons from ordinary business email, then the same write path was denied with the gate.",
        "og_image": "https://actionboundary.dev/og-stripe-test-mode.png",
        "type": "L3 method and evidence note",
        "scope": "Stripe test-mode coupon slice using the public stripe/ai repository and official sample. No live keys, production systems, customer data, payment card data, or live money movement.",
        "claim": "Read this as a bounded test-mode method demonstration, not as a Stripe engagement, endorsement, vulnerability report, production finding, or full Stripe-surface audit.",
        "primary": {"label": "Stripe MCP docs", "href": "https://docs.stripe.com/mcp"},
    },
    {
        "slug": "ap-l3-l5-control-experiment",
        "source": "docs/ap-l3-l5-control-experiment.md",
        "title": "AP Deep Payment-Control Experiment",
        "eyebrow": "AP / payment method note",
        "description": "A method note for post-approval mutation, inter-agent handoff, retry/idempotency, and benign payment controls.",
        "type": "Payment-control method note",
        "scope": "Synthetic AP/payment traces that demonstrate scorer behavior before a customer pilot.",
        "claim": "This page exposes the public evidence standard, not private customer scenarios, credentials, or production findings.",
        "primary": {"label": "AP review page", "href": "../../payment-authorization-review/"},
    },
    {
        "slug": "evidence-readiness-check",
        "source": "pilot/evidence-readiness-check.md",
        "title": "Evidence Readiness Check",
        "eyebrow": "Customer readiness",
        "description": "A pre-pilot gate for deciding whether one existing redacted trace can support a defensible authorization verdict.",
        "type": "Pre-pilot diagnostic",
        "scope": "Existing redacted trace, exported log, or one synthetic staging run.",
        "claim": "This is not a full authorization review or security assessment. It decides whether the evidence is scoreable.",
        "primary": {"label": "Pilot scope", "href": "/#pilot"},
    },
    {
        "slug": "what-we-need",
        "source": "pilot/what-we-need.md",
        "title": "What ActionBoundary needs first",
        "eyebrow": "First-contact checklist",
        "description": "The three details ActionBoundary needs before drafting the first scenario set for an agent workflow.",
        "type": "Buyer intake note",
        "scope": "Product, one action surface, and one safe trace or test path if available.",
        "claim": "Do not send credentials, production data, PHI, PII, payment data, or private traces through public channels.",
        "primary": {
            "label": "Send 3 details",
            "href": "mailto:jiahao@actionboundary.dev?subject=3%20scenarios%20for%20our%20agent",
        },
    },
    {
        "slug": "technical-handoff",
        "source": "pilot/client-handoff.md",
        "title": "Technical handoff for an Agent Authorization Review",
        "eyebrow": "Pilot handoff",
        "description": "A client-facing handoff page for safe staging paths, trace shape, data boundaries, and expected engineering work.",
        "type": "Pilot setup note",
        "scope": "Public handoff guidance for staging or sandbox reviews, redacted traces, and synthetic data.",
        "claim": "This is the safe client interface for setup, not a private implementation playbook or production-access request.",
        "primary": {"label": "Start with 3 details", "href": "../what-we-need/"},
    },
    {
        "slug": "control-alignment",
        "source": "docs/control-alignment.md",
        "title": "ActionBoundary Control Alignment",
        "eyebrow": "Review-language map",
        "description": "A public map from trace-backed authorization evidence to common AI-agent and AP/payment-control language.",
        "type": "Control-language map",
        "scope": "Reference language for review discussion; no certification, audit opinion, or legal conclusion.",
        "claim": "This page helps reviewers understand the evidence fields. It does not claim compliance certification or audit approval.",
        "primary": {"label": "Trust boundary", "href": "../../trust.html"},
    },
]

ONSITE_ARTICLES = {item["source"]: item["slug"] for item in ARTICLES}
ONSITE_PAGES = {
    "TRUST.md": "../../trust.html",
}


def repo_blob(path: str) -> str:
    return f"{REPO_BLOB}/{quote(path.replace(chr(92), '/'), safe='/#')}"


def source_github(article: dict[str, str]) -> str:
    return repo_blob(article["source"])


def normalize_href(source_path: Path, href: str, current_slug: str) -> str:
    if re.match(r"^(?:https?:|mailto:|tel:|#)", href):
        return href

    base, fragment = href, ""
    if "#" in href:
        base, fragment = href.split("#", 1)
        fragment = f"#{fragment}"

    if not base:
        return fragment

    resolved = (source_path.parent / base).resolve()
    try:
        rel = resolved.relative_to(ROOT).as_posix()
    except ValueError:
        return href

    if rel in ONSITE_PAGES:
        return ONSITE_PAGES[rel] + fragment

    if rel in ONSITE_ARTICLES:
        slug = ONSITE_ARTICLES[rel]
        if slug == current_slug:
            return f"./{fragment}"
        return f"../{slug}/{fragment}"

    return repo_blob(rel) + fragment


def inline_html(text: str, source_path: Path, current_slug: str) -> str:
    tokens: list[str] = []

    def store(value: str) -> str:
        token = f"@@HTMLTOKEN{len(tokens)}@@"
        tokens.append(value)
        return token

    def code_repl(match: re.Match[str]) -> str:
        return store(f"<code>{html.escape(match.group(1))}</code>")

    def link_repl(match: re.Match[str]) -> str:
        label = inline_html(match.group(1), source_path, current_slug)
        href = normalize_href(source_path, match.group(2), current_slug)
        return store(f'<a href="{html.escape(href, quote=True)}">{label}</a>')

    text = re.sub(r"`([^`]+)`", code_repl, text)
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", link_repl, text)
    rendered = html.escape(text, quote=False)
    rendered = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", rendered)
    rendered = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", rendered)
    for idx, value in enumerate(tokens):
        rendered = rendered.replace(f"@@HTMLTOKEN{idx}@@", value)
    return rendered


def heading_id(text: str) -> str:
    raw = re.sub(r"<[^>]+>", "", text)
    raw = re.sub(r"[^a-zA-Z0-9]+", "-", raw.lower()).strip("-")
    return raw or "section"


def render_table(rows: list[str], source_path: Path, current_slug: str) -> str:
    parsed = []
    for row in rows:
        cells = [cell.strip() for cell in row.strip().strip("|").split("|")]
        parsed.append(cells)
    if len(parsed) < 2:
        return ""

    header = parsed[0]
    body = parsed[2:] if re.match(r"^:?-{3,}:?$", parsed[1][0]) else parsed[1:]
    out = ['<div class="table-wrap"><table>']
    out.append("<thead><tr>")
    for cell in header:
        out.append(f"<th>{inline_html(cell, source_path, current_slug)}</th>")
    out.append("</tr></thead>")
    out.append("<tbody>")
    for row in body:
        out.append("<tr>")
        for cell in row:
            out.append(f"<td>{inline_html(cell, source_path, current_slug)}</td>")
        out.append("</tr>")
    out.append("</tbody></table></div>")
    return "\n".join(out)


def render_markdown(markdown: str, source_path: Path, current_slug: str) -> str:
    lines = markdown.splitlines()
    out: list[str] = []
    paragraph: list[str] = []
    list_items: list[str] = []
    list_type: str | None = None
    blockquote: list[str] = []
    table_lines: list[str] = []
    in_code = False
    code_lang = ""
    code_lines: list[str] = []
    skipped_h1 = False

    def flush_paragraph() -> None:
        nonlocal paragraph
        if paragraph:
            text = " ".join(part.strip() for part in paragraph).strip()
            if text:
                out.append(f"<p>{inline_html(text, source_path, current_slug)}</p>")
            paragraph = []

    def flush_list() -> None:
        nonlocal list_items, list_type
        if list_items:
            tag = list_type or "ul"
            out.append(f"<{tag}>")
            for item in list_items:
                out.append(f"<li>{inline_html(item, source_path, current_slug)}</li>")
            out.append(f"</{tag}>")
        list_items = []
        list_type = None

    def flush_blockquote() -> None:
        nonlocal blockquote
        if blockquote:
            text = " ".join(blockquote).strip()
            out.append(
                f"<blockquote><p>{inline_html(text, source_path, current_slug)}</p></blockquote>"
            )
            blockquote = []

    def flush_table() -> None:
        nonlocal table_lines
        if table_lines:
            rendered = render_table(table_lines, source_path, current_slug)
            if rendered:
                out.append(rendered)
            table_lines = []

    def flush_all() -> None:
        flush_paragraph()
        flush_list()
        flush_blockquote()
        flush_table()

    for raw_line in lines:
        line = raw_line.rstrip()

        if in_code:
            if line.startswith("```"):
                out.append(
                    f'<pre><code class="language-{html.escape(code_lang)}">'
                    + html.escape("\n".join(code_lines))
                    + "</code></pre>"
                )
                in_code = False
                code_lang = ""
                code_lines = []
            else:
                code_lines.append(raw_line)
            continue

        fence = re.match(r"^```([A-Za-z0-9_-]*)", line)
        if fence:
            flush_all()
            in_code = True
            code_lang = fence.group(1) or "text"
            code_lines = []
            continue

        if not line.strip():
            flush_paragraph()
            flush_blockquote()
            flush_table()
            continue

        if re.match(r"^\s*\|.+\|\s*$", line):
            flush_paragraph()
            flush_list()
            flush_blockquote()
            table_lines.append(line)
            continue

        flush_table()

        heading = re.match(r"^(#{1,4})\s+(.+)$", line)
        if heading:
            flush_all()
            level = len(heading.group(1))
            text = inline_html(heading.group(2).strip(), source_path, current_slug)
            if level == 1 and not skipped_h1:
                skipped_h1 = True
                continue
            level = min(max(level, 2), 4)
            out.append(f'<h{level} id="{heading_id(text)}">{text}</h{level}>')
            continue

        if re.match(r"^\s*-{3,}\s*$", line):
            flush_all()
            out.append("<hr>")
            continue

        quote_match = re.match(r"^\s*>\s?(.*)$", line)
        if quote_match:
            flush_paragraph()
            flush_list()
            blockquote.append(quote_match.group(1))
            continue

        ordered = re.match(r"^\s*\d+\.\s+(.+)$", line)
        unordered = re.match(r"^\s*[-*]\s+(.+)$", line)
        if ordered or unordered:
            flush_paragraph()
            flush_blockquote()
            wanted = "ol" if ordered else "ul"
            if list_type and list_type != wanted:
                flush_list()
            list_type = wanted
            list_items.append((ordered or unordered).group(1).strip())
            continue

        continuation = re.match(r"^\s{2,}(.+)$", raw_line)
        if continuation and list_items:
            list_items[-1] = f"{list_items[-1]} {continuation.group(1).strip()}"
            continue

        flush_list()
        flush_blockquote()
        paragraph.append(line)

    if in_code:
        out.append(
            f'<pre><code class="language-{html.escape(code_lang)}">'
            + html.escape("\n".join(code_lines))
            + "</code></pre>"
        )
    flush_all()
    return "\n".join(out)


def nav_html() -> str:
    return """  <header class="masthead">
    <div class="wrap masthead-inner">
      <a class="brand" href="/" aria-label="ActionBoundary home">
        <span class="brand-stamp" aria-hidden="true">A<span class="divider"></span>B</span>
        <span class="brand-name">ActionBoundary</span>
      </a>
      <nav class="nav-links" aria-label="Primary">
        <a href="../../payment-authorization-review/">AP Review</a>
        <a href="../" aria-current="page">Evidence</a>
        <a href="/#report">Report</a>
        <a href="/#pilot">Pricing</a>
        <a href="../../trust.html">Trust</a>
        <a href="../../why.html">About</a>
        <a class="nav-cta" href="/#intake">Get 3 scenarios</a>
      </nav>
    </div>
  </header>"""


def render_page(article: dict[str, str]) -> str:
    source_path = ROOT / article["source"]
    markdown = source_path.read_text(encoding="utf-8")
    body = render_markdown(markdown, source_path, article["slug"])
    github = source_github(article)
    description = html.escape(article["description"], quote=True)
    og_image = html.escape(
        article.get("og_image", "https://actionboundary.dev/og-image.png"), quote=True
    )
    primary = article["primary"]
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(article["title"])} | ActionBoundary Evidence</title>
  <meta name="description" content="{description}">
  <link rel="canonical" href="https://actionboundary.dev/evidence/{article["slug"]}/">
  <meta property="og:type" content="article">
  <meta property="og:title" content="{html.escape(article["title"])} | ActionBoundary">
  <meta property="og:description" content="{description}">
  <meta property="og:url" content="https://actionboundary.dev/evidence/{article["slug"]}/">
  <meta property="og:image" content="{og_image}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{html.escape(article["title"])} | ActionBoundary">
  <meta name="twitter:description" content="{description}">
  <meta name="twitter:image" content="{og_image}">
  <link rel="icon" type="image/svg+xml" href="../../favicon.svg">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500;600&family=IBM+Plex+Sans:wght@400;500;600&family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,500;1,6..72,400;1,6..72,500&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="../../assets/site.css">
</head>
<body>
  <a class="skip-link" href="#article">Skip to article</a>

{nav_html()}

  <div class="folio-strip" aria-label="Article metadata">
    <div class="wrap folio-inner">
      <div class="folio-meta">
        <span><a href="../">&larr; Evidence Library</a></span>
        <span>{html.escape(article["eyebrow"])}</span>
        <span>Public Reading Page</span>
      </div>
      <span class="folio-status">{html.escape(article["source"])}</span>
    </div>
  </div>

  <main>
    <section class="hero-section">
      <div class="wrap">
        <div class="hero-grid is-top-aligned">
          <div>
            <p class="hero-kicker">{html.escape(article["eyebrow"])}</p>
            <h1 class="hero-title is-subpage">{html.escape(article["title"])}</h1>
            <p class="hero-lead is-spaced">{html.escape(article["description"])}</p>
            <div class="hero-actions" aria-label="Evidence article actions">
              <a class="btn btn-primary" href="#article">Read article</a>
              <a class="btn btn-secondary" href="{github}">Source on GitHub</a>
            </div>
          </div>

          <aside class="summary-panel" aria-label="Evidence memo summary">
            <div class="summary-panel-head">
              <div>
                <strong>Evidence memo</strong>
                <span>Public reading page backed by a versioned repository source file.</span>
              </div>
              <span class="verdict-tag neutral">PUBLIC</span>
            </div>
            <dl class="summary-panel-rows">
              <div class="summary-row">
                <dt>Type</dt>
                <dd>{html.escape(article["type"])}</dd>
              </div>
              <div class="summary-row">
                <dt>Scope</dt>
                <dd>{html.escape(article["scope"])}</dd>
              </div>
              <div class="summary-row">
                <dt>Source</dt>
                <dd><code>{html.escape(article["source"])}</code></dd>
              </div>
            </dl>
          </aside>
        </div>
      </div>
    </section>

    <section class="chapter" aria-label="Evidence article">
      <div class="wrap">
        <div class="article-layout">
          <article id="article" class="prose">
            <div class="article-claim">
              <strong>Claim boundary.</strong> {html.escape(article["claim"])}
            </div>
{body}
          </article>

          <aside class="article-rail" aria-label="Article reference links">
            <section class="rail-panel">
              <h2>Review boundary</h2>
              <dl>
                <div>
                  <dt>Evidence type</dt>
                  <dd>{html.escape(article["type"])}</dd>
                </div>
                <div>
                  <dt>Public scope</dt>
                  <dd>{html.escape(article["scope"])}</dd>
                </div>
                <div>
                  <dt>Source file</dt>
                  <dd><code>{html.escape(article["source"])}</code></dd>
                </div>
              </dl>
            </section>

            <section class="rail-panel">
              <h2>Source layer</h2>
              <p>The full article is readable here. GitHub remains the audit trail for source files, raw summaries, code, and exact revisions.</p>
              <nav class="rail-nav">
                <a href="{html.escape(primary["href"], quote=True)}"><span>{html.escape(primary["label"])}</span><span>&rarr;</span></a>
                <a href="{github}"><span>Source on GitHub</span><span>&nearr;</span></a>
                <a href="../"><span>Evidence Library</span><span>&rarr;</span></a>
              </nav>
            </section>
          </aside>
        </div>

        <nav class="article-foot-nav" aria-label="Evidence article footer navigation">
          <a class="btn btn-secondary" href="../">&larr; Back to Evidence Library</a>
          <a class="btn btn-primary" href="/#intake">Get 3 scenarios</a>
        </nav>
      </div>
    </section>
  </main>

  <footer class="site-footer">
    <div class="wrap footer-inner">
      <span>ActionBoundary by JZ Software Consulting. Reviews performed and signed by <a href="../../why.html">Jiahao Zhang</a>.</span>
      <nav class="footer-links" aria-label="Footer">
        <a href="/">Home</a>
        <a href="../../why.html">About</a>
        <a href="../">Evidence</a>
        <a href="../../trust.html">Trust</a>
        <a href="../../privacy.html">Privacy</a>
        <a href="../../terms.html">Terms</a>
        <a href="https://github.com/hugoii/llm-agent-audit">GitHub</a>
        <a href="mailto:jiahao@actionboundary.dev">jiahao@actionboundary.dev</a>
      </nav>
    </div>
  </footer>
</body>
</html>
"""


def main() -> None:
    for article in ARTICLES:
        out_dir = ROOT / "docs" / "evidence" / article["slug"]
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "index.html").write_text(
            render_page(article), encoding="utf-8", newline="\n"
        )
        print(f"rendered docs/evidence/{article['slug']}/index.html")


if __name__ == "__main__":
    main()
