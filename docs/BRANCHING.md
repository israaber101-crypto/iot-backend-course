# Branching strategy

## Branch map

```
main  ────────────────────────────────────────────────────────────►
        ▲   merge          ▲   merge          ▲   merge
        │                  │                  │
prep/week-01 ──────────►  prep/week-02 ──►  prep/week-03 ──► ...

solutions ──────────────────────────────────────────────────────────►
  (solution code only, never merges to main)

student/alice/week-01 ──► PR to main
student/bob/week-01   ──► PR to main
student/alice/week-02 ──► PR to main
```

## Branch naming

| Pattern | Example | Created by |
|---|---|---|
| `main` | `main` | Initial setup |
| `solutions` | `solutions` | Teachers |
| `prep/week-XX` | `prep/week-03` | Teachers (deleted after merge) |
| `student/USERNAME/week-XX` | `student/alice/week-02` | Students |

## Rules

- `main` is always student-safe: no solution code, no secrets
- `solutions` is never merged into any other branch
- Prep branches are deleted after merging to `main`
- Students never push directly to `main` — only via PR
- Tags mark each release: `week-01-release`, `week-02-release`, ...
