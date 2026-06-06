# AGENTS.md

## Cursor Cloud specific instructions

### What this repo is

`cricdata` is a **Python client library** (not a web app). There are no local servers, databases, or Docker services to start. End-to-end validation means installing the package and calling it against live external APIs (ESPNCricinfo, ESPN, Statsguru).

### Prerequisites

- Python 3.10+ (3.12 is available in the Cloud VM)
- Outbound HTTPS to `www.espncricinfo.com`, `site.web.api.espn.com`, and `stats.espncricinfo.com`

No environment variables or API keys are required.

### Install

```bash
pip install -e .
```

### Verify (smoke test)

```bash
python3 -c "
from cricdata import CricinfoClient
ci = CricinfoClient()
print(len(ci.live_matches()), 'matches')
print(ci.search_players('Virat Kohli', limit=1)[0]['displayName'])
print(ci.team_career_stats(6, fmt='test')['summary']['Mat'], 'Tests played')
"
```

### Build

```bash
pip install build
python3 -m build
```

Artifacts land in `dist/`.

### Lint / tests

This repo has **no configured linter, type checker, or test suite** (no `tests/`, no `ruff.toml`, no CI workflows). For a quick syntax check:

```bash
python3 -m compileall -q cricdata
```

### Gotchas

- `curl_cffi` uses browser TLS impersonation (`impersonate="chrome"` by default) because ESPNCricinfo blocks standard Python TLS fingerprints.
- `pip install` may warn that `~/.local/bin` is not on PATH; this does not affect `import cricdata`.
- `match_weather()` may call Open-Meteo as a fallback; most other methods only need ESPNCricinfo/ESPN endpoints.
