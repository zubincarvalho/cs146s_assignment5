"""Manual Agent-Readiness scoring for htmx, react, stable-diffusion-webui.

Criteria, levels, scopes and pass rules follow Droid's /readiness-report prompt
(81 criteria). Each row: id, level, scope, pillar, display name, then per repo a
(numerator, rationale) pair. numerator None = skipped (only for [Skippable]).
Denominator: repo scope 1; app scope = number of apps (htmx 1, sd 1, react 3).
"""
import json
import os
import sys

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
REPOS = ["htmx", "react", "sdwebui"]
NAMES = {"htmx": "bigskysoftware/htmx", "react": "react/react (facebook/react)",
         "sdwebui": "AUTOMATIC1111/stable-diffusion-webui"}
APPS = {
    "htmx": [(".", "htmx library: src/htmx.js plus browser test suite and www/ site")],
    "react": [(".", "React runtime packages (packages/*: react, react-dom, reconciler, server, scheduler)"),
              ("compiler", "React Compiler (Babel plugin, Rust port, playground app)"),
              ("packages/react-devtools-extensions", "React DevTools browser extension (Chrome/Firefox/Edge)")],
    "sdwebui": [(".", "Gradio web UI + FastAPI server for Stable Diffusion (launch.py / webui.py)")],
}
PILLARS = ["Style & Validation", "Build System", "Testing", "Documentation",
           "Dev Environment", "Code Quality", "Observability", "Security & Governance"]
SV, BS, TE, DO, DE, CQ, OB, SG = PILLARS
NOGH = "skipped: gh CLI not installed/authenticated and no file-based evidence"

