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
