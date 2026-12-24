# Claude Code Instructions

Project guidance for Claude Code (CLI, IDE, and the GitHub Action). The same conventions apply to GitHub Copilot --- see [`.github/copilot-instructions.md`](.github/copilot-instructions.md), which is the source of truth for style.

## Project context

`wai` (Working with AI) is a Morrison Lab [Quarto](https://quarto.org/) website collecting the lab's notes on working responsibly and effectively with AI coding assistants --- policies, coding agents, and the pull-request workflow. It was migrated out of the [UCD-SERG Lab Manual](https://ucd-serg.github.io/lab-manual/)'s "Working with AI" chapter, and is built from the [`qwt` (Quarto Website Template)](https://github.com/Morrison-Lab/qwt). Published at <https://Morrison-Lab.github.io/wai/>.

Write for lab members first, then for anyone setting up agents to work on research code.
This site explains practice to people; [`ai-config`](https://github.com/Morrison-Lab/ai-config) holds the rules that agents load.
`chapters/pr-workflow-with-agents.qmd` summarizes the longer rules for people and links to each full rule in ai-config;
when a rule changes in ai-config, update its summary here.
Short text that both need word for word is written once, in ai-config, and copied here into `shared/workflow/` (see "Vendored ai-config fragments" below).
Nothing is copied from this site into ai-config.

Authoritative style guides: [psw](https://morrison-lab.github.io/psw/) for prose, [psc](https://morrison-lab.github.io/psc/) for code, and the [UCD-SERG Lab Manual](https://ucd-serg.github.io/lab-manual/) for collaboration.

## Repository layout

- `index.qmd`, `chapters/`, `appendix-*.qmd` --- Quarto source pages
- `references.qmd` --- standalone reference page; excluded from the default website
  render (`!references.qmd` in `_quarto-website.yml`), so it isn't part of the
  normal site build
- `_quarto.yml`, `_quarto-website.yml` --- Quarto project + website config
- `_extensions/` --- vendored Quarto extensions
- `macros/` --- git submodule for shortcode/macro definitions (see `.gitmodules`)
- `shared/workflow/` --- copies of `Morrison-Lab/ai-config` workflow fragments
  that chapters include, refreshed by
  `scripts/vendor-ai-config-fragments.py` (do not edit those copies by hand)
- `scripts/` --- maintainer scripts run by hand; their `test_*.py` unit tests do run in CI
- `R/`, `man/`, `DESCRIPTION`, `NAMESPACE` --- the project is also a small R package
- `references.bib` --- BibTeX bibliography
- `styles.css` --- website styling; `styles-reveal.scss`, `qwt-reveal-toggle.html`, and the `revealjs-*.lua` filters drive the reveal.js slide output
- `assets/`, `images/` --- static image and asset files (site pages, docs, CI/PR screenshots)
- `.github/workflows/` --- CI workflow definitions
- `.github/scripts/` --- helper scripts used by workflows (spell check, ruleset application)
- `.github/instructions/` --- path-scoped Copilot rules that attach by file glob (see `.github/copilot-instructions.md`)
- `CONTRIBUTING.md` --- contributor guide
- `_site/`, `_freeze/`, `.quarto/` --- build artifacts (do not edit by hand)

## Style conventions

Mirrors [`.github/copilot-instructions.md`](.github/copilot-instructions.md). Key points:

- **Lists of 3+ items**: use bullet lists rather than comma-separated prose. Always leave a blank line before a markdown bullet list (especially in `.qmd` files).
- **Code chunks**: HTML output folds code by default (the site config sets `code-fold: true` with `code-tools: true`, as rme does). Keep the default when the *output* (plot, table) is the point and the code is incidental. Set `#| code-fold: false` on tutorial code, short examples, code that is the main focus, or chunks where the console output is the main content.
- **R style**: respect `.lintr.R`. Run `lintr::lint_dir()` before declaring R changes done.
- **Quarto chunks**: prefer chunk options as YAML-style `#|` directives, not as inline `r, opt = val` arguments.

## Working in this repo

- **Don't edit generated files**: `README.md` is built from `README.Rmd`; `_site/` and `_freeze/` are build outputs.
- **Local preview**: `quarto preview` (live reload). Full build: `quarto render`. When verifying a single edited page, render just that page (`quarto render <file>.qmd --to html`) rather than the whole site --- the `/render` command is for the full build.
- **Submodules**: see `.gitmodules` for the current set (`macros/`).
  Run `git submodule update --init --recursive` after cloning.
- **Vendored ai-config fragments**: `chapters/pr-workflow-with-agents.qmd` and
  `chapters/coding-agents.qmd` include `shared/workflow/copilot-review-before-human.md` and `shared/workflow/prompt-formats.md`, copies of `Morrison-Lab/ai-config` fragments.
  To pick up upstream changes, run `python3 scripts/vendor-ai-config-fragments.py`
  and commit the result rather than editing the copies.
  Pass file names (`... prompt-formats.md`) to refresh only those.
- **Spell check**: words go in `inst/WORDLIST` (see `.github/workflows/check-spelling.yaml`). Update the wordlist instead of disabling the check. The workflow runs two passes: the package check (`README`, `DESCRIPTION`, `man/`, and `vignettes/`) and `.github/scripts/spellcheck-chapters.R` over `index.qmd`, `appendix-*.qmd`, `chapters/**/*.qmd`, and `shared/**/*.md`. Run that script locally before pushing prose; backtick file paths and code identifiers rather than adding them to the wordlist. Add words to `inst/WORDLIST` by hand: `spelling::update_wordlist()` rebuilds the file from the package check alone and drops every chapter-only word. A wordlist entry containing a digit (`GSM8K`, `MiniF2F`) never matches, because hunspell splits a token at the digit and looks up the fragments; put such names in code spans instead.
- **Link check**: tuned in `lychee.toml`; prefer fixing broken links over adding exceptions.
- **Other CI checks**: workflows also verify bibliography DOIs (`check-bibliography-dois.yml`) and flag non-standard characters (`check-non-standard-chars.yaml`). Fix the flagged source rather than relaxing the check.
- **Dependencies**: Dependabot auto-updates the git submodules listed in `.gitmodules` and GitHub Actions (see `.github/dependabot.yml`); don't bump those by hand unless a PR needs it.

## Pull request expectations

- Keep PRs scoped --- bug fixes shouldn't smuggle in refactors.
- Write commit messages and PR descriptions explaining the *why*, not just the *what*.
- Don't bypass CI failures (spell check, link check, lint, bibliography DOIs, non-standard chars) --- fix the underlying issue.
- Don't commit `_site/` or `_freeze/` changes unless that is genuinely the intent of the PR.

## Things to avoid

- Adding new top-level dependencies (R packages, Quarto extensions) without a clear reason; keep the build lean.
- Reformatting unrelated files.
- Inventing URLs or citations --- only use sources actually present in `references.bib` or explicitly provided.

<!-- ai-config:begin (managed by Morrison-Lab/ai-config scripts/wire-repo-config.py) -->
## Cross-project agent rules (ai-config)

This repository follows the maintainer's cross-project agent rules in
[Morrison-Lab/ai-config](https://github.com/Morrison-Lab/ai-config).
If your harness has not already loaded them (Claude Code loads them through
the ai-config plugin), read
[AGENTS.md](https://github.com/Morrison-Lab/ai-config/blob/main/AGENTS.md)
before starting work, and follow it alongside this file.
This file's own instructions add to those rules, and win only where they are
more specific.
<!-- ai-config:end -->