C = [
 # ---------------- Style & Validation (app scope)
 ("lint_config", 1, "app", SV, "Linter configured",
  (1, "eslint-config-standard + eslint-plugin-mocha in package.json eslintConfig; `npm run lint` runs in `npm test`"),
  (3, "Root .eslintrc.js covers packages/ incl. devtools; compiler/.eslintrc.js for the compiler"),
  (1, "ruff ([tool.ruff] in pyproject.toml) for Python and .eslintrc.js for JS, both run in on_pull_request.yaml")),
 ("type_check", 1, "app", SV, "Type checker",
  (1, "`npm run types-check` = tsc --checkJs over src/htmx.js (JSDoc types), part of `npm test`"),
  (3, "Flow (flow-bin, `yarn flow`) for runtime + devtools; TypeScript tsconfig for compiler"),
  (0, "No mypy/pyright config; Python is untyped apart from scattered annotations")),
 ("formatter", 1, "app", SV, "Formatter",
  (0, "No Prettier; `npm run format` is just `eslint --fix` (ambiguous, so fail)"),
  (3, "Prettier (.prettierrc.js, `yarn prettier`) covers the whole repo"),
  (0, "No black/`ruff format` config; ruff is lint-only")),
 ("pre_commit_hooks", 2, "app", SV, "Pre-commit hooks",
  (0, "No husky/lint-staged"), (0, "No husky/lint-staged; formatting is a PR-template checklist item"),
  (0, "No .pre-commit-config.yaml")),
 ("strict_typing", 2, "app", SV, "Strict typing",
  (0, "tsc --checkJs without --strict"),
  (1, "compiler tsconfigs set \"strict\": true; runtime/devtools Flow mostly non-strict (32 of 1131 @flow files are @flow strict)"),
  (0, "No type checker at all")),
 ("naming_consistency", 3, "app", SV, "Naming consistency",
  (0, "eslint `camelcase` explicitly set to 0 in package.json"),
  (0, "eslint `camelcase` explicitly OFF in .eslintrc.js; no naming rules documented"),
  (0, ".pylintrc exists but `disable=C,R,W,E,I` turns every check off; ruff N rules not selected")),
 # ---------------- Build System (repo scope unless noted)
 ("build_cmd_doc", 2, "repo", BS, "Build command documented",
  (0, "README documents `npm install` + `npx serve`, but never the build (`npm run dist`) or `npm test`"),
  (0, "README defers to an external contributing guide; `yarn build` only appears in package.json/PR template"),
  (1, "README documents install/run via webui.sh / webui-user.bat, which pip-installs requirements")),
 ("deps_pinned", 2, "repo", BS, "Dependencies pinned",
  (1, "package-lock.json committed"), (1, "yarn.lock committed (root and compiler/)"),
  (1, "requirements_versions.txt pins with ==")),
 ("vcs_cli_tools", 2, "repo", BS, "VCS CLI tools",
  (0, "`gh` not installed on the auditing machine"), (0, "`gh` not installed on the auditing machine"),
  (0, "`gh` not installed on the auditing machine")),
 ("automated_pr_review", 2, "repo", BS, "Automated PR review", (None, NOGH),
  (None, NOGH + " (sizebot posts size comments, which is a report, not a review)"), (None, NOGH)),
 ("agentic_development", 3, "repo", BS, "Agentic development",
  (1, "Last 100 commits include `Co-Authored-By: Claude Opus` trailers"),
  (1, "Claude Code / Cursor / Codex co-author trailers in last 100 commits; .claude/ skills + hooks"),
  (0, "No agent co-authorship, configs or agent CI")),
 ("fast_ci_feedback", 4, "repo", BS, "Fast CI feedback", (None, NOGH), (None, NOGH), (None, NOGH)),
 ("build_performance_tracking", 4, "repo", BS, "Build performance tracking", (None, NOGH),
  (1, "runtime_build_and_test.yml records and reuses per-shard build weights; 25-way sharded builds with caching"),
  (None, NOGH)),
 ("deployment_frequency", 4, "repo", BS, "Deployment frequency", (None, NOGH), (None, NOGH), (None, NOGH)),
 ("feature_flag_infrastructure", 4, "repo", BS, "Feature flag infrastructure",
  (0, "htmx.config options are user settings, not flags"),
  (1, "Custom flag system: packages/shared/ReactFeatureFlags.js + per-build forks, `yarn flags`"),
  (0, "Settings in shared.opts only; no flag system")),
 ("release_notes_automation", 3, "repo", BS, "Release notes automation",
  (0, "CHANGELOG.md is hand-written"),
  (1, "scripts/tasks/generate-changelog (`yarn generate-changelog`)"),
  (0, "CHANGELOG.md is hand-written")),
 ("progressive_rollout", 4, "repo", BS, "Progressive rollout", (None, "Not an infra repo"),
  (None, "Not an infra repo"), (None, "Not an infra repo")),
 ("rollback_automation", 4, "repo", BS, "Rollback automation", (None, "Not an infra repo"),
  (None, "Not an infra repo"), (None, "Not an infra repo")),
 ("monorepo_tooling", 2, "repo", BS, "Monorepo tooling", (None, "Single application"),
  (1, "yarn workspaces (`packages/*`; compiler has its own workspaces)"), (None, "Single application")),
 ("version_drift_detection", 3, "repo", BS, "Version drift detection", (None, "Single application"),
  (1, "scripts/tasks/version-check.js and `check-release-dependencies` compare package versions"),
  (None, "Single application")),
 ("release_automation", 3, "repo", BS, "Release automation",
  (0, "Release is manual: `npm run dist` (scripts/dist.sh) then npm publish"),
  (1, "runtime_release_from_ci.yml, nightly compiler prereleases, devtools publish workflows"),
  (0, "Releases are manual tags; no CD")),
 ("dead_feature_flag_detection", 3, "repo", BS, "Dead feature flag detection",
  (None, "Prerequisite feature_flag_infrastructure fails"),
  (0, "`yarn flags` lists flag values per channel but nothing detects stale flags"),
  (None, "Prerequisite feature_flag_infrastructure fails")),
 # ---------------- Testing (app scope)
 ("unit_tests_exist", 1, "app", TE, "Unit tests exist",
  (1, "test/attributes (one file per hx-* attribute) and test/core, mocha + chai"),
  (3, "4,384 files under __tests__/ across runtime, compiler fixtures and devtools"),
  (1, "test/test_utils.py, test_torch_utils.py etc. (pytest)")),
 ("integration_tests_exist", 3, "app", TE, "Integration tests exist",
  (0, "Tests run in real Chromium via @web/test-runner-playwright, but no playwright.config / e2e dir (ambiguous, so fail)"),
  (2, "Runtime: ReactDOMServerIntegration* + fixtures; compiler: playground playwright.config.js; devtools-extensions: none of its own"),
  (1, "test_txt2img/test_img2img call the live API server that CI starts with `launch.py --test-server`")),
 ("unit_tests_runnable", 2, "app", TE, "Tests runnable locally",
  (1, "`npm test` (verified week 4: 868 passed, 3 skipped, ~40 s)"),
  (3, "`yarn test` (jest-cli wrapper), `yarn test --project devtools`, compiler `yarn test` (not executed in this audit)"),
  (0, "pytest needs a running server on 127.0.0.1:7860 with a full torch install and model; no single local test command documented")),
 ("test_performance_tracking", 4, "app", TE, "Test performance tracking",
  (0, "No timing reports"), (0, "Tests are sharded by file size (sizeBalancedSequencer), not timed"),
  (0, "No timing reports")),
 ("flaky_test_detection", 4, "app", TE, "Flaky test detection", (None, NOGH), (None, NOGH), (None, NOGH)),
 ("test_coverage_thresholds", 2, "app", TE, "Coverage thresholds",
  (0, "web-test-runner `coverage: true` but no threshold"), (0, "No coverageThreshold"),
  (0, "pytest-cov / coverage run in CI with no --cov-fail-under")),
 ("test_naming_conventions", 3, "app", TE, "Test naming conventions",
  (1, "web-test-runner.config.mjs `files` globs test/attributes/**, test/core/**"),
  (3, "jest testRegex `/__tests__/...` in scripts/jest/config.base.js; compiler jest.config.js"),
  (1, "pytest configured in pyproject.toml; all files follow test_*.py")),
 ("test_isolation", 4, "app", TE, "Test isolation",
  (1, "web-test-runner runs each file in its own browser page, concurrently by default"),
  (3, "Jest workers + `--shard` matrix in CI for runtime, devtools and compiler"),
  (0, "All tests share one live server process; no xdist/randomization")),
 # ---------------- Documentation
 ("readme", 1, "repo", DO, "README", (1, "README.md with install + hacking guide"),
  (1, "README.md with installation/usage"), (1, "README.md with detailed per-OS install")),
 ("agents_md", 2, "repo", DO, "AGENTS.md",
  (0, "No AGENTS.md (or CLAUDE.md) at root"),
  (0, "No AGENTS.md. A 359-char CLAUDE.md + .claude/instructions.md exist but are not what this criterion checks"),
  (0, "No AGENTS.md")),
 ("automated_doc_generation", 2, "repo", DO, "Automated doc generation",
  (1, "`types-generate` emits .d.ts from JSDoc; `web-types-generate` builds IDE metadata from www/ docs"),
  (1, "`extract-errors` generates error-code docs; `generate-changelog`; compiler `eslint-docs`"),
  (0, "None")),
 ("skills", 3, "repo", DO, "Skills configured", (0, "None"),
  (1, ".claude/skills/{test,verify,fix,flow,flags,...}/SKILL.md with frontmatter; compiler/.claude/skills"),
  (0, "None")),
 ("documentation_freshness", 3, "repo", DO, "Documentation freshness",
  (1, "README.md changed 2026-09-22"), (1, "README.md changed within 180 days"),
  (0, "Last commit to the repo is 2024-07-27")),
 ("service_flow_documented", 3, "repo", DO, "Architecture documented",
  (0, "No architecture docs or diagrams for src/htmx.js"),
  (1, "compiler/docs/DESIGN_GOALS.md, DEVELOPMENT_GUIDE.md, rust-port plans; .claude/instructions.md package map"),
  (0, "Architecture only on the GitHub wiki, not in repo")),
 ("agents_md_validation", 4, "repo", DO, "AGENTS.md validation", (0, "Prerequisite agents_md fails"),
  (0, "Prerequisite agents_md fails"), (0, "Prerequisite agents_md fails")),
 ("runbooks_documented", 2, "repo", DO, "Runbooks documented", (0, "None"), (0, "None"),
  (0, "Wiki troubleshooting pages are user help, not runbooks")),
 ("api_schema_docs", 3, "app", DO, "API schema docs", (None, "Library, no HTTP API"),
  (None, "Libraries, no HTTP API"),
  (0, "FastAPI server (modules/api) serves /docs at runtime but no OpenAPI file is committed")),
 # ---------------- Dev Environment
 ("devcontainer", 2, "repo", DE, "Devcontainer", (0, "None"),
  (0, "None (.codesandbox/ is for CI sandboxes)"), (0, "None")),
 ("env_template", 1, "repo", DE, "Environment template",
  (1, "CONTRIBUTING.md documents the one env var, CHROME_PATH"),
  (0, "No .env.example; RELEASE_CHANNEL etc. undocumented in README"),
  (1, "webui-user.sh / webui-user.bat are commented env templates (COMMANDLINE_ARGS, TORCH_COMMAND, ...)")),
 ("single_command_setup", 3, "repo", DE, "Single command setup",
  (1, "README: `npm install` then `npx serve`"), (0, "Not documented in README"),
  (1, "README: run `./webui.sh` (creates venv, installs, launches)")),
 ("local_services_setup", 2, "repo", DE, "Local services setup", (None, "No external services"),
  (None, "No external services"), (None, "No external services (model weights, not services)")),
 ("devcontainer_runnable", 3, "repo", DE, "Devcontainer runnable", (None, "devcontainer CLI not installed"),
  (None, "devcontainer CLI not installed"), (None, "devcontainer CLI not installed")),
 ("database_schema", 2, "app", DE, "Database schema", (None, "No database"), (None, "No database"),
  (None, "No database")),
 # ---------------- Code Quality
 ("large_file_detection", 3, "repo", CQ, "Large file detection",
  (0, "None; src/htmx.js is a single 5,393-line file"), (0, ".gitattributes is `* text=auto` only, no max-lines"),
  (0, "None")),
 ("tech_debt_tracking", 3, "repo", CQ, "Tech debt tracking", (0, "None"), (0, "None"),
  (0, "pylint fixme would cover it, but .pylintrc disables W")),
 ("cyclomatic_complexity", 5, "app", CQ, "Cyclomatic complexity", (0, "None"),
  (0, "eslint `complexity: OFF`"), (0, "ruff C90 selected but C901 explicitly ignored")),
 ("dead_code_detection", 3, "app", CQ, "Dead code detection", (0, "eslint no-unused-vars is turned off"),
  (0, "Only no-unused-vars; no knip/no-unused-modules"), (0, "Only ruff defaults; no vulture")),
 ("duplicate_code_detection", 3, "app", CQ, "Duplicate code detection", (0, "None"), (0, "None"), (0, "None")),
 ("code_modularization", 4, "app", CQ, "Code modularization",
  (None, "Single-file library; module boundaries not meaningful"), (0, "No boundary enforcement tooling"),
  (0, "No import-linter")),
 ("n_plus_one_detection", 4, "app", CQ, "N+1 detection", (None, "No database"), (None, "No database"),
  (None, "No database")),
 ("heavy_dependency_detection", 4, "app", CQ, "Heavy dependency detection",
  (0, "Ships a browser bundle; dist.sh gzips it but nothing checks size"),
  (1, "sizebot (runtime_sizebot_comment.yml) reports bundle size deltas for runtime builds only"),
  (None, "Server app, not bundled")),
 ("unused_dependencies_detection", 3, "app", CQ, "Unused dependencies detection", (0, "None"), (0, "None"),
  (0, "None")),
 ("code_quality_metrics", 4, "app", CQ, "Code quality metrics",
  (1, "Coverage enabled in web-test-runner config"), (None, NOGH),
  (1, "`coverage run` + pytest-cov in run_tests.yaml")),
 # ---------------- Observability
 ("structured_logging", 2, "app", OB, "Structured logging",
  (0, "Only a pluggable `htmx.logger` hook; no logger module"), (0, "No logging library"),
  (1, "modules/logging_config.py (RichHandler, tqdm-aware) is a dedicated logger module")),
 ("distributed_tracing", 3, "app", OB, "Distributed tracing", (0, "None"), (0, "None"), (0, "None")),
 ("metrics_collection", 3, "app", OB, "Metrics collection", (0, "None"), (0, "None"), (0, "None")),
 ("error_tracking_contextualized", 2, "app", OB, "Error tracking", (0, "None"), (0, "None"),
  (0, "modules/errors.py prints tracebacks; no Sentry etc.")),
 ("alerting_configured", 3, "app", OB, "Alerting", (0, "None"),
  (0, "Discord notify workflows announce PRs; no alerting"), (0, "None")),
 ("deployment_observability", 4, "app", OB, "Deployment observability", (0, "None"), (0, "None"), (0, "None")),
 ("health_checks", 3, "app", OB, "Health checks", (None, "Library"), (None, "Libraries"),
  (0, "Server exposes no /health endpoint; CI uses wait-for-it on the port")),
 ("circuit_breakers", 4, "app", OB, "Circuit breakers", (None, "Library"), (None, "Libraries"),
  (0, "Model downloads have no retry/backoff wrapper")),
 ("profiling_instrumentation", 4, "app", OB, "Profiling", (None, "Library"), (None, "Libraries"),
  (1, "modules/profiling.py wraps torch.profiler (opts.profiling_enable)")),
 ("error_to_insight_pipeline", 5, "app", OB, "Error-to-insight pipeline", (0, "None"), (0, "None"), (0, "None")),
 ("product_analytics_instrumentation", 3, "app", OB, "Product analytics", (0, "None"), (0, "None"), (0, "None")),
 # ---------------- Security & Governance
 ("branch_protection", 2, "repo", SG, "Branch protection", (None, NOGH + " (needs admin)"),
  (None, NOGH + " (needs admin)"), (None, NOGH + " (needs admin)")),
 ("secret_scanning", 3, "repo", SG, "Secret scanning", (None, NOGH), (None, NOGH), (None, NOGH)),
 ("codeowners", 2, "repo", SG, "CODEOWNERS", (0, "None"), (0, "None"), (1, "CODEOWNERS: `* @AUTOMATIC1111`")),
 ("automated_security_review", 2, "repo", SG, "Automated security review", (None, NOGH), (None, NOGH),
  (None, NOGH)),
 ("dependency_update_automation", 2, "repo", SG, "Dependency update automation", (0, "None"),
  (0, ".github/dependabot.yml exists but sets open-pull-requests-limit: 0 and ignores \"*\", so it never opens PRs"),
  (0, "None")),
 ("gitignore_comprehensive", 1, "repo", SG, "Gitignore comprehensive",
  (0, "No .env entry; dist/ is deliberately committed"), (0, "No .env entry"), (0, "No .env entry")),
 ("privacy_compliance", 4, "repo", SG, "Privacy compliance", (None, "Library"), (None, "Library"),
  (None, "Local tool, collects no user data")),
 ("secrets_management", 2, "repo", SG, "Secrets management",
  (0, "No secrets pattern (CI uses none)"), (1, "Workflows use `secrets.*` (npm, Discord webhooks)"),
  (0, "No secrets pattern")),
 ("issue_templates", 2, "repo", SG, "Issue templates",
  (0, "None (CONTRIBUTING.md: \"We don't have an issue template yet\")"),
  (1, "bug_report.md, compiler_bug_report.yml, devtools_bug_report.yml"), (1, "bug_report.yml, feature_request.yml")),
 ("issue_labeling_system", 2, "repo", SG, "Issue labeling system",
  (0, "24 labels with type (bug, enhancement) and area (extension, website), but no priority"),
  (0, "76 labels: `Type:` and `Component:` families, but no priority"),
  (0, "17 labels: type + platform, no priority")),
 ("backlog_health", 4, "repo", SG, "Backlog health", (None, NOGH), (None, NOGH), (None, NOGH)),
 ("pr_templates", 2, "repo", SG, "PR templates", (1, ".github/PULL_REQUEST_TEMPLATE.md"),
  (1, ".github/PULL_REQUEST_TEMPLATE.md"), (1, ".github/pull_request_template.md")),
 ("pii_handling", 3, "app", SG, "PII handling", (None, "No personal data"), (None, "No personal data"),
  (None, "Local tool, no personal data")),
 ("log_scrubbing", 3, "app", SG, "Log scrubbing", (0, "None"), (0, "None"), (0, "None")),
 ("dast_scanning", 4, "app", SG, "DAST scanning", (None, "Library"), (None, "Libraries"),
  (0, "Web server, no DAST in CI")),
]

