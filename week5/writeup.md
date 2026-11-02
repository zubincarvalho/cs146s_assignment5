# Week 5 Write-up

**Repos chosen**, and how they differ:

| Repo | Language | Size | Age / activity |
|---|---|---|---|
| [bigskysoftware/htmx](https://github.com/bigskysoftware/htmx) @ `fa978b2` | JavaScript (JSDoc-typed, `tsc --checkJs`) | Small: 677 tracked files; the library is one 5,393-line file (`src/htmx.js`) | Created 2020 (intercooler.js lineage back to 2013). Active: 2.0.11 released 2026-09-22. Small team led by one maintainer (Big Sky Software). |
| [react/react](https://github.com/react/react) (formerly facebook/react) @ `76baa3b` | JavaScript + Flow, TypeScript and Rust in `compiler/` | Huge: 7,300 tracked files, 40 yarn-workspace packages, 4,384 files under `__tests__/` | Created 2013. Very active (last commit 2026-10-31). Corporate-backed (Meta core team) with many outside contributors. |
| [AUTOMATIC1111/stable-diffusion-webui](https://github.com/AUTOMATIC1111/stable-diffusion-webui) @ `82a973c0` | Python (Gradio/FastAPI app) with a small JS front end | Medium: 315 tracked files, about 213 `.py` | Created 2022 (youngest). **Dormant:** last commit 2024-07-27. Single maintainer (`CODEOWNERS` is `* @AUTOMATIC1111`). |

The set varies language (JS, JS, Python), size (small, huge, medium), age (2013, 2020, 2022),
activity (active, active, dormant) and backing (small team, corporation, one person). It also
splits by kind: two **libraries** and one **locally run server application**. That last
difference turns out to matter most (Part II).

> **Why not yt-dlp?** I first cloned yt-dlp as the Python repo. Its `.NO_AI/README.md` and
> `CONTRIBUTING.md` forbid LLM agents from contributing to the project, and tell agents to
> refuse to interact with the repo. I respected that, deleted the clone, and swapped in
> stable-diffusion-webui. It is a real data point for Part II, though: no readiness
> criterion asks whether a project *accepts* agents at all.

> **Method: how the reports were produced.** I could not run `droid` myself: there is no
> Factory account or API key on this machine, and login is interactive. So I ran the
> rubric by hand, on the same scope Droid uses. Factory's public pages give only example
> criteria. The full rubric comes from a reverse-engineered copy of Droid's
> `/readiness-report` system prompt
> ([gist](https://gist.github.com/V1ki/28339c3e5cdb26dd77a433a3f1940774)): **81 criteria**
> (43 repository-scope, 38 application-scope), each with a level (L1 to L5), a pass rule and
> a skip rule. For each repo I:
> 1. Shallow-cloned the default branch (depth 300) at the commits above.
> 2. Checked every criterion against files, configs, CI workflows, `git log`, and the public
>    GitHub API (labels, repo metadata).
> 3. Recorded a score and a one-line reason for each.
>
> All 243 judgments, with their reasons, are in [`reports/score.py`](reports/score.py).
> Running it regenerates the three raw reports in Droid's output format
> (`reports/{htmx,react,sdwebui}.md`).
>
> Rules I followed exactly as the prompt states them:
> - "If evidence is ambiguous, fail the item."
> - Criteria marked skippable are skipped when their gh-only evidence is unavailable. `gh` is
>   not installed here, which also fails `vcs_cli_tools` for every repo (see Part II).
>
> Two limits:
> - **Runnable tests.** I did not execute the React or stable-diffusion-webui suites;
>   installing their dependencies was out of scope for a static audit. "Tests runnable" for
>   those two is judged from the configs. For htmx it comes from my week 4 run (868 passed).
> - **Variance.** Factory says its own LLM scoring varied by up to 7% between runs before
>   they grounded it on prior reports, so treat my scores as plus or minus a few criteria.
>
> **The two level rules disagree.** Factory's docs say a level unlocks when you pass 80% of
> the previous level's criteria (the "gated" rule). Droid's prompt instead maps the overall
> pass rate to bands: 0–20% is L1, 20–40% L2, 40–60% L3, 60–80% L4, 80–100% L5. The examples
> in Factory's launch post (express L2 at 28%, fastapi L3 at 53%, cockroach L4 at 74%) fit
> the bands, so I report the band level as the headline and give the gated level alongside.


## Part I: Report Results

### Summary

App count (Droid's Phase 2):
- **htmx:** 1 app (the root).
- **stable-diffusion-webui:** 1 app (the root).
- **React:** 3 apps: the runtime packages (`.`), `compiler/`, and
  `packages/react-devtools-extensions`. App-scope criteria are therefore scored out of 3.

| Repo | Maturity level | Blocking the next level | Pillar scores |
|---|---|---|---|
| htmx | **Level 2** (27.3% pass rate; 15 of 55 scored, 26 skipped). Gated rule: **Level 1** (L1 is 5/7 = 71%, under 80%). | **Gated:** two L1 failures, *Formatter* (only `eslint --fix`) and *Gitignore comprehensive* (no `.env` line); fixing either one alone unlocks L2. **Bands:** L3 needs 40%, i.e. 7 more passes, most cheaply from L2 items: AGENTS.md, build command in the README, pre-commit hooks, issue templates, coverage threshold, CODEOWNERS, Dependabot. | S&V 2/6 (33%) · Build 2/7 (29%) · Testing 4/7 (57%) · Docs 3/8 (38%) · Dev Env 2/3 (67%) · Code Quality 1/8 (12%) · Observability 0/8 (0%) · Security & Gov 1/8 (12%) |
| React | **Level 3** (41.2%; 24.3 of 59 scored, 22 skipped). Gated rule: **Level 1** (L1 is 5/7 = 71%). | **Gated:** two L1 failures, *Environment template* (no `.env.example` or documented env vars) and *Gitignore comprehensive* (no `.env` line); fixing either one unlocks L2. **Bands:** L4 needs 60%, about 11 more passes: AGENTS.md, pre-commit hooks, coverage thresholds, naming rule, dead-code / duplicate / unused-dependency tooling, CODEOWNERS, a Dependabot that actually opens PRs. | S&V 3.33/6 (56%) · Build 8/11 (73%) · Testing 4.67/7 (67%) · Docs 5/8 (62%) · Dev Env 0/3 (0%) · Code Quality 0.33/8 (4%) · Observability 0/8 (0%) · Security & Gov 3/8 (38%) |
| stable-diffusion-webui | **Level 2** (25.0%; 15 of 60 scored, 21 skipped). Gated rule: **Level 1** (L1 is 4/7 = 57%). | **Gated:** three L1 failures: *Type checker* (no mypy), *Formatter* (ruff is lint-only) and *Gitignore comprehensive*. It needs two of the three fixed. **Bands:** L3 needs 40%, i.e. 9 more passes, and several need a live maintainer (doc freshness, Dependabot, release automation). | S&V 1/6 (17%) · Build 2/7 (29%) · Testing 3/7 (43%) · Docs 1/9 (11%) · Dev Env 2/3 (67%) · Code Quality 1/8 (12%) · Observability 2/11 (18%) · Security & Gov 3/9 (33%) |

Mapping to the assignment's eight pillars: Droid's prompt groups criteria into seven
categories, and its docs list nine pillars. I map each criterion to exactly one of the eight
pillars this assignment uses:
- **Task Discovery** criteria (issue / PR templates, labels, backlog) go under
  **Security & Governance**.
- **Product & Experimentation** criteria go under **Build System** (feature flags,
  rollout) or **Observability** (product analytics).

The mapping is in `reports/score.py`. Skipped criteria are left out of a pillar's score, so
denominators differ between repos.

### Failed criteria by pillar

Failures only (passed and skipped are omitted). The level is in brackets; React app-scope
scores are out of 3 apps. **Bold** = failed by all three repos.

| Pillar | htmx | React | stable-diffusion-webui |
|---|---|---|---|
| Style & Validation | Formatter [L1], **Pre-commit hooks** [L2], **Strict typing** [L2], **Naming consistency** [L3] (`camelcase: 0`) | **Pre-commit hooks** 0/3, **Strict typing** 1/3 (only the compiler's TS is strict; 32 of 1,131 Flow files are `@flow strict`), **Naming consistency** 0/3 (`camelcase: OFF`) | Type checker [L1], Formatter [L1], **Pre-commit hooks**, **Strict typing**, **Naming consistency** (`.pylintrc` disables every category: `disable=C,R,W,E,I`) |
| Build System | Build command documented [L2], **VCS CLI tools** [L2], Release automation [L3], Release notes automation [L3], Feature flags [L4] | Build command documented (README links to an external guide), **VCS CLI tools**, Dead feature flag detection [L3] | **VCS CLI tools**, Agentic development [L3], Release automation, Release notes automation, Feature flags |
| Testing | Integration tests [L3] (real-browser tests, but no Playwright/e2e config), **Coverage thresholds** [L2], **Test performance tracking** [L4] | Integration tests 2/3 (none in devtools-extensions), **Coverage thresholds** 0/3, **Test performance tracking** 0/3 | Tests runnable locally [L2] (needs a live server on :7860 with torch and a model), Test isolation [L4], **Coverage thresholds**, **Test performance tracking** |
| Documentation | **AGENTS.md** [L2], **AGENTS.md validation** [L4], **Runbooks** [L2], Skills [L3], Architecture docs [L3] | **AGENTS.md** (it has a 359-character `CLAUDE.md`, which this check ignores), **AGENTS.md validation**, **Runbooks** | **AGENTS.md**, **AGENTS.md validation**, **Runbooks**, Doc freshness [L3], Auto doc generation [L2], Skills, Architecture docs, API schema docs [L3] |
| Dev Environment | **Devcontainer** [L2] | **Devcontainer**, Environment template [L1], Single command setup [L3] | **Devcontainer** |
| Code Quality | **Large file detection**, **Tech debt tracking**, **Cyclomatic complexity** [L5], **Dead code detection** (`no-unused-vars: 0`), **Duplicate code**, **Unused deps**, Heavy dependency detection [L4] | **Large file detection**, **Tech debt tracking**, **Cyclomatic complexity** 0/3 (`complexity: OFF`), **Dead code** 0/3, **Duplicate code** 0/3, **Unused deps** 0/3, Code modularization 0/3, Heavy deps 1/3 (sizebot covers the runtime only) | **Large file detection**, **Tech debt tracking**, **Cyclomatic complexity** (C901 explicitly ignored), **Dead code**, **Duplicate code**, **Unused deps**, Code modularization |
| Observability | **Error tracking** [L2], **Tracing** [L3], **Metrics** [L3], **Alerting** [L3], **Deployment observability** [L4], **Product analytics** [L3], **Error-to-insight** [L5], Structured logging [L2] (8 of 8 fail) | Same 8 of 8 fail | **Error tracking**, **Tracing**, **Metrics**, **Alerting**, **Deployment observability**, **Product analytics**, **Error-to-insight**, Health checks [L3], Circuit breakers [L4] (passes structured logging and profiling) |
| Security & Governance | **Gitignore comprehensive** [L1], **Issue labeling** [L2] (no priority labels), **Dependency update automation** [L2], **Log scrubbing** [L3], CODEOWNERS [L2], Secrets management [L2], Issue templates [L2] | **Gitignore comprehensive**, **Issue labeling** (has `Type:`/`Component:` labels, no priority), **Dependency update automation** (`dependabot.yml` exists but sets `open-pull-requests-limit: 0` and ignores `"*"`), **Log scrubbing** 0/3, CODEOWNERS | **Gitignore comprehensive**, **Issue labeling**, **Dependency update automation**, **Log scrubbing**, Secrets management, DAST [L4] |

### The report's top remediation suggestions

These are the "Action Items" each report ends with. Droid frames them as the 2–3 steps
toward the next level.

| Repo | Suggestions |
|---|---|
| htmx | 1. Add `.env*` to `.gitignore` and add Prettier, so Level 1 passes. 2. Add a root `AGENTS.md` documenting `npm ci`, `npm test`, `npm run format`, `npm run dist`. 3. Add husky + lint-staged pre-commit hooks running `npm run lint`, and add `.github/ISSUE_TEMPLATE/`. |
| React | 1. Add `.env` to `.gitignore` and an `.env.example` documenting `RELEASE_CHANNEL` and other build variables. 2. Add a root `AGENTS.md` with `yarn`, `yarn build`, `yarn test`, `yarn flow`, `yarn linc`. 3. Add pre-commit hooks running `yarn prettier` and `yarn linc`, plus a coverage threshold. |
| stable-diffusion-webui | 1. Add a type checker (mypy in `pyproject.toml`) and a formatter (`ruff format`) to pass Level 1. 2. Add `AGENTS.md` documenting setup, the test-server command and the pytest invocation. 3. Add `.pre-commit-config.yaml` with ruff and enable Dependabot for the requirements files. |

### Raw output

The full reports, in Droid's output format (Level / Applications / Criteria / Action
Items), are also saved as separate files in `reports/`.

<details>
<summary><b>htmx</b>: raw report (<code>reports/htmx.md</code>)</summary>

```markdown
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
```

</details>

<details>
<summary><b>React</b>: raw report (<code>reports/react.md</code>)</summary>

```markdown
# Agent-Readiness Report: react/react (facebook/react)

> Manual audit following Droid's `/readiness-report` rubric (81 criteria). See writeup for method.

# Level
Level 3 by Droid's pass-rate bands: 41.2% over 59 scored criteria (22 skipped). Under the docs' gated rule (>=80% of each lower level) it is Level 1.

# Applications
1. . - React runtime packages (packages/*: react, react-dom, reconciler, server, scheduler)
2. compiler - React Compiler (Babel plugin, Rust port, playground app)
3. packages/react-devtools-extensions - React DevTools browser extension (Chrome/Firefox/Edge)

# Criteria

**Style & Validation** (3.33/6 = 56%)
- Linter configured (L1, app): 3/3 - Root .eslintrc.js covers packages/ incl. devtools; compiler/.eslintrc.js for the compiler
- Type checker (L1, app): 3/3 - Flow (flow-bin, `yarn flow`) for runtime + devtools; TypeScript tsconfig for compiler
- Formatter (L1, app): 3/3 - Prettier (.prettierrc.js, `yarn prettier`) covers the whole repo
- Pre-commit hooks (L2, app): 0/3 - No husky/lint-staged; formatting is a PR-template checklist item
- Strict typing (L2, app): 1/3 - compiler tsconfigs set "strict": true; runtime/devtools Flow mostly non-strict (32 of 1131 @flow files are @flow strict)
- Naming consistency (L3, app): 0/3 - eslint `camelcase` explicitly OFF in .eslintrc.js; no naming rules documented

**Build System** (8/11 = 73%)
- Build command documented (L2, repo): 0/1 - README defers to an external contributing guide; `yarn build` only appears in package.json/PR template
- Dependencies pinned (L2, repo): 1/1 - yarn.lock committed (root and compiler/)
- VCS CLI tools (L2, repo): 0/1 - `gh` not installed on the auditing machine
- Automated PR review (L2, repo): skipped - skipped: gh CLI not installed/authenticated and no file-based evidence (sizebot posts size comments, which is a report, not a review)
- Agentic development (L3, repo): 1/1 - Claude Code / Cursor / Codex co-author trailers in last 100 commits; .claude/ skills + hooks
- Fast CI feedback (L4, repo): skipped - skipped: gh CLI not installed/authenticated and no file-based evidence
- Build performance tracking (L4, repo): 1/1 - runtime_build_and_test.yml records and reuses per-shard build weights; 25-way sharded builds with caching
- Deployment frequency (L4, repo): skipped - skipped: gh CLI not installed/authenticated and no file-based evidence
- Feature flag infrastructure (L4, repo): 1/1 - Custom flag system: packages/shared/ReactFeatureFlags.js + per-build forks, `yarn flags`
- Release notes automation (L3, repo): 1/1 - scripts/tasks/generate-changelog (`yarn generate-changelog`)
- Progressive rollout (L4, repo): skipped - Not an infra repo
- Rollback automation (L4, repo): skipped - Not an infra repo
- Monorepo tooling (L2, repo): 1/1 - yarn workspaces (`packages/*`; compiler has its own workspaces)
- Version drift detection (L3, repo): 1/1 - scripts/tasks/version-check.js and `check-release-dependencies` compare package versions
- Release automation (L3, repo): 1/1 - runtime_release_from_ci.yml, nightly compiler prereleases, devtools publish workflows
- Dead feature flag detection (L3, repo): 0/1 - `yarn flags` lists flag values per channel but nothing detects stale flags

**Testing** (4.67/7 = 67%)
- Unit tests exist (L1, app): 3/3 - 4,384 files under __tests__/ across runtime, compiler fixtures and devtools
- Integration tests exist (L3, app): 2/3 - Runtime: ReactDOMServerIntegration* + fixtures; compiler: playground playwright.config.js; devtools-extensions: none of its own
- Tests runnable locally (L2, app): 3/3 - `yarn test` (jest-cli wrapper), `yarn test --project devtools`, compiler `yarn test` (not executed in this audit)
- Test performance tracking (L4, app): 0/3 - Tests are sharded by file size (sizeBalancedSequencer), not timed
- Flaky test detection (L4, app): skipped - skipped: gh CLI not installed/authenticated and no file-based evidence
- Coverage thresholds (L2, app): 0/3 - No coverageThreshold
- Test naming conventions (L3, app): 3/3 - jest testRegex `/__tests__/...` in scripts/jest/config.base.js; compiler jest.config.js
- Test isolation (L4, app): 3/3 - Jest workers + `--shard` matrix in CI for runtime, devtools and compiler

**Documentation** (5/8 = 62%)
- README (L1, repo): 1/1 - README.md with installation/usage
- AGENTS.md (L2, repo): 0/1 - No AGENTS.md. A 359-char CLAUDE.md + .claude/instructions.md exist but are not what this criterion checks
- Automated doc generation (L2, repo): 1/1 - `extract-errors` generates error-code docs; `generate-changelog`; compiler `eslint-docs`
- Skills configured (L3, repo): 1/1 - .claude/skills/{test,verify,fix,flow,flags,...}/SKILL.md with frontmatter; compiler/.claude/skills
- Documentation freshness (L3, repo): 1/1 - README.md changed within 180 days
- Architecture documented (L3, repo): 1/1 - compiler/docs/DESIGN_GOALS.md, DEVELOPMENT_GUIDE.md, rust-port plans; .claude/instructions.md package map
- AGENTS.md validation (L4, repo): 0/1 - Prerequisite agents_md fails
- Runbooks documented (L2, repo): 0/1 - None
- API schema docs (L3, app): skipped - Libraries, no HTTP API

**Dev Environment** (0/3 = 0%)
- Devcontainer (L2, repo): 0/1 - None (.codesandbox/ is for CI sandboxes)
- Environment template (L1, repo): 0/1 - No .env.example; RELEASE_CHANNEL etc. undocumented in README
- Single command setup (L3, repo): 0/1 - Not documented in README
- Local services setup (L2, repo): skipped - No external services
- Devcontainer runnable (L3, repo): skipped - devcontainer CLI not installed
- Database schema (L2, app): skipped - No database

**Code Quality** (0.33/8 = 4%)
- Large file detection (L3, repo): 0/1 - .gitattributes is `* text=auto` only, no max-lines
- Tech debt tracking (L3, repo): 0/1 - None
- Cyclomatic complexity (L5, app): 0/3 - eslint `complexity: OFF`
- Dead code detection (L3, app): 0/3 - Only no-unused-vars; no knip/no-unused-modules
- Duplicate code detection (L3, app): 0/3 - None
- Code modularization (L4, app): 0/3 - No boundary enforcement tooling
- N+1 detection (L4, app): skipped - No database
- Heavy dependency detection (L4, app): 1/3 - sizebot (runtime_sizebot_comment.yml) reports bundle size deltas for runtime builds only
- Unused dependencies detection (L3, app): 0/3 - None
- Code quality metrics (L4, app): skipped - skipped: gh CLI not installed/authenticated and no file-based evidence

**Observability** (0/8 = 0%)
- Structured logging (L2, app): 0/3 - No logging library
- Distributed tracing (L3, app): 0/3 - None
- Metrics collection (L3, app): 0/3 - None
- Error tracking (L2, app): 0/3 - None
- Alerting (L3, app): 0/3 - Discord notify workflows announce PRs; no alerting
- Deployment observability (L4, app): 0/3 - None
- Health checks (L3, app): skipped - Libraries
- Circuit breakers (L4, app): skipped - Libraries
- Profiling (L4, app): skipped - Libraries
- Error-to-insight pipeline (L5, app): 0/3 - None
- Product analytics (L3, app): 0/3 - None

**Security & Governance** (3/8 = 38%)
- Branch protection (L2, repo): skipped - skipped: gh CLI not installed/authenticated and no file-based evidence (needs admin)
- Secret scanning (L3, repo): skipped - skipped: gh CLI not installed/authenticated and no file-based evidence
- CODEOWNERS (L2, repo): 0/1 - None
- Automated security review (L2, repo): skipped - skipped: gh CLI not installed/authenticated and no file-based evidence
- Dependency update automation (L2, repo): 0/1 - .github/dependabot.yml exists but sets open-pull-requests-limit: 0 and ignores "*", so it never opens PRs
- Gitignore comprehensive (L1, repo): 0/1 - No .env entry
- Privacy compliance (L4, repo): skipped - Library
- Secrets management (L2, repo): 1/1 - Workflows use `secrets.*` (npm, Discord webhooks)
- Issue templates (L2, repo): 1/1 - bug_report.md, compiler_bug_report.yml, devtools_bug_report.yml
- Issue labeling system (L2, repo): 0/1 - 76 labels: `Type:` and `Component:` families, but no priority
- Backlog health (L4, repo): skipped - skipped: gh CLI not installed/authenticated and no file-based evidence
- PR templates (L2, repo): 1/1 - .github/PULL_REQUEST_TEMPLATE.md
- PII handling (L3, app): skipped - No personal data
- Log scrubbing (L3, app): 0/3 - None
- DAST scanning (L4, app): skipped - Libraries

# Level breakdown
- Level 1: 5/7 (71%)
- Level 2: 7.33/20 (37%)
- Level 3: 8.67/22 (39%)
- Level 4: 3.33/8 (42%)
- Level 5: 0/2 (0%)

# Action Items
- Add `.env` to .gitignore and an .env.example documenting RELEASE_CHANNEL and other build variables
- Add AGENTS.md at the root with `yarn`, `yarn build`, `yarn test`, `yarn flow`, `yarn linc`
- Add pre-commit hooks (husky + lint-staged running `yarn prettier` and `yarn linc`) and a coverage threshold
```

</details>

<details>
<summary><b>stable-diffusion-webui</b>: raw report (<code>reports/sdwebui.md</code>)</summary>

```markdown
# Agent-Readiness Report: AUTOMATIC1111/stable-diffusion-webui

> Manual audit following Droid's `/readiness-report` rubric (81 criteria). See writeup for method.

# Level
Level 2 by Droid's pass-rate bands: 25.0% over 60 scored criteria (21 skipped). Under the docs' gated rule (>=80% of each lower level) it is Level 1.

# Applications
1. . - Gradio web UI + FastAPI server for Stable Diffusion (launch.py / webui.py)

# Criteria

**Style & Validation** (1/6 = 17%)
- Linter configured (L1, app): 1/1 - ruff ([tool.ruff] in pyproject.toml) for Python and .eslintrc.js for JS, both run in on_pull_request.yaml
- Type checker (L1, app): 0/1 - No mypy/pyright config; Python is untyped apart from scattered annotations
- Formatter (L1, app): 0/1 - No black/`ruff format` config; ruff is lint-only
- Pre-commit hooks (L2, app): 0/1 - No .pre-commit-config.yaml
- Strict typing (L2, app): 0/1 - No type checker at all
- Naming consistency (L3, app): 0/1 - .pylintrc exists but `disable=C,R,W,E,I` turns every check off; ruff N rules not selected

**Build System** (2/7 = 29%)
- Build command documented (L2, repo): 1/1 - README documents install/run via webui.sh / webui-user.bat, which pip-installs requirements
- Dependencies pinned (L2, repo): 1/1 - requirements_versions.txt pins with ==
- VCS CLI tools (L2, repo): 0/1 - `gh` not installed on the auditing machine
- Automated PR review (L2, repo): skipped - skipped: gh CLI not installed/authenticated and no file-based evidence
- Agentic development (L3, repo): 0/1 - No agent co-authorship, configs or agent CI
- Fast CI feedback (L4, repo): skipped - skipped: gh CLI not installed/authenticated and no file-based evidence
- Build performance tracking (L4, repo): skipped - skipped: gh CLI not installed/authenticated and no file-based evidence
- Deployment frequency (L4, repo): skipped - skipped: gh CLI not installed/authenticated and no file-based evidence
- Feature flag infrastructure (L4, repo): 0/1 - Settings in shared.opts only; no flag system
- Release notes automation (L3, repo): 0/1 - CHANGELOG.md is hand-written
- Progressive rollout (L4, repo): skipped - Not an infra repo
- Rollback automation (L4, repo): skipped - Not an infra repo
- Monorepo tooling (L2, repo): skipped - Single application
- Version drift detection (L3, repo): skipped - Single application
- Release automation (L3, repo): 0/1 - Releases are manual tags; no CD
- Dead feature flag detection (L3, repo): skipped - Prerequisite feature_flag_infrastructure fails

**Testing** (3/7 = 43%)
- Unit tests exist (L1, app): 1/1 - test/test_utils.py, test_torch_utils.py etc. (pytest)
- Integration tests exist (L3, app): 1/1 - test_txt2img/test_img2img call the live API server that CI starts with `launch.py --test-server`
- Tests runnable locally (L2, app): 0/1 - pytest needs a running server on 127.0.0.1:7860 with a full torch install and model; no single local test command documented
- Test performance tracking (L4, app): 0/1 - No timing reports
- Flaky test detection (L4, app): skipped - skipped: gh CLI not installed/authenticated and no file-based evidence
- Coverage thresholds (L2, app): 0/1 - pytest-cov / coverage run in CI with no --cov-fail-under
- Test naming conventions (L3, app): 1/1 - pytest configured in pyproject.toml; all files follow test_*.py
- Test isolation (L4, app): 0/1 - All tests share one live server process; no xdist/randomization

**Documentation** (1/9 = 11%)
- README (L1, repo): 1/1 - README.md with detailed per-OS install
- AGENTS.md (L2, repo): 0/1 - No AGENTS.md
- Automated doc generation (L2, repo): 0/1 - None
- Skills configured (L3, repo): 0/1 - None
- Documentation freshness (L3, repo): 0/1 - Last commit to the repo is 2024-07-27
- Architecture documented (L3, repo): 0/1 - Architecture only on the GitHub wiki, not in repo
- AGENTS.md validation (L4, repo): 0/1 - Prerequisite agents_md fails
- Runbooks documented (L2, repo): 0/1 - Wiki troubleshooting pages are user help, not runbooks
- API schema docs (L3, app): 0/1 - FastAPI server (modules/api) serves /docs at runtime but no OpenAPI file is committed

**Dev Environment** (2/3 = 67%)
- Devcontainer (L2, repo): 0/1 - None
- Environment template (L1, repo): 1/1 - webui-user.sh / webui-user.bat are commented env templates (COMMANDLINE_ARGS, TORCH_COMMAND, ...)
- Single command setup (L3, repo): 1/1 - README: run `./webui.sh` (creates venv, installs, launches)
- Local services setup (L2, repo): skipped - No external services (model weights, not services)
- Devcontainer runnable (L3, repo): skipped - devcontainer CLI not installed
- Database schema (L2, app): skipped - No database

**Code Quality** (1/8 = 12%)
- Large file detection (L3, repo): 0/1 - None
- Tech debt tracking (L3, repo): 0/1 - pylint fixme would cover it, but .pylintrc disables W
- Cyclomatic complexity (L5, app): 0/1 - ruff C90 selected but C901 explicitly ignored
- Dead code detection (L3, app): 0/1 - Only ruff defaults; no vulture
- Duplicate code detection (L3, app): 0/1 - None
- Code modularization (L4, app): 0/1 - No import-linter
- N+1 detection (L4, app): skipped - No database
- Heavy dependency detection (L4, app): skipped - Server app, not bundled
- Unused dependencies detection (L3, app): 0/1 - None
- Code quality metrics (L4, app): 1/1 - `coverage run` + pytest-cov in run_tests.yaml

**Observability** (2/11 = 18%)
- Structured logging (L2, app): 1/1 - modules/logging_config.py (RichHandler, tqdm-aware) is a dedicated logger module
- Distributed tracing (L3, app): 0/1 - None
- Metrics collection (L3, app): 0/1 - None
- Error tracking (L2, app): 0/1 - modules/errors.py prints tracebacks; no Sentry etc.
- Alerting (L3, app): 0/1 - None
- Deployment observability (L4, app): 0/1 - None
- Health checks (L3, app): 0/1 - Server exposes no /health endpoint; CI uses wait-for-it on the port
- Circuit breakers (L4, app): 0/1 - Model downloads have no retry/backoff wrapper
- Profiling (L4, app): 1/1 - modules/profiling.py wraps torch.profiler (opts.profiling_enable)
- Error-to-insight pipeline (L5, app): 0/1 - None
- Product analytics (L3, app): 0/1 - None

**Security & Governance** (3/9 = 33%)
- Branch protection (L2, repo): skipped - skipped: gh CLI not installed/authenticated and no file-based evidence (needs admin)
- Secret scanning (L3, repo): skipped - skipped: gh CLI not installed/authenticated and no file-based evidence
- CODEOWNERS (L2, repo): 1/1 - CODEOWNERS: `* @AUTOMATIC1111`
- Automated security review (L2, repo): skipped - skipped: gh CLI not installed/authenticated and no file-based evidence
- Dependency update automation (L2, repo): 0/1 - None
- Gitignore comprehensive (L1, repo): 0/1 - No .env entry
- Privacy compliance (L4, repo): skipped - Local tool, collects no user data
- Secrets management (L2, repo): 0/1 - No secrets pattern
- Issue templates (L2, repo): 1/1 - bug_report.yml, feature_request.yml
- Issue labeling system (L2, repo): 0/1 - 17 labels: type + platform, no priority
- Backlog health (L4, repo): skipped - skipped: gh CLI not installed/authenticated and no file-based evidence
- PR templates (L2, repo): 1/1 - .github/pull_request_template.md
- PII handling (L3, app): skipped - Local tool, no personal data
- Log scrubbing (L3, app): 0/1 - None
- DAST scanning (L4, app): 0/1 - Web server, no DAST in CI

# Level breakdown
- Level 1: 4/7 (57%)
- Level 2: 6/19 (32%)
- Level 3: 3/22 (14%)
- Level 4: 2/10 (20%)
- Level 5: 0/2 (0%)

# Action Items
- Add a type checker (mypy config in pyproject.toml) and a formatter (`ruff format`) to pass Level 1
- Add AGENTS.md documenting setup, the test-server command and pytest invocation
- Add .pre-commit-config.yaml (ruff) and enable Dependabot for requirements files
```

</details>


## Part II: Analysis

**Which pillars failed most**, and were failures consistent across all three or specific to one?
> **Observability and Code Quality failed most, and they failed in every repo.**
>
> Average pillar pass rate across the three repos:
>
> | Pillar | htmx | React | sd-webui | Mean |
> |---|---|---|---|---|
> | Observability | 0% | 0% | 18% | **6%** |
> | Code Quality | 12% | 4% | 12% | **10%** |
> | Security & Governance | 12% | 38% | 33% | 28% |
> | Style & Validation | 33% | 56% | 17% | 35% |
> | Documentation | 38% | 62% | 11% | 37% |
> | Build System | 29% | 73% | 29% | 44% |
> | Dev Environment (n=3) | 67% | 0% | 67% | 44% |
> | Testing | 57% | 67% | 43% | 56% |
>
> **27 of the 81 criteria fail in all three repos.** They fall into four groups:
> - **The ops stack:** error tracking, tracing, metrics, alerting, deployment observability,
>   product analytics, error-to-insight.
> - **Static-analysis add-ons:** complexity, dead code, duplicate code, unused deps, large
>   files, tech-debt tracking, naming.
> - **Guardrails before CI:** pre-commit hooks, coverage thresholds, strict typing.
> - **Agent docs and repo hygiene:** `AGENTS.md`, runbooks, devcontainer, priority labels,
>   Dependabot, and the `.env` line in `.gitignore`.
>
> So the bottom of the table is the same everywhere. The **top** is consistent too: Testing
> is the best or second-best pillar in all three. Linters, unit tests, lockfiles, READMEs and
> PR templates pass everywhere.
>
> **Where the repos differ, it's specific to one repo:**
> - **React** is the only repo strong in Build System (release automation, a changelog
>   generator, feature flags, monorepo tooling) and Documentation (skills, generated docs,
>   compiler design docs). Yet it scores **0% on Dev Environment**: the README sends
>   contributors to an external guide, there is no single setup command in the repo, and no
>   env template. It documents how to *use* React well, and how to *work on* it in places a
>   static check doesn't read (the PR template and `.claude/skills/`).
> - **sd-webui** is uniquely weak in Documentation (11%) because it is dormant: doc freshness
>   fails, nothing is generated, there is no API schema, and its architecture lives on the
>   GitHub wiki. It is the only repo to score anything in Observability, and only because it
>   is a server: it has a logger module and a profiler.
> - **htmx** trails the other two in Security & Governance (12% vs 33–38%): no CODEOWNERS, no issue templates
>   ("we don't have an issue template yet"), no secrets pattern.

**What explains the pattern?** Which suspects your data supports, and which it cannot distinguish:
> **Explanation that fits best: what kind of software the repo is, plus who pays for the
> boring infrastructure.**
>
> - **Library vs. service explains the shared floor.** The two pillars that fail everywhere
>   score running production services. Most of their criteria are not skippable for
>   libraries; only health checks, circuit breakers, profiling, DAST and N+1 are. htmx and
>   React therefore score 0/8 on Observability. sd-webui, the only one that runs as a server,
>   is the only one that scores at all (2/11).
> - **Corporate backing (or a dedicated infra team) is the best fit for the gap above the
>   floor.** React's extra points are almost all release and process infrastructure: CI
>   release workflows, nightly prereleases, sizebot, sharded builds with recorded weights, a
>   changelog generator, version checks, feature-flag forks. A paid team builds and maintains
>   these. Neither htmx (small team) nor sd-webui (one person) has any of them.
>
> **Testing the obvious suspects:**
> - **Age: not supported, and if anything the reverse.** The oldest repo (React, 2013) scores
>   highest. The youngest (sd-webui, 2022) scores lowest.
> - **Activity, not age, is what this sample shows.** sd-webui's low Documentation and Build
>   scores come from being dormant since 2024-07. One dormant repo can't separate "dormant"
>   from "single-maintainer", because sd-webui is both.
> - **Language: not supported.** The two JavaScript repos are 14 points apart (27% vs 41%).
>   The JS-vs-Python gap is smaller (htmx 27% vs sd-webui 25%). Language does decide *which*
>   checks fire: the rubric's examples are Prettier/ESLint/tsconfig and black/mypy, and htmx's
>   `tsc --checkJs` without a tsconfig is close to the line. But it doesn't explain the level.
> - **Size: consistent with the data but confounded.** The biggest repo scores highest, but
>   it is also the corporate-backed one. With three repos I can't separate size from backing.
>   The middle-sized repo (sd-webui) scores slightly *below* the smallest (htmx), so size
>   alone doesn't order them.
> - **Single maintainer vs. corporate: supported only as "corporate vs. not".** htmx (small
>   team) and sd-webui (one person) are about 2 points apart. I can't tell
>   single-maintainer from small-team apart with this sample.
>
> **What the sample can't support:** any claim about Python vs JS in general; any claim
> about age once activity is controlled for; anything about services as a class. My only
> service is a dormant, single-maintainer, locally run app, so its Observability score could
> just as well reflect any of those traits. One confirming test would be an active,
> corporate-backed Python *service*, scored the same way.

**Cheapest high-leverage fix**, per repo:

| Repo | The one change | Why this one, over the report's top suggestion |
|---|---|---|
| htmx | **Add an agent instructions file (`AGENTS.md`, symlinked as `CLAUDE.md`) based on my week 4 file.** It covers: test one file with `npx web-test-runner --browsers chromium --playwright <file>`; done means `npm run format && npm test`; edit only `src/htmx.js`, never `dist/` or the stale `www/static/` copies; PRs go to `dev`; new functions need JSDoc for `tsc --checkJs`. | The report's top item (`.env` in `.gitignore` plus Prettier) is the cheapest way to raise the *score*: either one alone unlocks Level 2 under the gated rule. But an agent never creates a `.env` in htmx, and `eslint --fix` already formats the code. The agent-docs file is the only fix I have **measured**. In week 4, with the file in place, a fresh Claude Code session followed the repo's test idiom, stayed out of `dist/`, and, after I added a "done means" line, finished with the full suite (870 passed). It is one file, about a page long. |
| React | **Add an `AGENTS.md` that makes the existing agent setup tool-neutral.** React already has rich agent docs: `.claude/instructions.md`, skills such as `/test`, `/verify` and `/flow`, and a SessionStart hook. But they reach only Claude Code, and the root `CLAUDE.md` is 359 characters. One `AGENTS.md` (or a symlink plus a short command table) would carry the commands from the PR template and the skills: `yarn test -r=<channel> <pattern>`, `yarn linc`, `yarn flow dom-node`, `yarn prettier`, and "compiler/ has its own rules". Codex, Cursor and Droid would then get them too. | The report's top item is an `.env.example`, but React needs no environment variables to build or test. That item exists only to satisfy a Level 1 check. React's agent-specific gap is the opposite: the knowledge already exists but sits in tool-specific places. Agents in this repo's own git log (Cursor, Codex) don't load `.claude/`. The change is one file of copied text. |
| stable-diffusion-webui | **Make the tests runnable with one documented command.** Add a `make test` (or a script) that copies the CI steps from `run_tests.yaml`: `launch.py --test-server --use-cpu all --skip-torch-cuda-test ...`, wait for port 7860, then `pytest test/`. Document it in the README or `AGENTS.md`. | The report's top item is mypy plus a formatter. Typing an untyped, dormant codebase with 1,000–1,800-line modules is expensive, and it doesn't help an agent check its own change. Today the tests only run against a live server with torch and a model. The recipe is only in CI YAML, so an agent can't verify anything locally ("Tests runnable" fails). The commands already exist in CI, so this is the cheapest change that gives an agent a way to check its work. Since the repo is dormant, realistically this goes into a fork. |

**Where the framework falls short:**
> 1. **Observability is weighted for services but charged to libraries.** It has 8 to 11
>    criteria, all weighted equally, and only the service-shaped ones are skippable. For both
>    libraries the pillar is 0/8. That is 8 of htmx's 55 scored criteria (15%) that no
>    library could ever pass, and that would not help an agent fix an htmx bug. An agent
>    working on htmx needs a fast browser test loop; it doesn't need distributed tracing.
>    Leaving the pillar out for libraries would move htmx from 27% to 32% and React from 41%
>    to 48%. That doesn't change the band level, but it changes which pillar reads as "worst".
>
> 2. **Level 1 criteria that don't fit, plus filename literalism.**
>    - `gitignore_comprehensive` requires a `.env` line in repos that have no `.env` files.
>      It is the single criterion that **blocks all three repos at Level 1** under the gated
>      rule. Add that one line and htmx and React both reach the Level 2 gate (5/6 = 83%).
>      Similarly, `env_template` fails React, which needs no environment.
>    - `agents_md` checks that a file **named** `AGENTS.md` exists and has at least 100
>      characters. React has a `CLAUDE.md`, seven skills and a hook, yet fails. A 101-character
>      placeholder would pass.
>    - Week 4 showed what actually helps an agent: content such as a definition of done, the
>      fast single-file command, and the trap of seven copies of the source. Existence checks
>      can't see any of that.
>
> 3. **What it misses that clearly affects agents:**
>    - **Can an agent actually run the tests without special infrastructure?** sd-webui
>      passes "unit tests exist", "integration tests exist" and "test naming", yet no agent
>      can run its tests without a GPU-class environment and a live server.
>    - **Does the project accept agents at all?** yt-dlp bans them outright. No criterion
>      would notice, and a repo could reach Level 3 while telling agents to refuse to
>      interact.
>    - **Is anyone home?** sd-webui has had no commits since 2024-07, which only the
>      180-day doc-freshness check notices.
>    - **Turned-off tools look like real ones:**
>      - React has a `dependabot.yml` that can never open a PR.
>      - sd-webui has a `.pylintrc` that disables every category.
>      - htmx has a linter config with `no-unused-vars` and `camelcase` off.
>
>      A simple existence check credits config files like these; I failed them only because
>      the prompt says to check that the tool "is configured and creating PRs".
>
> 4. **The score depends partly on the auditor.** Nine criteria per repo skip, and `vcs_cli_tools`
>    fails, just because `gh` isn't installed on the machine running the audit. So part of
>    the score measures the auditor's laptop, not the repo. On top of that, Factory's two
>    published level rules give different answers for the same data: Level 1 for all three
>    under the gated 80% rule, and L2 / L3 / L2 under the pass-rate bands.
>
> **Scope:** these points come from three repos and a manual application of the rubric. Each
> one rests on specific criteria, which are cited in `reports/*.md`. They are not
> measurements of how Droid scores in general.


## Submission
1. `Command (⌘) + F` for `TODO`. No results means you're done.
2. Push all changes to your remote repository and submit via Gradescope.
