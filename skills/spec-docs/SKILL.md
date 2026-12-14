---
name: spec-docs
description: Write and maintain per-feature spec docs that explain what a feature does and why, plus tests under ./tests that encode input/output expectations and verify continued functioning. Use when implementing or modifying a non-trivial feature so humans and agents can understand behavior without reading the implementation code. Skip for trivial edits, renames, formatting, or throwaway scripts; for repo-wide conventions use contributing-doc.
---

# Spec Docs

Spec docs explain **what a feature does and why it behaves that way**, so a reader - human or agent - can understand it without reverse-engineering the implementation. Tests in `./tests` **encode expectations** (inputs - outputs) and **verify** the feature and project keep working. The two reinforce each other: the spec captures intent, the tests capture behavior.

Always pair with `plan-workflow` (spec writing rides along with implementation) and `contributing-doc` (repo-wide conventions, not per-feature behavior).

## Where docs live

- Default: one spec per feature in `docs/specs/`, with an index at `docs/specs/README.md` listing each spec with a one-line summary and a link.
- If the repo already co-locates docs beside code, follow that convention instead.
- One spec per **feature**, not per file - files are implementation detail.
- Keep the index short: one line per feature, current status. It is the deterministic entry point for a new reader.

## Spec structure

Follow `templates/spec-template.md` (relative to this skill) and omit sections that do not apply rather than leaving them empty. Put `Status: draft | active | deprecated` on line 1.

What a spec deliberately does **not** contain:
- No "current state / next steps" — that belongs in the issue tracker.
- No verbatim code restatements (type signatures, full function listings).
- No rote restating of conventions already in `CONTRIBUTING.md` — link to them.

A spec documents **intent and contracts**, not implementation mechanics.

## Tests (`./tests`)

- Default location: `./tests` at the repo root, mirroring the module layout of the source. If the project already has a test convention (e.g. `tests/` + pytest, Rust `#[test]`), follow it rather than relocating.
- Tests do two things, and both matter:
  1. **Expectations** - name tests after the behavior or contract they verify (`renders error when input is empty`, not `test1`) so the file reads like a spec on its own. Design cases to make the I/O obvious at a glance.
  2. **Verification** - running them confirms the system still meets the expectation.
- Cover the layers the project needs: unit (pure logic), integration (components together), end-to-end (user-facing flows, lighter). Match existing conventions before inventing structure.
- Every key behavior the spec claims should be testable, and ideally tested. If a contract isn't worth a test, question whether it belongs in the spec.
- Tests should run **offline by default** — stub or fake external network calls and never read real `.env` files or live user accounts.

## Spec - test alignment

- Update the spec and tests in the same commit/PR when behavior changes (use `docs:` per `conventional-commits` for spec-only updates).
- When spec and tests disagree, **tests are the source of truth for what happens**; **the spec is the source of truth for what should happen and why**. Reconcile deliberately — decide which is right, then update the other.
- Describe current behavior first; label aspirational changes separately. Deprecate or delete specs when features are removed so `code-review` can verify spec-code-test consistency.
