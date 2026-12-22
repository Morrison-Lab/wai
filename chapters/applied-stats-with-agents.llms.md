# Applied Statistics in the Era of Coding Agents

Code

Published

Last modified: 2026-12-21 21:22:00 (PST)

Coding agents change which skills an applied statistician needs most. This chapter says what has changed, what has not, and how to work so that the agent’s mistakes get caught before they reach a result.

# 1 You no longer need to memorize the details

It is no longer necessary to memorize all the fine details of programming languages and packages. An agent can recall a function’s arguments, write the boilerplate for a model fit or a plot, and translate an analysis from one language or package to another. Time you used to spend looking up syntax can now go into the analysis itself.

This does not make the details unimportant. It moves them from something you recall to something you check.

# 2 You still have to catch the AI’s mistakes

You still have to be able to tell when the agent makes mistakes. The dangerous mistakes in statistical code are the ones that run without an error and return a plausible number. Some examples of that kind of mistake in R:

- fitting a numeric 0/1 outcome with `glm()` and no `family` argument: the default `family = gaussian` gives a linear model with normal errors (a linear probability model), not a logistic regression
- leaving a factor’s reference level at R’s default (the first level, alphabetical for character data) when the analysis plan names a different reference group
- letting `lm()` or `glm()` drop every row with a missing value in a variable the model uses, so the model is fit to a different sample than the one described in the methods
- describing `t.test()` output as a Student’s t-test, when `t.test()` defaults to `var.equal = FALSE`, which gives the Welch test

None of these stops with an error or a warning. Some show up in the printed output, such as the “observations deleted due to missingness” line from `summary()` or the “Welch Two Sample t-test” header, but only if you read the output.

Other mistakes are in the design of the analysis rather than in a default. For example, treating repeated measurements or clustered observations as independent typically makes standard errors too small.

You catch these mistakes only if you know what the analysis should look like and read the code and output against that.

The [Responsibility for validation](../chapters/ai-use-policies.llms.md#responsibility-for-validation) policy applies in full, and so does the reviewer’s stance in [Reviewing AI-generated work](../chapters/pr-workflow-with-agents.llms.md#sec-invalidate-ai-review): try to show that the work is wrong, not that it sounds right.

# 3 Ask the agent to explain itself

If you are not sure what the agent is doing, ask it to explain itself. Good questions include:

- What does each argument in this call do, and what are the defaults you did not set?
- Which rows does this step keep or drop, and how many?
- What assumptions does this model make, and how would we check them with these data?
- What would this output look like if the code were wrong?

An explanation is a starting point for checking, not a substitute for it. Don’t take the agent’s statements at face value. An agent explains wrong code as fluently as right code.

# 4 Require a source for every factual claim

Require the agent to provide citations, with links, to back up every single one of its factual claims about how code and statistical methods work. For example, add an instruction like this to your prompt or your agent’s instruction file:

``` text
For every factual claim you make about how a function, package, or statistical
method works, give a link to the primary source that supports it: the package's
reference manual or help page, its source code, or the paper that introduced
the method. Quote the passage that supports the claim. If you cannot find a
source, say so instead of making the claim.
```

Then verify the claims by checking the primary source documents yourself:

- Open each link and find the quoted passage. A link that does not resolve, or a passage that is not there, means the claim is unsupported.
- Confirm that the passage says what the agent says it says, not something nearby.
- Confirm that the source matches the version you run. Function defaults change between package versions; `sessionInfo()` lists the versions of R and of every loaded package, and `packageVersion("stats")` gives the version of one package (here, the one that provides `glm()`).
- For a statistical method, prefer the original paper or a standard textbook over a blog post or a forum answer.

A citation you have not opened is not evidence. Agents can invent references that look real.

# 5 Understanding the big picture matters more than ever

When an agent writes most of the code, your value as a statistician lies in the parts it cannot supply:

- knowing the scientific question and the quantity that answers it
- knowing how the data were collected, and what that implies for the analysis
- choosing a method whose assumptions fit the study design
- judging whether a result is plausible, and noticing when it is not
- explaining the results and their limits to collaborators

An agent answers the question you asked, even when that question does not fit the study. The agent may not notice a structure in the data that nobody mentioned to it. Writing code is a skill you can now delegate in part; understanding the study is not.

For checks on derivations and on unfamiliar estimators, such as verifying a result by simulation, see [Practical Guidance for Mathematics and Statistics](../chapters/ai-for-math.llms.md#sec-ai-math-guidance).

Back to top
