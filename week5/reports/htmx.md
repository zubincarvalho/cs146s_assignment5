# Agent-Readiness Report: bigskysoftware/htmx

> Manual audit following Droid's `/readiness-report` rubric (81 criteria). See writeup for method.

# Level
Level 2 by Droid's pass-rate bands: 27.3% over 55 scored criteria (26 skipped). Under the docs' gated rule (>=80% of each lower level) it is Level 1.

# Applications
1. . - htmx library: src/htmx.js plus browser test suite and www/ site

# Criteria

**Style & Validation** (2/6 = 33%)
- Linter configured (L1, app): 1/1 - eslint-config-standard + eslint-plugin-mocha in package.json eslintConfig; `npm run lint` runs in `npm test`
- Type checker (L1, app): 1/1 - `npm run types-check` = tsc --checkJs over src/htmx.js (JSDoc types), part of `npm test`
- Formatter (L1, app): 0/1 - No Prettier; `npm run format` is just `eslint --fix` (ambiguous, so fail)
- Pre-commit hooks (L2, app): 0/1 - No husky/lint-staged
- Strict typing (L2, app): 0/1 - tsc --checkJs without --strict
- Naming consistency (L3, app): 0/1 - eslint `camelcase` explicitly set to 0 in package.json

**Build System** (2/7 = 29%)
- Build command documented (L2, repo): 0/1 - README documents `npm install` + `npx serve`, but never the build (`npm run dist`) or `npm test`
- Dependencies pinned (L2, repo): 1/1 - package-lock.json committed
- VCS CLI tools (L2, repo): 0/1 - `gh` not installed on the auditing machine
- Automated PR review (L2, repo): skipped - skipped: gh CLI not installed/authenticated and no file-based evidence
- Agentic development (L3, repo): 1/1 - Last 100 commits include `Co-Authored-By: Claude Opus` trailers
- Fast CI feedback (L4, repo): skipped - skipped: gh CLI not installed/authenticated and no file-based evidence
- Build performance tracking (L4, repo): skipped - skipped: gh CLI not installed/authenticated and no file-based evidence
- Deployment frequency (L4, repo): skipped - skipped: gh CLI not installed/authenticated and no file-based evidence
- Feature flag infrastructure (L4, repo): 0/1 - htmx.config options are user settings, not flags
- Release notes automation (L3, repo): 0/1 - CHANGELOG.md is hand-written
- Progressive rollout (L4, repo): skipped - Not an infra repo
- Rollback automation (L4, repo): skipped - Not an infra repo
- Monorepo tooling (L2, repo): skipped - Single application
- Version drift detection (L3, repo): skipped - Single application
- Release automation (L3, repo): 0/1 - Release is manual: `npm run dist` (scripts/dist.sh) then npm publish
- Dead feature flag detection (L3, repo): skipped - Prerequisite feature_flag_infrastructure fails

