# Learning Statistics with Python, A Bayesian Edition: glossary

Thesis of Part 4: a posterior distribution answers the question an analyst brings to data, how large a quantity probably is and how probably it clears a threshold that matters, so inference is taught from the posterior, and the sampling distribution, confidence interval, and *p*-value are taught as the frequentist answers to a different question that every reader must still be able to read.

New prose uses these terms. Ported text from *Learning Statistics with Python* is brought to them where it is rewritten.

## Terms

**Frequentist statistics, Bayesian statistics**:
The two traditions the book teaches. A frequentist treats a probability as a long-run frequency and asks how often data like these would occur if a hypothesis were true. A Bayesian treats a probability as a degree of belief and asks how probable the hypothesis is, given these data.
_Avoid_: classical, orthodox, traditional (for the tradition; Gelman, Hill, and Vehtari's quoted "classical" stays)

**Counterpart**:
A frequentist concept and the Bayesian concept that does the same job in an analysis, such as the confidence interval and the credible interval. Counterparts answer different questions. The frequentist *results* reported beside a posterior are its frequentist twin, below.
_Avoid_: equivalent, translation

**Prior**:
The probability distribution stating what is assumed about a quantity before the data are seen. It is one of the assumptions every inference rests on, stated openly.
_Avoid_: bias (for the prior itself), belief alone without the distribution

**Likelihood**:
The probability of the observed data at each possible value of the unknown quantity. Bayes' rule combines it with the prior.
_Avoid_: likelihood as a synonym for probability

**Bayes' rule**:
The rule that turns a prior and data into a posterior, $P(h \mid d) = P(d \mid h) P(h) / P(d)$. Spelled with the bare apostrophe, the conventional form, though the standard rule for possessives gives *Bayes's*; a footnote at the term's first use in the book (bayesian-and-frequentist-statistics.qmd) says so.
_Avoid_: Bayes's rule, Bayes rule, Bayes' theorem (keep one name)

**Posterior**:
The probability distribution of a quantity given the data and the prior, obtained by Bayes' rule. Every Bayesian result in the book is a summary of a posterior.
_Avoid_: posterior belief (outside the probability chapter's account of degrees of belief)

**Credible interval**:
An interval that contains the quantity with a stated posterior probability, such as 95%. Name the kind where it matters: the *highest-density interval*, `bayesplain`'s default, or the *equal-tailed* interval.
_Avoid_: posterior interval, Bayesian confidence interval

**Threshold**:
A value of a quantity that matters for a decision, such as a difference large enough to act on. The posterior gives the probability that the quantity exceeds it, the *probability of clearing a threshold*; with a threshold at the value of no effect (zero for a difference, the chance rate for a proportion), the probability of a direction.
_Avoid_: cutoff, criterion (for the value of the quantity; *criterion* stays for a decision rule)

**Bayes factor**:
The ratio of how well two hypotheses predict the observed data, typically a point hypothesis, such as an effect of exactly zero, against its alternative. It answers whether at all, where the posterior answers how large.
_Avoid_: evidence ratio, posterior odds (which equal the Bayes factor only when the prior odds are 1)

**Posterior predictive check**:
A check of a fitted model against the data it was fitted to: data sets simulated from the posterior are compared with the observed data on features the model does not fit directly, such as a sample's minimum or skewness. Introduced in comparing-two-means.qmd (`#sec-predictive-check`).
_Avoid_: goodness-of-fit test (for the check), model validation

**Posterior predictive *p*-value**:
The share of replicated values of a statistic above the observed value, half of any ties included. It is a *p*-value in form, computed from the posterior rather than under a null hypothesis; a value near 0 or 1 marks a feature of the data the model does not produce.
_Avoid_: *p*-value alone, significance

**Sampling plan**:
Which totals of a contingency table a study fixed in advance: the rows or the columns, the whole sample, both margins, or none. The Bayes factor for a table depends on it; the posterior for the strength of the association does not.
_Avoid_: sampling scheme, sampling design (*scheme* stays for the argument in code)

**Bayes-factor prior**:
The prior on the size of the effect under the alternative hypothesis, which a Bayes factor needs and on which its value depends. It is separate from the prior behind the estimate (`bf_prior=` and `prior=` in `bayesplain`), except for a proportion, where `bayesplain` uses the prior on the rate as the Bayes-factor prior, and for a regression with several predictors, where the prior on each slope in Bambi serves both.
_Avoid_: the prior (unqualified, when the estimate's prior could be meant)

**Frequentist twin**:
The frequentist result reported beside a posterior: the test statistic, *p*-value, and confidence interval from the same data, as `bayesplain` prints them.
_Avoid_: orthodox, classical, traditional (for the tradition or its results)

**Confidence interval**:
The frequentist twin of the credible interval: an interval produced by a procedure that, over repeated samples, contains the quantity in a stated share of them. It describes the procedure, not the probability that this interval contains the quantity.
_Avoid_: using it as a credible interval

**$p$-value**:
The probability, computed as if the null hypothesis were true, of data at least as extreme as those observed. It is neither the probability that the null hypothesis is true nor a measure of an effect's size.

**Spatial graph**:
The record of which places are neighbors, here tracts whose boundaries touch at an edge or a corner. It is an assumption of the model, chosen before any test.
_Avoid_: weights matrix, W (the packages' name for the argument stays in code)

**Spatial lag**:
The average of a quantity among a place's neighbors. A *spatial lag model* is a regression in which the outcome depends on the neighbors' average outcome; its coefficient is the *lag coefficient*, $\rho$, never "a lag of 0.59".
_Avoid_: neighborhood effect, spillover

**Spatial dependence**:
The resemblance between neighbors that a model's predictors leave unexplained. Its three sources are unmeasured causes that neighbors share (*spatial error* dependence, with the *error coefficient* $\lambda$), neighboring outcomes (*spatial lag* dependence), and neighboring predictors.
_Avoid_: spatial effects (which suggests a cause)

**Moran's $I$**:
The slope of the line through each place's value and its neighbors' average value, positive when neighbors resemble one another.

**Lagrange multiplier (LM) test**:
A test that starts from a fitted model and estimates a term the model leaves out. In `neighbayes` it gives an approximate posterior for the omitted coefficient.
_Avoid_: score test (keep one name)

**Direct effect, indirect effect, total effect**:
In a spatial model, the average difference in a place's own outcome that goes with a one-unit difference in its predictor, the difference in all other places' outcomes added together, and the sum of the two. The words describe the model and claim no cause.
_Avoid_: marginal effect, spillover
