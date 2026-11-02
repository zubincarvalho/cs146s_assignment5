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
