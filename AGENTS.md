# Agent notes: Learning Statistics with Python, A Bayesian Edition

A Quarto book at the repository root: `_quarto.yml`, one `.qmd` per chapter,
data in `data/`, images in `img/`, citations in `references.bib`. Build with
`pixi run render`. The plan, the chapter-by-chapter treatment, and the
decisions behind it are recorded in Eli's wiki at
`~/Dropbox/projects/pkm/pkm/wiki/research/lsp-bayesian-edition/`; read
`port-plan.md` there before revising a chapter.

- **Language and decisions:** `GLOSSARY.md` holds the book's terms with what
  to avoid for each, and `docs/decisions/` holds its structural decisions.
  Read both before revising a chapter; new prose uses the glossary's terms.
- **The text is CC BY-SA 4.0, by Danielle Navarro and Ethan Weed.** Keep their
  credit on the preface and in the README. New text is under the same license.
- **The byline is Navarro, Weed, Knaap, in that order.** The preface's note
  credits the core to the first two and the Bayesian addition, with any errors,
  to Knaap; it is signed, because its "my" is his and the chapters' "I" is not.
- **Chapters 1 and 2 and *Spatial models* are new, and none says "I"** outside the Bayes' rule
  footnote in Chapter 2, whose wording is Knaap's own and stays as he wrote it.
- **The text descends from Weed's notebooks, converted from Jupyter Book.** The
  conversion turned glue figures into labeled cells (`#| label: fig-…`),
  section targets into `{#sec-…}` ids, and `{cite}` roles into `[@key]`.
- **The book runs on `bayesplain` 0.7.0** (`pixi.toml` pins `~=0.7.0`); every chapter that runs an analysis sets `bp.set_seed(12345)` in its first `bayesplain` cell. Multiple regression, interactions, and the robust
  alternative to the rank tests use Bambi, and the spatial chapter uses
  `neighbayes`.
- **No `print()` in book code.** A cell ends on the result it shows; labeled
  values are a pandas Series or DataFrame, which Quarto displays natively, so a
  table needs no Styler or markdown conversion. A captioned one is labeled
  `tbl-`, with its `tbl-cap` quoted on one line, because a caption in a `|`
  block breaks the table.
- **Code cells are formatted with ruff.** Run `pixi run format` before
  rendering; `ruff.toml` holds the settings (lines of 80 characters, which fit
  the page). Inline code in the prose follows the same style by hand:
  `paired=True`, double quotes. A cell whose spacing is the lesson sits between
  `<!-- fmt: off -->` and `<!-- fmt: on -->`.
- **`_freeze/` is committed, and the site is built from it.** After editing a
  chapter, run `pixi run render` and commit its `_freeze/` folder with it. Never
  render outside pixi: `tools/require-pixi.ts` stops it, because the results
  would come from another environment's packages.
- **A narrative citation is `@key` or `Name [-@key]`**, never `[@key]`, which
  prints a parenthesis in the middle of the sentence. A link always has text:
  `[](#sec-x)` renders as nothing.
- **Figures are drawn with seaborn**, matplotlib only for what seaborn lacks, and
  carry no styling code: `matplotlibrc` in the root sets the palette, fonts, and
  borders for every chapter. A panel figure is about 10 inches wide, so its text
  stays legible at page width. A figure cell ends in `plt.show()`, never
  `plt.close()`, which leaves the page with a caption and no image.
- **Every figure has a `fig-alt`** that says what it shows; the caption does
  not repeat it.
- **The look is in `ssus/`.** `_brand.yml` and `_brand-dark.yml` are copies of
  `~/Dropbox/projects/ssus-lab-brand/quarto/` with IBM Plex Serif as the base
  face; `book.scss` and `book-dark.scss` are the book's own.
- **Upstream is `ethanweed/pythonbook`.** Its layout (`Chapters/*.ipynb`) no
  longer matches this one, so take later upstream changes by hand, chapter by
  chapter.