# Report-style action items: the 2-3 steps toward the next level, as Droid frames them.
ACTIONS = {
    "htmx": [
        "Add `.env*` (keeping `.env.example`) to .gitignore and add Prettier (`.prettierrc`) so Level 1 criteria pass",
        "Add AGENTS.md at the root documenting `npm ci`, `npm test`, `npm run format` and `npm run dist`",
        "Add husky + lint-staged pre-commit hooks running `npm run lint`, and add .github/ISSUE_TEMPLATE/",
    ],
    "react": [
        "Add `.env` to .gitignore and an .env.example documenting RELEASE_CHANNEL and other build variables",
        "Add AGENTS.md at the root with `yarn`, `yarn build`, `yarn test`, `yarn flow`, `yarn linc`",
        "Add pre-commit hooks (husky + lint-staged running `yarn prettier` and `yarn linc`) and a coverage threshold",
    ],
    "sdwebui": [
        "Add a type checker (mypy config in pyproject.toml) and a formatter (`ruff format`) to pass Level 1",
        "Add AGENTS.md documenting setup, the test-server command and pytest invocation",
        "Add .pre-commit-config.yaml (ruff) and enable Dependabot for requirements files",
    ],
}

assert len(C) == 81, len(C)
assert len({c[0] for c in C}) == 81
assert sum(c[2] == "repo" for c in C) == 43 and sum(c[2] == "app" for c in C) == 38


