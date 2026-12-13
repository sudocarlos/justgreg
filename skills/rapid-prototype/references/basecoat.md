<!--
Vendored from upstream Basecoat sources:
- Skill: https://github.com/hunvreus/basecoat/blob/main/skills/basecoat/SKILL.md
  Commit: ac4dee1c425a34ccac51cf88a46cda2d33043df4 (2026-12-06)
- Index: https://basecoatui.com/llms.txt (fetched 2026-12-12)
Refresh by re-fetching both URLs and replacing the sections below.
-->

# Basecoat Reference (Vendored)

## Official Basecoat Skill (Verbatim)

> Upstream: `https://github.com/hunvreus/basecoat/blob/main/skills/basecoat/SKILL.md`

# Using Basecoat

Check the project's installed `basecoat-css` version or CDN URL, active style pack, and script imports. Follow the setup already used by neighboring templates.

Find the component in [the Markdown index](https://basecoatui.com/llms.txt). Fetch its linked page and start with the HTML under **Usage** or the closest example. Basecoat components use semantic HTML. Keep the documented element order, classes, roles, and ARIA attributes. When repeating an example, give each instance unique IDs and update its labels and control references.

For behavior, check the component's JavaScript instructions. CSS-only components need just the stylesheet. If the project loads individual scripts, load the Basecoat runtime once before those scripts. If it loads the all-in-one bundle, check what it already includes. Chart uses Chart.js and the opt-in Chart helper. Calendar and Date Picker use Flatpickr and the opt-in Date Picker helper.

For Jinja or Nunjucks projects that already use Basecoat macros, look up the component in [Templates](https://basecoatui.com/templates.md). If the installed release differs from the current site, confirm markup and exports against the installed package or its matching repository tag.

---

## Basecoat Component Index (`llms.txt`, Verbatim)

> Upstream: `https://basecoatui.com/llms.txt`

# Basecoat

> Basecoat provides shadcn/ui-style components in semantic HTML, Tailwind CSS, and vanilla JavaScript.

Start with the [agent setup and prompt](https://basecoatui.com/installation.md#using-basecoat-with-ai) or install the [Basecoat skill](https://basecoatui.com/.well-known/agent-skills/basecoat/SKILL.md) (`npx skills add hunvreus/basecoat --skill basecoat`), then fetch only the component pages you need. The [full Markdown reference](https://basecoatui.com/llms-full.txt) contains all pages.

## Key rules

- **Basecoat 1.x API:** Use root classes with `data-variant` and `data-size` attributes — not legacy v0 classes (`btn-outline`, `btn-sm`, `badge-secondary`).
- **Tailwind v4 + one standalone style bundle:** Import `tailwindcss` and one bundle (`vega`, `nova`, `maia`, `lyra`, `mira`, `luma`, `sera`, or `rhea`). Never layer two style bundles.
- **Semantic HTML + vanilla JS (no React):** No Radix, Base UI, `asChild`, or `data-slot`. Preserve documented elements, roles, and ARIA attributes.
- **Scripts:** `all.min.js` covers core interactive components. `chart.js` (requires Chart.js) and `date-picker.js` (requires Flatpickr) are separate opt-in scripts.

## Docs

### Getting started

- [Introduction](https://basecoatui.com/introduction.md): Overview of Basecoat: shadcn/ui-style components in semantic HTML, Tailwind CSS, and vanilla JavaScript.
- [Installation](https://basecoatui.com/installation.md): Install Basecoat via CDN or npm, load style bundles and component scripts, and set up AI agents.
- [Customization](https://basecoatui.com/customization.md): Choose a style pack, override theme tokens and fonts, or build a custom style pack on Basecoat base.
- [Templates](https://basecoatui.com/templates.md): Reusable Jinja and Nunjucks macros for interactive Basecoat components.

### Components

- [Accordion](https://basecoatui.com/components/accordion.md): A vertically stacked set of interactive headings that each reveal a section of content.
- [Alert](https://basecoatui.com/components/alert.md): Displays a callout for important user attention with optional icon, title, description, and actions.
- [Alert Dialog](https://basecoatui.com/components/alert-dialog.md): A modal dialog that interrupts the user with important content and expects a response.
- [Aspect Ratio](https://basecoatui.com/components/aspect-ratio.md): Display content at a fixed width-to-height ratio using Tailwind utilities.
- [Attachment](https://basecoatui.com/components/attachment.md): Display files, image previews, upload states, and file actions.
- [Avatar](https://basecoatui.com/components/avatar.md): An image element with a fallback for representing the user, including avatar groups and badges.
- [Badge](https://basecoatui.com/components/badge.md): Displays a small status label, count, or category pill.
- [Breadcrumb](https://basecoatui.com/components/breadcrumb.md): Displays the path to the current resource using a hierarchy of links.
- [Bubble](https://basecoatui.com/components/bubble.md): Display conversation content with message bubbles, reactions, and optional actions.
- [Button](https://basecoatui.com/components/button.md): Displays a button or link styled as a button with variants and sizes.
- [Button Group](https://basecoatui.com/components/button-group.md): Groups related buttons, inputs, or menus with shared borders and spacing.
- [Calendar](https://basecoatui.com/components/calendar.md): Select a day or a date range using a keyboard-accessible calendar.
- [Card](https://basecoatui.com/components/card.md): Displays a card container with optional header, content, and footer.
- [Carousel](https://basecoatui.com/components/carousel.md): A scrollable list with snap-aligned slides and optional previous/next buttons.
- [Chart](https://basecoatui.com/components/chart.md): Use Chart.js with Basecoat defaults for themed colors, tooltips, and legends.
- [Checkbox](https://basecoatui.com/components/checkbox.md): A native checkbox control styled for forms and grouped choices.
- [Code Block](https://basecoatui.com/components/code-block.md): Display code and terminal output with an optional header, line numbers, and copy button.
- [Collapsible](https://basecoatui.com/components/collapsible.md): A disclosure that expands to reveal additional content.
- [Combobox](https://basecoatui.com/components/combobox.md): Autocomplete input and searchable listbox supporting single and multiple selection.
- [Command](https://basecoatui.com/components/command.md): Fast, composable command menu for filtering and running actions.
- [Context Menu](https://basecoatui.com/components/context-menu.md): Opens a menu at the pointer or beside a keyboard-focused target.
- [Data Table](https://basecoatui.com/components/data-table.md): Filter payments by email, sort the results, and select rows across pages.
- [Date Picker](https://basecoatui.com/components/date-picker.md): Choose a date or a range from a calendar in a popover.
- [Dialog](https://basecoatui.com/components/dialog.md): A modal window built on the native HTML dialog element.
- [Direction](https://basecoatui.com/components/direction.md): Set text direction with the native dir attribute.
- [Drawer](https://basecoatui.com/components/drawer.md): A modal drawer panel that slides in from any edge using the native dialog element.
- [Dropdown Menu](https://basecoatui.com/components/dropdown-menu.md): Displays a menu of actions, links, checkboxes, or radio options triggered by a button.
- [Empty](https://basecoatui.com/components/empty.md): Displays an empty state placeholder with optional icon, heading, description, and actions.
- [Field](https://basecoatui.com/components/field.md): Combines labels, form controls, descriptions, and validation errors into accessible form layouts.
- [Hover Card](https://basecoatui.com/components/hover-card.md): Preview the content available behind a link.
- [Input](https://basecoatui.com/components/input.md): Displays a native form text input field.
- [Input Group](https://basecoatui.com/components/input-group.md): Pairs inputs or textareas with inline or block addons, icons, buttons, and text.
- [Input OTP](https://basecoatui.com/components/input-otp.md): A single native input presented as a group of one-time-code slots.
- [Item](https://basecoatui.com/components/item.md): Flexible list row for displaying media, titles, descriptions, and trailing actions.
- [Kbd](https://basecoatui.com/components/kbd.md): Displays keyboard keys and shortcut combinations.
- [Label](https://basecoatui.com/components/label.md): Renders an accessible label associated with a form control.
- [Marker](https://basecoatui.com/components/marker.md): Display an inline status, note, bordered row, or labeled separator.
- [Menubar](https://basecoatui.com/components/menubar.md): A row of application menus with a single Tab stop.
- [Message](https://basecoatui.com/components/message.md): A conversation turn with optional sender, avatar, attachments, and actions.
- [Message Scroller](https://basecoatui.com/components/message-scroller.md): Keep a conversation readable while responses stream or older messages load.
- [Native Select](https://basecoatui.com/components/native-select.md): A styled native HTML select element for simple dropdown choices.
- [Navigation Menu](https://basecoatui.com/components/navigation-menu.md): A collection of links for navigating websites.
- [Pagination](https://basecoatui.com/components/pagination.md): Pagination pattern composed with Basecoat buttons and semantic navigation markup.
- [Popover](https://basecoatui.com/components/popover.md): Displays floating rich content anchored to a trigger button.
- [Progress](https://basecoatui.com/components/progress.md): Displays an indicator showing the completion progress of a task.
- [Questionnaire](https://basecoatui.com/components/questionnaire.md): Guide someone through a short form, one question at a time.
- [Radio Group](https://basecoatui.com/components/radio-group.md): A set of mutually exclusive radio buttons built on native radio inputs.
- [Resizable](https://basecoatui.com/components/resizable.md): Two panels separated by a handle you can drag or adjust with the keyboard.
- [Scroll Area](https://basecoatui.com/components/scroll-area.md): Style the native scrollbar on an element with overflowing content.
- [Select](https://basecoatui.com/components/select.md): Displays a custom listbox of options triggered by a button with native form submission.
- [Separator](https://basecoatui.com/components/separator.md): Visual horizontal or vertical divider composed with Tailwind utilities.
- [Sheet](https://basecoatui.com/components/sheet.md): A modal panel for viewing or editing information alongside the current page.
- [Sidebar](https://basecoatui.com/components/sidebar.md): A responsive navigation sidebar with mobile overlay behavior and collapsible submenus.
- [Skeleton](https://basecoatui.com/components/skeleton.md): Use to show a placeholder while content is loading.
- [Slider](https://basecoatui.com/components/slider.md): A styled native range input where the user selects a value from within a given range.
- [Spinner](https://basecoatui.com/components/spinner.md): Animated loading indicator composed with an SVG icon and Tailwind utilities.
- [Switch](https://basecoatui.com/components/switch.md): A control that allows the user to toggle between checked and unchecked states.
- [Table](https://basecoatui.com/components/table.md): A responsive styled HTML table with header, body, footer, and caption support.
- [Tabs](https://basecoatui.com/components/tabs.md): A set of layered sections of content displayed one tab panel at a time.
- [Textarea](https://basecoatui.com/components/textarea.md): Displays a styled multi-line form textarea.
- [Theme Switcher](https://basecoatui.com/components/theme-switcher.md): Toggles light and dark color schemes with persistent preference and system fallback.
- [Toast](https://basecoatui.com/components/toast.md): A short notification for an action, status update, or asynchronous task.
- [Toggle](https://basecoatui.com/components/toggle.md): A checkbox styled as a toggle button.
- [Toggle Group](https://basecoatui.com/components/toggle-group.md): A set of related choices styled as toggle buttons.
- [Tooltip](https://basecoatui.com/components/tooltip.md): CSS-only popup hint displayed on hover or keyboard focus.
- [Trace](https://basecoatui.com/components/trace.md): Show the steps in an agent’s turn, with optional status, timing, and expandable output.
- [Typography](https://basecoatui.com/typeset.md): Opt-in typography styles for rendered Markdown and rich prose content.

### Utilities

- [Transition Details](https://basecoatui.com/utils/transition-details.md): Animate the height of a native disclosure when it opens or closes.
- [Scrollbar](https://basecoatui.com/utils/scrollbar.md): Themed native scrollbar utility with standard and thin variants.
- [Scroll Fade](https://basecoatui.com/utils/scroll-fade.md): Fade the edge of a scrollable region when more content lies beyond it.
- [Shimmer](https://basecoatui.com/utils/shimmer.md): Sweep a highlight across text to indicate ongoing work.
