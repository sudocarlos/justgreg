# Issue Taxonomy

Use this taxonomy to classify issues found during web app QA testing. When an issue spans categories (e.g., an uncaught exception breaking a form), pick the primary user-facing category and the highest applicable severity.

## Severity

| Severity | Criteria | Signals & Examples |
| --- | --- | --- |
| **Critical** | Core feature unusable, data loss, or security vulnerability. | Crash/blank page, silent data loss on submit, broken auth, payment charges without completing order, XSS or exposed credentials. |
| **High** | Significantly impairs functionality; a workaround may exist. | Unresponsive key control (fixed by refresh), valid search returns empty, validation rejects valid input, missing/garbled core content, 404 nav link, uncaught JS exceptions on core pages. |
| **Medium** | Noticeable UX impact without blocking core functionality. | Misaligned/overlapping layout, broken images, visible load delays (> 3s), missing validation feedback, deprecation/misconfiguration console warnings, inconsistent styling across similar pages. |
| **Low** | Minor polish issues with no functional impact. | Typos, minor spacing/alignment drift, leftover placeholder text ("Lorem ipsum"), missing favicon, leftover debug console logs, subtle contrast issues still passing WCAG. |

## Category

| Category | Scope | Signals & Examples |
| --- | --- | --- |
| **Functional** | Features fail to behave as expected. | Unresponsive buttons/links, broken form submission, incomplete multi-step flows, wrong data displayed, partially working features. |
| **Visual** | Visual presentation and layout defects. | Overlapping elements, broken grids/images/media, styling inconsistencies, responsive failures, z-index clipping, text overflow or truncation. |
| **Accessibility** | Barriers for users with disabilities. | Missing alt text, color contrast failing WCAG AA, keyboard-unreachable controls, missing form labels or ARIA, unclear/missing focus indicators, screen reader incompatibilities. |
| **Console** | Errors or noise surfaced in JS console/network. | Uncaught exceptions, unhandled promise rejections, 4xx/5xx network errors, CORS errors, deprecation or mixed-content warnings, excessive `console.log` output. |
| **UX** | Works functionally, but the experience is poor. | Confusing navigation/IA, missing loading indicators or post-action feedback, inconsistent interaction patterns, missing confirmation on destructive actions, unhelpful error messages. |
| **Content** | Text, media, or information defects. | Typos/grammar, placeholder text in production, outdated or missing sections, dead external links, incorrect or misleading labels. |
