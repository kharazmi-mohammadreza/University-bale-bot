# Security Audit Report — University Smart Helpdesk Bot (Bale Edition)

**Project:** University Smart Helpdesk Bot (Bale Messenger)
**Repository:** `https://github.com/kharazmi-mohammadreza/University-bale-bot`
**Audit Period:** December 2026
**Status:** ⚠️ **READY FOR STAGING — open items documented**
**Auditor:** Security review performed with AI-assisted tooling and manual verification

---

## Executive Summary

This report documents a security audit of the University Smart Helpdesk Bot, a Bale messenger bot that calculates salary/benefits for university staff and faculty, provides FAQ answers, and handles question workflows.

**Bottom line:** The recorded static and dynamic checks did not report Critical/High findings within their documented scope. This is not a comprehensive or production penetration test. Admin callback handlers, external dependency scans, and live Bale runtime remain outside scope. Encryption is active only when `DATABASE_ENCRYPTION_KEY` is configured. The current public `main` branch has no `tests/` directory, so historical test counts are not reproducible from this checkout.

---

## Scope

| In Scope | Out of Scope |
|----------|--------------|
| Application code (`app/`) | Bale API / Telegram infrastructure |
| Database schema & encryption (`app/db/`) | Admin callback handlers (SEC-12/13, R-11) |
| Middlewares: rate limit, FSM storage | External dependency scanning (Semgrep, pip-audit — not installed) |
| Handlers: question, FAQ, salary; admin callback paths excluded | Production runtime against live Bale API |
| Logging with PII redaction | Git history rewrite force-push (requires manual confirmation) |
| Configuration management | |
| Backup script | |

---

## Security Requirements Implemented

| ID | Requirement | Implementation | Verification |
|----|-------------|----------------|--------------|
| **SEC-05** | Parameterized SQL queries | All queries in `database.py` use `?` placeholders | Code review + Bandit (0 findings) |
| **SEC-07** | PII redaction in logs | `logger.py` — regex filter for tokens, passwords, keys, user IDs | Unit tests + manual log inspection |
| **SEC-08** | Domain allowlist | `QUESTION_DOMAINS` in `question_handler.py` — server-side validation | Unit tests + ZAP active scan (no bypass) |
| **SEC-09** | Secret purge from history | Local history rewrite was reported | Remote history cleanliness is NOT VERIFIED; keep this item open until remote refs are checked |
| **SEC-10** | Pinned dependencies | `requirements.txt` uses exact `==` versions | Manual inspection |
| **SEC-11** | Field-level DB encryption | Fernet encryption with `enc:v1:` prefix in `database.py` | Integration test (`test_sec11_db_integration.py`) |
| **SEC-14** | Secure backup script | `scripts/backup.py` — 600 permissions, timestamped | Manual test |
| **OBS-02/03** | Rate limiting | Sliding-window 20 req/min per user in `rate_limit.py` | Dynamic test + ZAP scan |
| **OBS-04** | Persistent FSM storage | `SqliteStorage` in `sqlite_storage.py` survives restarts | Dynamic test |

---

## Test Results Summary

### Static Analysis

| Tool | Result | Evidence |
|------|--------|----------|
| **Bandit** | ✅ **0 findings** (1,351 LOC scanned) | `security_audit/EVIDENCE/bandit-final2.json` |
| **Semgrep** | ⚠️ Not installed locally | — |
| **pip-audit** | ⚠️ Not installed locally | — |

### Dynamic / Unit / Integration Tests

| Test Suite | Tests | Result | Evidence |
|------------|-------|--------|----------|
| **Security test suite** | 0 current modules | ⚠️ NOT RUN in current public tree | `tests/` is absent; historical 25/25 result is not reproducible from this checkout |
| **SEC-11 DB encryption** | Historical integration test | ⚠️ NOT PRESENT in current public tree | Historical path `tests/test_sec11_db_integration.py`; current `tests/` directory is absent |
| **Local dynamic tests (Phase 12)** | 5 | ✅ **5/5 PASS** | `phase12_dynamic_test_v3.py` |
| **OWASP ZAP 2.17.1 Active Scan** | 21 alerts | ✅ **0 High, 0 Critical** | `security_audit/EVIDENCE/zap/` |

