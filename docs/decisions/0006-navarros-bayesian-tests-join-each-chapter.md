# Navarro's Bayesian tests join the chapters on each test

Navarro's chapter on Bayesian statistics runs a Bayesian version of each test with R's `BayesFactor` package. *Learning Statistics with Python* left those sections unwritten, so decision 0003 counted them as superseded by the posterior sections. Their prose is worth keeping: how a table's sampling plan enters its Bayes factor, how to write up a Bayesian result, why a barely significant difference can be negligible evidence, and what dropping a predictor does to a regression. Each passage joins the chapter on its test, after the posterior (decision 0002), rather than forming a chapter of its own.

`bayesplain` reproduces the Bayes factors for the tables and the *t* tests. Regression with several predictors belongs to Bambi, so the Bayes factors there come from the Bambi fit, through ArviZ's `bayes_factor()`, which divides the posterior density at zero by the prior density. Two limits come with that method. It needs posterior draws near zero, so never pass a predictor whose posterior lies far from zero: ArviZ prints a meaningless number without a warning. And it needs a prior whose density at zero the draws can estimate; the normal priors in Bambi work, and a Cauchy prior does not.

Navarro treats the Chapek 9 study as fixing only the total of 180 people (a Bayes factor of 16:1). The text describes finding "a bunch of robots and a bunch of humans", so this edition treats the two species' totals as fixed (9:1) and shows both.

Navarro's Bayesian ANOVA stays out: the factorial designs left with the factorial chapter (decision 0005), and for one factor the pairwise Bayes factors of `compare_groups()` name the groups that differ, which a single Bayes factor for all the groups cannot.
