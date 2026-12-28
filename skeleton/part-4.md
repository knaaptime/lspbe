# Part 4 skeleton: statistical theory

<!--
SKELETON (structure.md), beside the existing chapters, which hold LSP's prose.
Thesis of Part 4: a posterior distribution answers the question an analyst
brings to data, how large a quantity probably is and how probably it clears a
threshold that matters, so inference is taught from the posterior, and the
sampling distribution, confidence interval, and p-value are taught as the
frequentist answers to a different question that every reader must still be
able to read.
Reader: social science, planning, and policy students in a first course.
Foil: the curriculum that teaches significance testing as the theory of
inference (Navarro's own sentence, bayesian-statistics.qmd, opening).
Records: docs/decisions/0001-0003; GLOSSARY.md.
Marks: KEPT = LSP's section stays, brought to the glossary's terms where it is
touched; NEW = written for this edition, topic sentences below.
-->

## statistical-theory.qmd [claim 1: every inference rests on assumptions]

- KEPT: On the limits of logical reasoning (Navarro's induction dialogue; the hook for Part 4).
- KEPT and extended: Learning without making assumptions is a myth. Three closing paragraphs, NEW:
  - The question the next three chapters answer is how data should change what we believe about a quantity we cannot observe directly, such as a population's average or a program's effect.
  - Bayesian statistics states its assumption about that quantity before the data arrive, as a prior distribution, and combines it with the data by a rule of probability. <!-- evidence: forward reference to @sec-bayes-rule -->
  - The frequentist tradition makes its assumptions about the procedure rather than the quantity, and the book reports its answers beside each posterior as the frequentist twin. <!-- evidence: decision 0001 -->

## probability.qmd [claim 1: probability can describe a fixed unknown; Bayes' rule]

- KEPT: How are probability and statistics different?
- KEPT and revised: What does probability mean? (the frequentist view; the Bayesian view; who is right). Revised close:
  - The Bayesian view lets probability describe a fixed quantity we do not know, and the rest of the book uses probability that way, while reporting the frequentist answer beside it.
- KEPT: Basic probability theory.
- NEW: Bayes' rule {#sec-bayes-rule}
  - An accurate test's positive results are mostly false when the condition it detects is rare. <!-- evidence: teach.natural_frequencies(base_rate=0.05, sensitivity=0.9, specificity=0.9, case_label="permits"): of 1,000 permits, 140 flagged and 45 real, so 32% (UPPP 214's detector example); Clayton's base-rate case from the opening chapter, now computed -->
  - Counting cases by kind turns the question into a division, and Bayes' rule is that division written as a formula. <!-- evidence: .bayes_rule_check(); Navarro's umbrella example ported from Part 6 (prior, likelihood, joint, posterior tables) -->
  - The same rule applies to an unknown proportion, where the hypotheses are all the values the proportion could take. <!-- evidence: teach.grid_posterior with teach.binomial_likelihood; .plot() of prior, likelihood, posterior -->
  - A prior is an assumption stated in the open, and no inference proceeds without one. <!-- objection (a); evidence: statistical-theory.qmd, "Learning without making assumptions is a myth" -->
- KEPT: The binomial distribution (now also the likelihood of @sec-bayes-rule), the normal distribution, other useful distributions.
- KEPT and revised: Summary.

## estimation.qmd [claim 2: the posterior answers the estimation question]

- KEPT: Samples, populations and sampling.
- NEW: The posterior for a population quantity {#sec-posterior-estimate}
  - A posterior for a proportion states which values the population proportion probably takes, given the sample and the prior. <!-- evidence: bp.estimate_proportion on a planning share from bp.datasets (e.g., collisions involving alcohol), summary with its frequentist twin -->
  - A credible interval contains the quantity with the stated probability; the highest-density interval holds the most probable values. <!-- evidence: the summary's 95% HDI; equal-tailed on request -->
  - A posterior for a mean works the same way. <!-- evidence: bp.estimate_mean on a sample from LSP's IQ population -->
  - With bayesplain's default priors the data dominate, and a sensitivity check shows how far another prior would move the result. <!-- objection (a); evidence: res.sensitivity() -->
- KEPT and extended: The law of large numbers. NEW paragraph:
  - The posterior narrows as the sample grows, the Bayesian counterpart of the law of large numbers. <!-- evidence: teach.sequential(...).plot() -->
- KEPT as the twin: Sampling distributions and the central limit theorem; Estimating population parameters. NEW opening sentence:
  - The frequentist twin rests on a different object, the sampling distribution: the distribution of an estimate over repeated samples.
- KEPT and extended: Estimating a confidence interval; Interpreting a confidence interval. NEW subsection, What each 95 percent refers to {#sec-coverage}:
  - A 95% confidence interval comes from a procedure that captures the true value in 95% of repeated samples; a 95% credible interval contains the value with probability 0.95 given this sample.
  - With a flat prior the two intervals nearly coincide, yet they make different statements. <!-- objection (b); evidence: LSP's repeated-experiment figure (fig-cirep) recast with both intervals and the share of each that contains the truth (runnable) -->
  - With an informative prior or a small sample the intervals differ, and the credible interval uses what was known before. <!-- evidence: bp.estimate_mean(..., prior=(mean, sd)) on a small sample -->
- NEW: Planning a study by its precision {#sec-precision-planning}
  - The size a study needs follows from the precision its estimate must reach. <!-- evidence: bp.precision_planning(target_width=0.10, expected_rate=0.15): 195 observations under the uninformed prior -->
  - A prior that agrees with what the data will show reduces the sample needed, and a confident prior centered elsewhere increases it. <!-- evidence: bayesplain's planning table, 195 / 95 / 207 observations -->
- KEPT and revised: Summary.

## hypothesis-testing.qmd [claim 3: three questions, three answers]

- KEPT: A menagerie of hypotheses (research and statistical hypotheses; null and alternative). Example throughout: LSP's ESP study, 62 of 100.
- NEW: The probability that a hypothesis holds {#sec-threshold-probability}
  - For a question of direction or size, the posterior gives the probability that the quantity lies beyond a threshold. <!-- evidence: bp.estimate_proportion(62, 100, threshold=0.5): probability_above_reference -->
  - A threshold that matters for the decision makes that probability useful, since a hit rate above 0.55 is a different claim from a hit rate above 0.5. <!-- evidence: threshold=0.55 -->
  - A decision follows from where the posterior lies relative to a region of values too small to matter. <!-- evidence: res.decide(rope=(0.45, 0.55)) -->
- NEW: Bayes factors {#sec-bayes-factors}
  - Some questions concern a point hypothesis, such as a hit rate of exactly 0.5 for people without ESP, and the posterior of a continuous quantity gives no single value a probability.
  - A Bayes factor compares how well the point hypothesis and its alternative predict the observed data. <!-- evidence: res.bayes_factor(); Navarro's posterior-odds equation and the Kass and Raftery table, ported from Part 6 -->
  - A Bayes factor depends on the Bayes-factor prior, the spread of effects the alternative expects, and a report states that prior. <!-- objection (c); evidence: res.sensitivity() varying bf_prior -->
  - Estimation comes first because a Bayes factor answers whether at all and never how large. <!-- evidence: decision 0002 -->
- KEPT as the twin: Null hypothesis significance testing, gathering LSP's sections on the two types of errors, test statistics and sampling distributions, making decisions, the p-value, reporting, running the test in practice, and effect size, sample size and power. NEW opening paragraph:
  - Null hypothesis significance testing is the frequentist twin of these answers and the method most published research reports, so the chapter teaches it in full. <!-- objection (d) -->
  - In the power section, a pointer to @sec-precision-planning.
- KEPT and extended: Some issues to consider (Neyman versus Fisher; Bayesians versus frequentists; traps). NEW subsection, Optional stopping and the evidence in p < .05:
  - Collecting more data after a p-value of 0.07 makes every p-value from the study wrong. <!-- evidence: Navarro's "The p-value is a lie" scenario, ported from Part 6 -->
  - A result at p < .05 corresponds to a Bayes factor of only about 3 to 5. <!-- evidence: [@Johnson2013], as Navarro reports it -->
  - The American Statistical Association states that a p-value does not measure the probability that the studied hypothesis is true. <!-- evidence: [@Wasserstein2016], quoted after checking the published text -->
- KEPT and revised: Summary.

## bayesian-statistics.qmd

- Retired from Part 6: its argument moves to case-for-a-bayesian-edition.qmd, Bayes' rule to probability.qmd, Bayes factors and optional stopping to hypothesis-testing.qmd; its unwritten sections are superseded by Part 5. <!-- decision 0003 -->
