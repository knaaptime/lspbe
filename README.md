# Learning Statistics with Python: A Bayesian Edition

A Bayesian edition of *Learning Statistics with Python*, Ethan Weed's Python
adaptation of Danielle Navarro's
[*Learning Statistics with R*](https://learningstatisticswithr.com). Each
analysis is taught through its posterior, with the frequentist test reported
beside it, using [`bayesplain`](https://github.com/knaaptime/bayesplain).
Chapters beyond what `bayesplain` covers use [Bambi](https://bambinos.github.io/bambi/)
and, for spatial models, [`neighbayes`](https://github.com/knaaptime/neighbayes).

Read it at <https://knaaptime.com/lspbe/>. The text descends from
[`ethanweed/pythonbook`](https://github.com/ethanweed/pythonbook)

## Building

The environment is managed with [pixi](https://pixi.sh):

```sh
pixi run render    # build the book into _book/
pixi run preview   # serve it locally and rebuild on save
pixi run check     # look for missing figures, dead links, and missing alt text
pixi run format    # format the code cells with ruff
```

Chapters execute when rendered, and `freeze: auto` keeps the results of
unchanged chapters in `_freeze/`, which is committed. `cache: true` spares a
chapter whose prose changed and whose code did not; after a package update, run
`pixi run quarto render --cache-refresh` so that no old result is reused. Quarto run outside pixi
stops with a message, because it would execute chapters in whichever Python is
active.

## Publishing

A push to `main` runs `.github/workflows/publish.yml`, which builds the book from
`_freeze/` and deploys it to GitHub Pages. The workflow executes nothing, so
the published output is the output that was checked against the text. After
editing a chapter, run `pixi run render` and commit the chapter with its
folder in `_freeze/`; a chapter pushed without its new results fails the build.


## Authors

Danielle Navarro, Ethan Weed, and Elijah Knaap. All of the core of the book is
Navarro's and Weed's work, and the Bayesian addition is Knaap's. The Bayesian
edition was made independently of them. Anything good here belongs to them; any
errors are his.

## License

*Learning Statistics with Python* is by Danielle Navarro and Ethan Weed and is
licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
This edition is a derivative of it and is released under the same license; see
`LICENSE`.
