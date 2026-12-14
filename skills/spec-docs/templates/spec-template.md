# Spec Template

Copy the skeleton below for a new feature spec. Omit sections that do not apply; see `SKILL.md` for guidance and rules.

## Skeleton

```markdown
Status: draft | active | deprecated

# <Feature name>

## Overview
<1-2 paragraphs: what the feature does in plain language, no implementation detail.>

## Key behaviors
- <Guarantee or deliberate non-goal - brief rationale (1-2 lines).>
- <Key edge case or boundary.>

## External contracts
- <API / CLI / config / UI contract shape and guarantees.>

## Diagrams
<Optional ASCII or Mermaid data flow or state transition diagram.>

## See also
- `./tests/<test-file>` - <behaviors covered.>
```

## Example

```markdown
Status: active

# Connection retry

## Overview
Failed network requests are retried with exponential backoff before surfacing an error to the user. Applies to all outbound API calls in the client.

## Key behaviors
- Retries up to 4 times, doubling the wait from 500ms, balancing recoverability against perceived latency.
- Does not retry on 4xx responses - client errors are not transient failures.
- Adds jitter to each wait to prevent thundering herd retries against a recovering endpoint.

## External contracts
- `request(url, options)` accepts optional `retries` (default 4) and `retryOn` predicate (default: 5xx and network errors).
- On exhaustion, rejects with the last error; `attempts` reports total tries made.

## Diagrams

    attempt 1 --fail--> wait 500ms +/- jitter
        v
    attempt 2 --fail--> wait 1000ms +/- jitter
        v
    attempt 3 --fail--> wait 2000ms +/- jitter
        v
    attempt 4 --fail--> reject with last error + { attempts: 4 }

## See also
- `./tests/retry.test.ts` - backoff timing, jitter bounds, 4xx non-retry, exhaustion reporting.
```