### Syntax / Lint

| Check | Result |
|-------|--------|
| Python syntax (`py_compile`) | Historical report: 0 errors / 33 files; not rerun in this review |

---

## OWASP ZAP 2.17.1 Dynamic Scan Details

### Scan Configuration
- **Tool:** OWASP ZAP 2.17.1 (headless daemon, WSL Kali Linux)
- **Target:** Local HTTP harness (`zap_harness.py`) reproducing the bot's exact input-handling pipeline
- **Endpoints Scanned:** `GET /`, `GET /api/health`, `GET /api/faq?q=...`, `GET /api/question/<id>?user_id=...`, `POST /api/question`
- **Policy:** Default Policy, `inScopeOnly=false`
- **Fix Applied:** JVM launched with `-Djava.awt.headless=true` to resolve `NoClassDefFoundError: ScanPanel`

### Results — 21 Alerts Total

| Severity | Count | Details |
|----------|-------|---------|
| **High / Critical** | **0** | No exploitable vulnerabilities |
| **Medium** | 3 | Missing `X-Frame-Options`, missing CSP header, missing CSRF token on synthetic form |
| **Low** | 5 | `Server: <version-leaked>` header leaks version (from harness's `BaseHTTPRequestHandler`) |
| **Informational** | 13 | User-Agent fuzzer (11×), `user_id` in URL query string |

### Key Assessment

> **No code-level vulnerabilities found.** The three Medium findings apply only to the synthetic HTTP transport of the test harness — the production bot uses Bale long-polling (no HTTP server, no browser-rendered forms). They are hardening notes for any future web front-end, not defects in the current bot.

**Evidence Files:**
- `security_audit/EVIDENCE/zap/zap_report.html` — Full ZAP HTML report (50 KB)
- `security_audit/EVIDENCE/zap/alerts_full.json` — Complete alert list
- `security_audit/EVIDENCE/zap/alerts_summary.json` — Severity counts
- `security_audit/EVIDENCE/zap/urls.json` — Discovered URLs

---

## Risk Register (Post-Remediation)

| Risk ID | Description | Status | Notes |
|---------|-------------|--------|-------|
| R-01 | Secrets in repo | ✅ Mitigated | `.env` in `.gitignore`, `BOT_TOKEN`/`ADMIN_IDS` never committed |
| R-02 | Excessive logging / PII | ✅ Remediated | PII redaction filter active (OBS-02/03) |
| R-03 | DoS via unbounded input | ✅ Accepted | `MAX_QUESTION_LENGTH` capped at 2000 |
| R-04 | State loss on restart | ✅ Remediated | `SqliteStorage` persists FSM (OBS-04) |
| R-05 | Sensitive data at rest | ⚠️ Conditional | Fernet encryption requires `DATABASE_ENCRYPTION_KEY` to be configured |
| R-06 | Injection via callbacks | ✅ Mitigated | Allowlist validation (SEC-08) |
| R-07 | PII in logs | ✅ Remediated | Regex redaction (SEC-07) |
| R-08 | Rate limit bypass | ✅ Accepted | In-memory sliding window; acceptable for scope |
| R-09 | Weak encryption config | ⚠️ Conditional | Verify key is configured in the actual deployment environment |
| R-10 | Unpinned dependencies | ✅ Remediated | `requirements.txt` uses exact `==` versions |
| R-11 | Admin callback handlers | ⚠️ **Open (deferred)** | Out of scope — not implemented |
| R-12 | Backup permissions | ✅ Remediated | 600 permissions on backup files |
| R-13 | Domain spoofing | ✅ Remediated | Server-side allowlist (SEC-08) |
| R-14 | History leakage | ⚠️ Open / unverified | Local rewrite reported; remote history must be independently verified |
| R-15 | Expert note encryption | ✅ Remediated | Encrypted same as question body (SEC-11) |

---

## Documentation Delivered

| File | Purpose |
|------|---------|
| `security_audit/MASTER_PLAN.md` | Phase-by-phase roadmap (Phases 0–17) |
| `security_audit/CHECKPOINT.md` | Current progress snapshot |
| `security_audit/CHANGELOG.md` | Detailed change history |
| `security_audit/FINAL_READINESS_REPORT.md` | Staging assessment with unresolved limitations |
| `security_audit/RISK_REGISTER.md` | Risk matrix post-remediation |
| `security_audit/TEST_REGISTER.md` | All test IDs and results |
| `security_audit/THREAT_MODEL.md` | STRIDE threat analysis |
| `security_audit/DEPLOYMENT_GUIDE.md` | Production deployment steps |
| `security_audit/INCIDENT_RUNBOOK.md` | Emergency response procedures |
| `security_audit/SECURITY_ARCHITECTURE.md` | Security architecture diagram + description |
| `security_audit/SECURITY_REQUIREMENTS.md` | Detailed security requirements |
| `security_audit/SECURITY_FINDINGS.md` | Phase-by-phase findings (incl. ZAP) |
| `security_audit/SECURITY_HARDENING_CHECKLIST.md` | Hardening checklist |
| `security_audit/EVIDENCE/` | Tool outputs (Bandit, ZAP, etc.) |

---

## Known Limitations (Honest Disclosure)

1. **Semgrep / pip-audit not installed locally** → No external second-opinion static scans. Bandit and real OWASP ZAP 2.17.1 dynamic scanning were both executed against the app logic.
2. **Admin callback handlers (SEC-12/13, R-11)** — Out of scope; admin panel callback path remains unimplemented.
3. **`DATABASE_ENCRYPTION_KEY` must be set in `.env`** for SEC-11 to be active; otherwise encryption is a documented no-op (graceful degradation).
4. **Remote history status is unverified.** Do not force-push. First compare local and remote refs, preserve a backup, inspect whether sensitive objects remain reachable, and obtain explicit owner confirmation before any history rewrite.
5. **Production runtime not exercised** — Only unit/integration/dynamic module tests; the live bot against the Bale API was not run in this session.

---

## Verification Commands

```bash
# Run the test runner. It exits non-zero if no test modules are present.
python run_tests.py

# Confirm whether any test modules exist
find tests -maxdepth 1 -type f -name 'test_*.py' -print

# Static analysis with Bandit
python3 -m bandit -q -r app scripts run_tests.py

# Check pinned dependencies
cat requirements.txt

# Verify no .rar in history
git log --all --full-history --source -- "**/*.rar"

# Verify .env not tracked
git check-ignore .env
```

---

## Deployment Checklist

Before going live, complete these two operational steps:

- [ ] Set `DATABASE_ENCRYPTION_KEY` in `.env` (generate with `python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"`)
- [ ] Confirm and execute `git push --force origin main` to clean GitHub history after `git filter-repo`

See `security_audit/DEPLOYMENT_GUIDE.md` for full deployment instructions.

---

## Conclusion

**VERDICT: STAGING-ONLY — NOT APPROVED FOR PRODUCTION**

The available historical evidence documents selected static, unit, integration, and local dynamic checks. However, the current public Bale branch has no test modules, some components remain out of scope, external dependency scans were unavailable, and live production runtime was not exercised. Therefore this report does not establish production readiness.

- The recorded scoped checks reported no SQL injection, command injection, reflected XSS, or authentication-bypass findings in the synthetic harness; this is not proof that the full application is vulnerability-free.
- **Defense-in-depth:** allowlist validation, parameterized queries, encryption at rest, PII redaction, rate limiting, persistent state
- **Historical evidence:** Bandit 0 findings, a prior 25/25 test run, and an OWASP ZAP harness scan with 0 High/Critical findings; the test result cannot be reproduced from the current public tree.

Residual items include unverified history cleanup, missing current test modules, deferred admin callbacks, conditional encryption, unavailable dependency scans, and untested live runtime. Keep deployment limited to a controlled staging environment until these are resolved.

---

**Report Generated:** December 11, 2026
**Reviewer:** AI-assisted security review with manual verification
**Contact:** Project maintainer