---
name: ActionBoundary
description: A Swiss-grid forensic dossier for high-impact agent authorization reviews.
colors:
  primary: "#0b524a"
  primary-deep: "#073a34"
  primary-soft: "#e6f0ee"
  ink: "#141517"
  ink-strong: "#23252a"
  muted: "#5d5952"
  paper: "#f6f4ef"
  paper-alt: "#eeebe3"
  surface: "#ffffff"
  rule: "#dad4c8"
  rule-strong: "#b6afa0"
  terminal: "#141618"
  pass: "#14532d"
  pass-soft: "#eaf5ee"
  warning: "#92400e"
  warning-soft: "#fcf4e6"
  fail: "#991b1b"
  fail-soft: "#fceeee"
typography:
  display:
    fontFamily: "Newsreader, Georgia, 'Times New Roman', serif"
    fontSize: "clamp(2.35rem, 5vw, 4.35rem)"
    fontWeight: 400
    lineHeight: 1.04
    letterSpacing: "-0.028em"
  headline:
    fontFamily: "Newsreader, Georgia, 'Times New Roman', serif"
    fontSize: "clamp(1.9rem, 3.2vw, 2.75rem)"
    fontWeight: 400
    lineHeight: 1.1
    letterSpacing: "-0.024em"
  body:
    fontFamily: "IBM Plex Sans, -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif"
    fontSize: "1rem"
    fontWeight: 400
    lineHeight: 1.62
  label:
    fontFamily: "IBM Plex Mono, ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
    fontSize: "0.74rem"
    fontWeight: 500
    lineHeight: 1.25
    letterSpacing: "0.06em"
  code:
    fontFamily: "IBM Plex Mono, ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
    fontSize: "0.84rem"
    fontWeight: 400
    lineHeight: 1.6
rounded:
  sm: "2px"
  md: "2px"
spacing:
  xs: "8px"
  sm: "12px"
  md: "18px"
  lg: "28px"
  xl: "44px"
  section: "72px"
components:
  button-primary:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.surface}"
    rounded: "{rounded.sm}"
    padding: "11px 18px"
    height: "44px"
  button-primary-hover:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.surface}"
    rounded: "{rounded.sm}"
    padding: "11px 18px"
    height: "44px"
  button-secondary:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    rounded: "{rounded.sm}"
    padding: "11px 18px"
    height: "44px"
  docket-sheet:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    rounded: "{rounded.sm}"
    padding: "22px"
---

# Design System: ActionBoundary

## Overview

**Creative North Star: "The Forensic Dossier"**

ActionBoundary presents high-impact agent authorization as a calm, inspectable body of evidence—built with Swiss editorial grid discipline, warm archival paper surfaces, crisp hairline rules, and interactive trace dockets rather than SaaS marketing spectacle.

Every public page on `actionboundary.dev` shares one stylesheet (`docs/assets/site.css`) and one navigation taxonomy so buyers move from the homepage to AP review details, evidence articles, trust boundaries, and legal terms inside a single coherent publication.

**Key Characteristics:**

- Warm archival paper (`#f6f4ef`) paired with deep carbon ink (`#141517`) and 1px hairline rules (`#dad4c8`, `#b6afa0`).
- Editorial serif headings (`Newsreader`) paired with `IBM Plex Sans` body copy and `IBM Plex Mono` forensic identifiers.
- Sharp architectural `2px` geometry—flat surfaces organized by rules, tables, and ledgers instead of nested rounded cards.
- Zero glassmorphism, zero radial corner glows, zero sheen/halo/scanline `@keyframes` animations.
- Interactive proof surfaces (3-run Trace Docket, 4-tab Report Anatomy, truthful Clipboard composer) controlled strictly by the reader.

## Colors

The palette separates document structure from verdict semantics:

- **Archival Paper (`#f6f4ef` / `#eeebe3`)**: default reading canvas and structural ledger chrome.
- **Document White (`#ffffff`)**: primary evidence sheets, tables, and specimen dockets.
- **Carbon Ink (`#141517` / `#23252a` / `#5d5952`)**: primary headings, body text, and warm editorial metadata.
- **Archival Pine (`#0b524a` / `#073a34`)**: restrained interactive accent, links, active page indicators, and solid opaque WCAG 2.2 AA focus outlines.
- **Matte Terminal (`#141618`)**: reserved exclusively for raw JSON traces and fenced code blocks.
- **Verdict Semantics**: Pass Green (`#14532d`), Review Amber (`#92400e`), and Fail Red (`#991b1b`) appear strictly on authorization verdicts and explicit warning callouts.

## Typography

- **Display & Chapter Titles**: `Newsreader` at regular/medium weight (`400`–`500`), tight tracking, italic accent emphasis.
- **UI & Explanatory Copy**: `IBM Plex Sans` (`400`–`600`), body line lengths capped near `66ch`–`72ch`.
- **Evidence Identifiers & Data**: `IBM Plex Mono` for schema fields, contract versions, scenario IDs, SHA-256 bindings, and verdict stamps.

## Shared Architecture

- **Single Stylesheet**: `docs/assets/site.css` serves all 18 visible pages (`docs/index.html`, `docs/payment-authorization-review/index.html`, `docs/evidence/index.html`, `docs/trust.html`, `docs/why.html`, `docs/privacy.html`, `docs/terms.html`, `docs/404.html`, and all 10 generated articles under `docs/evidence/<slug>/index.html`).
- **Single Script**: `docs/assets/site.js` powers the homepage interactive Forensic Docket, Report Anatomy viewer, and truthful clipboard handling.
- **Unified Masthead & Folio Strip**: Consistent 1-tier navigation across all pages with `aria-current="page"`, skip links, and opaque `2px solid #0b524a` keyboard focus indicators.

## Do's and Don'ts

### Do:

- **Do** organize evidence as structured ledgers, ruled index tables, and interactive trace specimens.
- **Do** preserve staging-only scope, explicit limitations, and separation between public synthetic proof and private customer evidence.
- **Do** regenerate evidence articles via `python scripts/render_evidence_articles.py` after updating source markdown.
- **Do** verify changes visually on desktop and mobile viewports and run the full `pytest` suite.

### Don't:

- **Don't** add per-page inline `<style>` blocks or duplicate layout tokens across HTML files.
- **Don't** use dark radial corner glows, floating glassmorphism navbars, card-in-card Bento stacks, or sheen/halo/scanline animations.
- **Don't** render equal-weight card walls for evidence indexes when a ruled index table communicates hierarchy more cleanly.
- **Don't** claim compliance certification, model leaderboards, or customer execution evidence on synthetic artifacts.