def den(repo, scope):
    return 1 if scope == "repo" else len(APPS[repo])


def frac(repo, i, c):
    n = c[5 + i][0]
    return None if n is None else n / den(repo, c[2])


def band(rate):
    return 1 + min(4, int(rate * 100 // 20))


summary = {}
for i, r in enumerate(REPOS):
    vals = [(c, frac(r, i, c)) for c in C]
    scored = [(c, v) for c, v in vals if v is not None]
    rate = sum(v for _, v in scored) / len(scored)
    lvl_stats = {}
    for L in range(1, 6):
        s = [v for c, v in scored if c[1] == L]
        lvl_stats[L] = (sum(s), len(s))
    gated = 1
    for L in range(1, 5):
        p, n = lvl_stats[L]
        if n and p / n >= 0.8:
            gated = L + 1
        else:
            break
    pill = {}
    for P in PILLARS:
        s = [v for c, v in scored if c[3] == P]
        pill[P] = (sum(s), len(s))
    failed = {P: [(c[4], c[1], c[5 + i][0], den(r, c[2])) for c, v in scored if c[3] == P and v < 1]
              for P in PILLARS}
    blocking = [(c[4], c[5 + i][0], den(r, c[2])) for c, v in scored if c[1] == gated and v < 1]
    summary[r] = dict(rate=rate, band=band(rate), gated=gated, scored=len(scored),
                      skipped=81 - len(scored), levels=lvl_stats, pillars=pill,
                      failed=failed, blocking=blocking)

    # ---- raw report in Droid's output format
    lines = [f"# Agent-Readiness Report: {NAMES[r]}", "",
             "> Manual audit following Droid's `/readiness-report` rubric (81 criteria). See writeup for method.",
             "", "# Level",
             f"Level {band(rate)} by Droid's pass-rate bands: {rate:.1%} over {len(scored)} scored "
             f"criteria ({81 - len(scored)} skipped). Under the docs' gated rule (>=80% of each lower "
             f"level) it is Level {gated}.",
             "", "# Applications"]
    for k, (p, d) in enumerate(APPS[r], 1):
        lines.append(f"{k}. {p} - {d}")
    lines += ["", "# Criteria"]
    for P in PILLARS:
        ps, pn = pill[P]
        lines += ["", f"**{P}** ({round(ps, 2):g}/{pn} = {ps / pn:.0%})" if pn else f"**{P}** (all skipped)"]
        for c in C:
            if c[3] != P:
                continue
            n, why = c[5 + i]
            sc = "skipped" if n is None else f"{n}/{den(r, c[2])}"
            lines.append(f"- {c[4]} (L{c[1]}, {c[2]}): {sc} - {why}")
    lines += ["", "# Level breakdown"]
    for L in range(1, 6):
        p, n = lvl_stats[L]
        lines.append(f"- Level {L}: {round(p, 2):g}/{n} ({p / n:.0%})" if n else f"- Level {L}: none scored")
    lines += ["", "# Action Items"] + [f"- {a}" for a in ACTIONS[r]]
    with open(os.path.join(OUT, f"{r}.md"), "w") as f:
        f.write("\n".join(lines) + "\n")

# (summary printed below)
for r, s in summary.items():
    print(f"\n=== {r}: rate {s['rate']:.1%} band L{s['band']} gated L{s['gated']} scored {s['scored']} skipped {s['skipped']}")
    print("levels:", {L: f"{p:g}/{n}" for L, (p, n) in s["levels"].items()})
    print("pillars:", {P: f"{p:g}/{n}" for P, (p, n) in s["pillars"].items()})
    print("blocking:", s["blocking"])