**Testing** (4/7 = 57%)
- Unit tests exist (L1, app): 1/1 - test/attributes (one file per hx-* attribute) and test/core, mocha + chai
- Integration tests exist (L3, app): 0/1 - Tests run in real Chromium via @web/test-runner-playwright, but no playwright.config / e2e dir (ambiguous, so fail)
- Tests runnable locally (L2, app): 1/1 - `npm test` (verified week 4: 868 passed, 3 skipped, ~40 s)
- Test performance tracking (L4, app): 0/1 - No timing reports
- Flaky test detection (L4, app): skipped - skipped: gh CLI not installed/authenticated and no file-based evidence
- Coverage thresholds (L2, app): 0/1 - web-test-runner `coverage: true` but no threshold
- Test naming conventions (L3, app): 1/1 - web-test-runner.config.mjs `files` globs test/attributes/**, test/core/**
- Test isolation (L4, app): 1/1 - web-test-runner runs each file in its own browser page, concurrently by default

**Documentation** (3/8 = 38%)
- README (L1, repo): 1/1 - README.md with install + hacking guide
- AGENTS.md (L2, repo): 0/1 - No AGENTS.md (or CLAUDE.md) at root
- Automated doc generation (L2, repo): 1/1 - `types-generate` emits .d.ts from JSDoc; `web-types-generate` builds IDE metadata from www/ docs
- Skills configured (L3, repo): 0/1 - None
- Documentation freshness (L3, repo): 1/1 - README.md changed 2026-09-22
- Architecture documented (L3, repo): 0/1 - No architecture docs or diagrams for src/htmx.js
- AGENTS.md validation (L4, repo): 0/1 - Prerequisite agents_md fails
- Runbooks documented (L2, repo): 0/1 - None
- API schema docs (L3, app): skipped - Library, no HTTP API

**Dev Environment** (2/3 = 67%)
- Devcontainer (L2, repo): 0/1 - None
- Environment template (L1, repo): 1/1 - CONTRIBUTING.md documents the one env var, CHROME_PATH
- Single command setup (L3, repo): 1/1 - README: `npm install` then `npx serve`
- Local services setup (L2, repo): skipped - No external services
- Devcontainer runnable (L3, repo): skipped - devcontainer CLI not installed
- Database schema (L2, app): skipped - No database

**Code Quality** (1/8 = 12%)
- Large file detection (L3, repo): 0/1 - None; src/htmx.js is a single 5,393-line file
- Tech debt tracking (L3, repo): 0/1 - None
- Cyclomatic complexity (L5, app): 0/1 - None
- Dead code detection (L3, app): 0/1 - eslint no-unused-vars is turned off
- Duplicate code detection (L3, app): 0/1 - None
- Code modularization (L4, app): skipped - Single-file library; module boundaries not meaningful
- N+1 detection (L4, app): skipped - No database
- Heavy dependency detection (L4, app): 0/1 - Ships a browser bundle; dist.sh gzips it but nothing checks size
- Unused dependencies detection (L3, app): 0/1 - None
- Code quality metrics (L4, app): 1/1 - Coverage enabled in web-test-runner config

**Observability** (0/8 = 0%)
- Structured logging (L2, app): 0/1 - Only a pluggable `htmx.logger` hook; no logger module
- Distributed tracing (L3, app): 0/1 - None
- Metrics collection (L3, app): 0/1 - None
- Error tracking (L2, app): 0/1 - None
- Alerting (L3, app): 0/1 - None
- Deployment observability (L4, app): 0/1 - None
- Health checks (L3, app): skipped - Library
- Circuit breakers (L4, app): skipped - Library
- Profiling (L4, app): skipped - Library
- Error-to-insight pipeline (L5, app): 0/1 - None
- Product analytics (L3, app): 0/1 - None

**Security & Governance** (1/8 = 12%)
- Branch protection (L2, repo): skipped - skipped: gh CLI not installed/authenticated and no file-based evidence (needs admin)
- Secret scanning (L3, repo): skipped - skipped: gh CLI not installed/authenticated and no file-based evidence
- CODEOWNERS (L2, repo): 0/1 - None
- Automated security review (L2, repo): skipped - skipped: gh CLI not installed/authenticated and no file-based evidence
- Dependency update automation (L2, repo): 0/1 - None
- Gitignore comprehensive (L1, repo): 0/1 - No .env entry; dist/ is deliberately committed
- Privacy compliance (L4, repo): skipped - Library
- Secrets management (L2, repo): 0/1 - No secrets pattern (CI uses none)
- Issue templates (L2, repo): 0/1 - None (CONTRIBUTING.md: "We don't have an issue template yet")
- Issue labeling system (L2, repo): 0/1 - 24 labels with type (bug, enhancement) and area (extension, website), but no priority
- Backlog health (L4, repo): skipped - skipped: gh CLI not installed/authenticated and no file-based evidence
- PR templates (L2, repo): 1/1 - .github/PULL_REQUEST_TEMPLATE.md
- PII handling (L3, app): skipped - No personal data
- Log scrubbing (L3, app): 0/1 - None
- DAST scanning (L4, app): skipped - Library

# Level breakdown
- Level 1: 5/7 (71%)
- Level 2: 4/19 (21%)
- Level 3: 4/20 (20%)
- Level 4: 2/7 (29%)
- Level 5: 0/2 (0%)

# Action Items
- Add `.env*` (keeping `.env.example`) to .gitignore and add Prettier (`.prettierrc`) so Level 1 criteria pass
- Add AGENTS.md at the root documenting `npm ci`, `npm test`, `npm run format` and `npm run dist`
- Add husky + lint-staged pre-commit hooks running `npm run lint`, and add .github/ISSUE_TEMPLATE/
