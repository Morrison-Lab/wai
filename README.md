
<!-- README.md is generated from README.Rmd. Please edit that file -->

# wai (<u>W</u>orking with <u>AI</u>)

<!-- badges: start -->

<!-- badges: end -->

Morrison Lab notes on working responsibly and effectively with AI coding
assistants: what they are, how to use them, and the policies lab members
follow. They are written first for lab members, and then for anyone
setting up AI agents to work on research code. The notes are published
as a [Quarto](https://quarto.org/) website at
<https://Morrison-Lab.github.io/wai/>.

The content was migrated out of the "Working with AI" chapter of the
[UCD-SERG Lab Manual](https://ucd-serg.github.io/lab-manual/). That
chapter had grown large enough to deserve a dedicated site. The home
page's [Where things
live](https://Morrison-Lab.github.io/wai/#sec-where-things-live) section
says how this site differs from the lab's agent rules
([`ai-config`](https://github.com/Morrison-Lab/ai-config)) and its
guides to [scientific computing](https://morrison-lab.github.io/psc/)
and [scientific writing](https://morrison-lab.github.io/psw/).

> **Technology in rapid evolution.** As of early 2026, AI
> coding-assistant technology is changing extremely rapidly, and we are
> still figuring out how to use these tools well. Treat everything here
> as provisional --- best practices and capabilities keep moving.

## Contents

The site is organized into three main chapters:

- **[Policies for Using AI](chapters/ai-use-policies.qmd)** ---
  responsibility for validation, disclosure, attribution, and using AI
  for journal articles
- **[Coding Agents](chapters/coding-agents.qmd)** --- what language
  models, coding agents, and harnesses are; how to work with them; their
  benefits and hazards; and how to configure your environment
- **[Pull-Request Workflow with
  Agents](chapters/pr-workflow-with-agents.qmd)** --- filing issues,
  claiming work, and driving a pull request to a clean, mergeable state

The sections that chapters include live under `chapters/ai-tools/`, in
one folder per chapter.

## Reading the notes

The rendered site is the easiest way to read the notes:
<https://Morrison-Lab.github.io/wai/>. Each page is also available as
RevealJS slides (`-slides.html`), a PDF handout (`-handout.pdf`), and a
Word document (`.docx`).

## Building locally

You need [Quarto](https://quarto.org/docs/get-started/) installed. This
project uses Quarto's
[`llms-txt`](https://quarto.org/docs/websites/website-llms.html) website
option, which requires **Quarto 1.9.36 or newer**.

Clone the repository and its submodule (`macros/`):

``` bash
git clone https://github.com/Morrison-Lab/wai.git
cd wai
git submodule update --init --recursive
```

Preview with live reload while editing:

``` bash
quarto preview
```

Render the complete site (output lands in `_site/`):

``` bash
quarto render
```

## Repository layout

    .
    ├── index.qmd                # Site homepage
    ├── chapters/                # Chapter sources
    │   ├── ai-use-policies.qmd
    │   ├── coding-agents.qmd
    │   ├── pr-workflow-with-agents.qmd
    │   └── ai-tools/            # Included sections, one folder per chapter
    ├── references.qmd           # Standalone references page
    ├── references.bib           # BibTeX bibliography
    ├── _quarto.yml              # Quarto project configuration
    ├── _quarto-website.yml      # Website configuration (navbar, theme, URLs)
    ├── _extensions/             # Vendored Quarto extensions
    ├── macros/                  # Git submodule: shared shortcode/macro definitions
    ├── R/, man/, DESCRIPTION    # The project is also a small R package
    ├── styles.css               # Website styling
    ├── inst/WORDLIST            # Accepted spellings for the spell-check workflow
    ├── lychee.toml              # Link-checker configuration
    └── .github/workflows/       # CI: publish, PR preview, spell/link/lint checks

See [`CLAUDE.md`](CLAUDE.md) for a fuller description of the repository
conventions and CI checks.

## Contributing

Contributions are welcome --- see [`CONTRIBUTING.md`](CONTRIBUTING.md)
for the branch-and-PR workflow, and open an issue to discuss larger
changes.

## License

Released under the MIT License --- see [`LICENSE`](LICENSE).

## Acknowledgments

Built from the [`qwt` (Quarto Website
Template)](https://github.com/Morrison-Lab/qwt), whose structure is
based on the [UCD-SERG Lab
Manual](https://github.com/UCD-SERG/lab-manual), adapted in turn from
the [Benjamin-Chung Lab
Manual](https://jadebc.github.io/lab-manual/index.html).
