<!--
Distilled from: https://github.com/typicode/json-server/blob/main/README.md (v1, fetched 2026-12-12)
-->

# json-server v1 Quick Reference

## Starting the Server & Static Files

```bash
npx --yes json-server db.json
```

- Listens on `http://localhost:3000` by default (`--port 3001` to override).
- Automatically serves `./public` as static files (`public/index.html` → `http://localhost:3000/`).
- Extra static folders: `npx json-server db.json -s ./static`.

## REST Routes

- **Array resources** (e.g. `"issues": [...]`): `GET /issues`, `GET /issues/:id`, `POST /issues`, `PUT /issues/:id`, `PATCH /issues/:id`, `DELETE /issues/:id`.
- **Object resources** (e.g. `"profile": {...}`): `GET /profile`, `PUT /profile`, `PATCH /profile`.
- **Cascade delete dependents:** `DELETE /posts/1?_dependent=comments`.

## Query Operators (`field:operator=value`)

| Operator | Meaning | Example |
| --- | --- | --- |
| *(none)* / `:eq` | Equal | `/posts?status=open` or `/posts?title:eq=Hello` |
| `:ne` | Not equal | `/posts?status:ne=closed` |
| `:lt`, `:lte` | Less than (or equal) | `/posts?views:lt=100` |
| `:gt`, `:gte` | Greater than (or equal) | `/posts?views:gt=100` |
| `:in` | In comma-separated list | `/posts?id:in=1,2,3` |
| `:contains` | Case-insensitive substring | `/posts?title:contains=auth` |
| `:startsWith` | Case-insensitive prefix | `/posts?title:startsWith=fix` |
| `:endsWith` | Case-insensitive suffix | `/posts?title:endsWith=bug` |

Dot notation works on nested objects (e.g. `/posts?author.name:eq=ada`).

## Sorting, Pagination, Relations & `_where`

- **Sort:** `GET /posts?_sort=title`, descending with `-`: `GET /posts?_sort=-views`, multi-field: `GET /posts?_sort=priority,-createdAt`.
- **Pagination:** `GET /posts?_page=1&_per_page=10` (`_per_page` defaults to `10`). Returns `{ first, prev, next, last, pages, items, data: [...] }` (not a bare array).
- **Relations:** `GET /posts?_embed=comments` or `GET /comments?_embed=post`.
- **Complex filter (`_where`):** JSON object overriding normal query params when valid:
  `GET /posts?_where={"or":[{"views":{"gt":100}},{"status":{"eq":"open"}}]}`

## v0 → v1 Breaking Changes (Do Not Use v0 Syntax)

- **No `--watch`:** File watching is automatic; passing `--watch` is obsolete.
- **String IDs only:** `id` is always a string and auto-generated if omitted on `POST`.
- **No `--delay`:** Removed; use browser DevTools network throttling instead.
- **`_per_page` replaces `_limit`:** Always pair `_page` with `_per_page`.
- **`_embed` replaces `_expand`:** Use `_embed` for both parent and child relations.
- **Operator syntax changed:** Use `field:gt=10` (colon), not v0's `field_gte=10` (underscore) or `q=` full-text search (use `field:contains=`).
