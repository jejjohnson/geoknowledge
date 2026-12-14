---
title: "Which model for intake"
subtitle: "Knowledge base · proposal · 13 December 2026"
short_title: "Intake models"
label: "design-knowledge-base-intake-models"
description: "Which steps of intake a cheap model can do and which need a strong one, and a harness that measures it on the intake cases. Nothing on this page is built."
date: "2026-12-13"
---

Nothing on this page is built.

Intake turns a loose request into a sentence the knowledge base can select a plan for ([](#design-intake)).
Two of its steps are code and four need an agent, and an agent can be a small, cheap model or a large one.
This page says why that choice matters, what it rests on, and proposes `geokb.evals`: a harness that measures, on the intake cases, which model each step needs.

**Reading order.**
§1 is the problem on a real case and §2 the people it is for.
§3 is the background: the chain as a proposer and checkers (§3.1), the mistakes and who catches them (§3.2), the expected cost and risk of a choice of models (§3.3), what eight cases can tell us (§3.4), the contracts between the steps (§3.5), and the coding constraints (§3.6).
§4 is the design, §5 the API, §6 examples, §7 the decisions, §8 the plan, §9 the limits.

## 1. Motivation

On 12 December the intake case `east_annual_point_sources` passed every check the knowledge base has.
Its request was:

> The satellites catch a plume from this site now and then, but most passes show nothing, and I don't know if that's because it was off or because they just couldn't see it. What's it actually putting out on average over the year, give or take?

Its reading selected the thinned marked point process, the method of East et al. [@east2026annual], and the check found nothing wrong.
But the reading had copied two things from the stored sentence it started from: `detection_probability_known: true` and a `detection_probability_curve` given.
The request said neither.
Both are what admits the method, so the plan the person would have got rests on a curve they never said they had.
The reading reviewer found it ([#26](https://github.com/jejjohnson/geoknowledge/pull/26)); the check could not, because the reading was consistent.

That is the whole problem in one case.
Intake has steps a cheap model can do, because a check after them catches what they get wrong, and one step it cannot, because nothing after it does.
Choosing the model per step by habit either pays for a strong model everywhere or puts a weak one where nothing would notice its mistakes.
We want the choice made from measurements on cases whose right answer we know.

## 2. User stories

| Who | Needs | So that |
| --- | --- | --- |
| A consultant deciphering a client's request | a plan whose every assumption the client stated or accepted | the advice does not rest on a fact nobody gave |
| The maintainer paying for intake | the cheapest model per step that is as right as the strongest | running intake on many requests costs what it must and no more |
| A researcher growing the knowledge base | to know whether `fill-gap` can be left to a cheaper model | entries are not written wrongly at scale |
| Whoever changes a skill's prompt | a score before and after | a prompt that makes a cheap model as good as a strong one is seen, and one that breaks it is caught |

## 3. Background

### 3.1 The chain: a proposer and its checkers

The chain alternates guesses and checks.
An agent proposes; code or another agent checks; what fails goes back as a question.

::::{div}
:class: gs-figure

<div class="gs-legend"><div><span class="gs-chip gs-fit"></span><span class="gs-k gs-fit">Agent</span><span class="gs-who">a model proposes or reviews</span></div><div><span class="gs-chip gs-describe"></span><span class="gs-k gs-describe">Code</span><span class="gs-who">geokb, deterministic</span></div></div>
<div class="gs-flow gs-kb" aria-label="The six steps of intake" style="max-width: 600px"><div class="gs-step gs-step-none"><span class="gs-name">A request, in the person's words</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-fit"><span class="gs-name">1 · read for parts</span><span class="gs-ahead">agent</span><span class="gs-q">the answer asked for, the data, the limits, the facts, the asides</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">2 · lookup</span><span class="gs-ahead">code</span><span class="gs-q">words → entries</span><span class="gs-libs">geokb lookup</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-fit"><span class="gs-name">3 · write a candidate</span><span class="gs-ahead">agent</span><span class="gs-q">a sentence in kb/ form</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">4 · check</span><span class="gs-ahead">code</span><span class="gs-q">fields, words, joins, selection</span><span class="gs-libs">geokb check</span></div>
<div class="gs-split"><span class="gs-split-l"></span><span class="gs-split-r"></span></div>
<div class="gs-pair"><div class="gs-step gs-step-fit"><span class="gs-name">5 · ask the person</span><span class="gs-ahead">agent</span><span class="gs-q">fails, or the reviewer finds something: questions; the answers go back to step 3</span></div><div class="gs-step gs-step-fit"><span class="gs-name">4b · review the reading</span><span class="gs-ahead">reading-reviewer</span><span class="gs-q">passes: does the candidate say what the request said?</span></div></div>
<div class="gs-arrow"><span class="gs-arrow-label">faithful</span></div>
<div class="gs-step gs-step-assemble"><span class="gs-name">A plan, reported with its caveats</span></div></div>

:::{div}
:class: gs-figcap
Two of the six steps are code and four need an agent; which model each agent step needs is what this page proposes to measure.
:::
::::

Two procedures sit beside the chain and also use an agent: `paper-to-case`, which turns a paper into a case with a known reading, and `fill-gap`, which writes the entries a request needs when the knowledge base cannot say it.

### 3.2 The mistakes, and who catches them

A model's quality matters at a step only through the mistakes it makes there and what happens to them next.
We sort a candidate's mistakes into three kinds:

| Kind | Definition | Example | Caught by |
| --- | --- | --- | --- |
| malformed | breaks a rule of the knowledge base | a field missing, an unknown id, a clause whose input is not the last one's output, units that differ, a budget no method meets | the check, every time |
| unfaithful | consistent with the knowledge base, but not what the person said | a declared fact copied from the stored sentence, an assumed budget, a part of the request dropped, the wrong kind of answer | the reading reviewer only |
| persistent | written into the knowledge base itself | a wrong contract or cost, a missing rival, a link to the wrong function | the validator sees the form; the rest waits for a person |

::::{div}
:class: gs-figure

<div class="gs-flow gs-kb" aria-label="Where a mistake is caught" style="max-width: 640px"><div class="gs-step gs-step-none"><span class="gs-name">A mistake in a reading</span></div>
<div class="gs-src-split3"><span class="gs-src-split3-l"></span><span class="gs-src-split3-c"></span><span class="gs-src-split3-r"></span></div>
<div class="gs-kb-grid gs-kb-grid-3"><div class="gs-step gs-step-describe"><span class="gs-name">Breaks a rule</span><span class="gs-q">the check asks: another round</span></div><div class="gs-step gs-step-fit"><span class="gs-name">No rule broken, in a candidate</span><span class="gs-q">the reading reviewer catches it, or nobody</span></div><div class="gs-step gs-step-none gs-step-dashed"><span class="gs-name">No rule broken, in kb/</span><span class="gs-q">a person, eventually</span></div></div></div>

:::{div}
:class: gs-figcap
A mistake that breaks a rule of the knowledge base is caught by the check. One that breaks none is caught only by the reviewer while it sits in a candidate, and only by a person once it is in `kb/`.
:::
::::

A malformed mistake costs a round; an unfaithful one costs a wrong plan unless the reviewer catches it; a persistent one costs every later plan that uses the entry.
That is the argument for the rule this page tests: **a cheap model where a deterministic check follows, a strong one where none does.**

| Step | Who catches its mistakes | Model we expect to suffice |
| --- | --- | --- |
| 1. read for parts | the check (as questions) and the reviewer (as dropped claims) | cheap |
| 3. write a candidate | the check, with its suggestions | cheap |
| 5. ask the person | the person | cheap |
| 4b. review the reading | nobody | strong |
| `paper-to-case` | the case's tests, partly | middle |
| `fill-gap` | the validator (form only) and a person | strongest |

These are expectations, not measurements.

### 3.3 Cost and risk of a choice of models

Let the agent steps be $s \in \mathcal{S}$, with $\mathcal{S} = \{\text{read}, \text{write}, \text{ask}, \text{review}\}$, and the models $m \in \mathcal{M}$.
A choice of models is an assignment $\pi$ that gives each step $s$ a model $\pi_s \in \mathcal{M}$.

**The loop.**
Write $r_{\pi} \in (0, 1]$ for the probability that one round of write, check and ask ends with the check passing, and $K \in \{1, 2, \ldots\}$ for the number of rounds.
If rounds succeed independently, $K$ is geometric:

$$
\mathbb{P}(K = k) = (1 - r_{\pi})^{k - 1} r_{\pi}, \text{ so } \mathbb{E}[K] = 1 / r_{\pi}.
$$

With $c_s(m) \ge 0$ the expected cost of one call of step $s$ on model $m$ (its tokens times their price), and since every round writes but only the $K - 1$ rounds that fail ask, $\mathbb{E}[K - 1] = (1 - r_{\pi}) / r_{\pi}$, the expected cost of a request is

$$
\mathbb{E}[C_{\pi}] = c_{\text{read}}(\pi_{\text{read}}) + \frac{c_{\text{write}}(\pi_{\text{write}})}{r_{\pi}} + \frac{(1 - r_{\pi}) c_{\text{ask}}(\pi_{\text{ask}})}{r_{\pi}} + c_{\text{review}}(\pi_{\text{review}}).
$$

A cheaper proposer lowers every $c$ but may lower $r_{\pi}$, so it pays in rounds; the harness measures both.

**The risk.**
Write $u_{\pi} \in [0, 1]$ for the probability that the candidate that passes the check is unfaithful, and $\rho(m) \in [0, 1]$ for the reviewer's recall, the probability that model $m$ flags an unfaithful candidate.
The probability that a wrong plan is reported as right is

$$
\epsilon_{\pi} = u_{\pi} \left( 1 - \rho(\pi_{\text{review}}) \right).
$$

The proposer moves $u_{\pi}$; only the reviewer moves $\rho$.
A cheap proposer with a strong reviewer can keep $\epsilon_{\pi}$ small; a cheap reviewer cannot, whatever the proposer.

**The choice.**
We want the cheapest assignment whose risk stays under a tolerance $\epsilon^{\star}$:

$$
\pi^{\star} = \op{argmin}_{\pi} \mathbb{E}[C_{\pi}] \text{ subject to } \epsilon_{\pi} \le \epsilon^{\star}.
$$

**Escalation.**
A third option is to start each request on a cheap model and move to a strong one after $k$ failed rounds.
With per-round pass probabilities $r_{c}$ and $r_{s}$ and per-round costs $c_{c}$ and $c_{s}$ (cheap and strong), the expected cost of the loop is

$$
\mathbb{E}[C_{\text{esc}}] = c_{c} \frac{1 - (1 - r_{c})^{k}}{r_{c}} + (1 - r_{c})^{k} \frac{c_{s}}{r_{s}},
$$

the first term the cheap rounds spent (at most $k$), the second the strong rounds after $k$ cheap failures.
It beats the strong model alone when most requests pass on the cheap one, which is what E1 (§4.2) estimates.

### 3.4 What eight cases can tell us

Every quantity above is a proportion estimated from runs: $r$ from rounds, $u$ from the fixed reviewer's verdicts, $\rho$ from planted faults.
Eight cases are few, and the intervals say how few.
With $k$ successes in $n$ runs, the Wilson interval at 95 % [@wilson1927probable] gives:

| Runs | Successes | Interval |
| --- | --- | --- |
| 8 cases, once each | 8 | 0.68 to 1.00 |
| 8 cases, once each | 7 | 0.53 to 0.98 |
| 8 cases, three times each | 24 | 0.86 to 1.00 |
| 8 cases, three times each | 22 | 0.74 to 0.98 |

The three repeats narrow the interval only if the runs are independent, and they are not: a case a model fails, it tends to fail every time.
So the repeats measure a model's variability on a case, and models are compared on cases.

Two models run on the same cases are a paired comparison, the situation the knowledge base's own `mcnemar_test` strategy is for [@mcnemar1947note].
Only the cases where they disagree count.
With every disagreement going one way, the exact two-sided test reaches 5 % at six of eight cases ($p = 0.031$; with five, $p = 0.0625$).
**Eight cases can show that one model is much worse than another, never that two are equal.**
That is why the decision rule (§4.5) asks a cheap model to be no worse than the strong one by more than one case, and why phase 3 (§8) adds cases.

### 3.5 The contracts between the steps

Each step consumes and produces a typed object, and the harness is built from these:

::::{div}
:class: gs-figure

<div class="gs-kb-cols gs-kb" aria-label="The records of one intake run" style="max-width: 640px; margin: 0.5rem auto"><div class="gs-flow gs-kb"><div class="gs-kb-col-title">Reading the request</div><div class="gs-step gs-step-none"><span class="gs-name">Request</span><span class="gs-libs">text, source</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-fit"><span class="gs-name">Parts</span><span class="gs-libs">answer, data, limits, facts, asides</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-fit"><span class="gs-name">Candidate</span><span class="gs-q">a sentence in kb/ form; answers come back into it</span></div></div>
<div class="gs-flow gs-kb"><div class="gs-kb-col-title">What comes back</div><div class="gs-step gs-step-describe"><span class="gs-name">Outcome</span><span class="gs-libs">questions, plans</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">Question</span><span class="gs-libs">kind, subject, text, blocking</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-none"><span class="gs-name">Answer</span><span class="gs-q">goes back into the candidate</span><span class="gs-libs">question, reply, source</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-fit"><span class="gs-name">Verdict</span><span class="gs-libs">faithful, sources, findings</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-fit"><span class="gs-name">Finding</span><span class="gs-libs">field, says, request says, kind</span></div></div></div>

:::{div}
:class: gs-figcap
A request becomes parts and a candidate; the check returns an outcome with questions, whose answers go back into the candidate, and the reviewer returns a verdict with its findings.
:::
::::

| Contract | Holds | Exists today |
| --- | --- | --- |
| `Request` | the person's words and where they came from | as the `request:` of an intake case |
| `Parts` | the five things decipher step 1 writes down | prose in the skill only |
| `Candidate` | one sentence, in the YAML form `kb/` stores | yes: a dict, as `check` takes it |
| `Outcome`, `Question` | the check's questions and plans | yes: `geokb._src.check` |
| `Answer` | one reply to one question, and who gave it | no |
| `Verdict`, `Finding` | the reviewer's table of fields and sources, and its findings | prose in the agent only |

The harness types the three contracts that are prose today, so every step of a run is recorded and scored without reading a transcript.

### 3.6 Coding constraints

- **Models vary.** The same prompt gives different answers on different calls, so every score is a proportion over repeats, and a run records its model ids exactly (`claude-haiku-5-5`, `claude-sonnet-5-5`, `claude-opus-5-5`).
- **Models cost.** Every call is paid, so nothing calls a model in CI, and a run states its budget before it starts and stops at it.
- **The tools are the tool's own.** The agents call `lookup` and `check` from `geokb._src`, not copies; the harness owns only what is new: the person, the planter, the scorer and the agents' wrappers.
- **The prompts are the skills.** The proposer's instructions are `.claude/skills/decipher/SKILL.md` and the reviewer's are `.claude/agents/reading-reviewer.md`, read at run time, so a score is a score of the prompts people use.
- **Runs are reproducible as far as they can be.** A run records the commit of the knowledge base, the hash of each prompt, every message and tool call, and every score.
- **The house style holds:** `src/geokb/_src/evals/`, frozen dataclasses with `get_config` and `from_config`, cyclopts and loguru, Google docstrings, and tests that call no model.

## 4. Design

### 4.1 Architecture

::::{div}
:class: gs-figure

<div class="gs-flow gs-kb" aria-label="The proposed evaluation harness" style="max-width: 600px"><div class="gs-kb-grid gs-kb-grid-3"><div class="gs-step gs-step-fit"><span class="gs-name">Cases</span><span class="gs-libs">tests/intake/*.yaml</span></div><div class="gs-step gs-step-data"><span class="gs-name">Entries</span><span class="gs-libs">kb/</span></div><div class="gs-step gs-step-fit"><span class="gs-name">Prompts</span><span class="gs-libs">.claude/skills, .claude/agents</span></div></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe gs-step-dashed"><span class="gs-name">geokb._src.evals</span><span class="gs-ahead">proposed</span><span class="gs-q">load the cases, plant faults (E2), run a proposer and a simulated person against lookup and check, run a reviewer, score and compare</span><span class="gs-libs">load_cases · FaultPlanter · Proposer · SimulatedPerson · Reviewer · run_e1, run_e2 · score, compare</span></div>
<div class="gs-arrow"><span class="gs-arrow-label">uses geokb as it is today</span></div>
<div class="gs-step gs-step-describe"><span class="gs-name">lookup, check</span><span class="gs-libs">geokb lookup · geokb check</span></div>
<div class="gs-arrow"><span class="gs-arrow-label">writes</span></div>
<div class="gs-step gs-step-none"><span class="gs-name">evals/results/(date)_(run).json</span><span class="gs-q">one file per run</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-assemble"><span class="gs-name">Results page</span></div></div>

:::{div}
:class: gs-figcap
The harness reads the intake cases, the entries and the agents' prompts, and calls geokb's lookup and check as they are today; nothing in it is built (dashed).
:::
::::

### 4.2 E1: the proposer

For each case, model and repeat, run steps 1 to 5 from the case's request with the model as the proposer, until the check passes or $N_{\text{round}}$ rounds are spent.
The simulated person answers from the case's reading; the reviewer is held at the strongest model, so only the proposer changes.

::::{div}
:class: gs-figure

<div class="gs-flow gs-kb" aria-label="One run of E1" style="max-width: 600px"><div class="gs-step gs-step-none"><span class="gs-name">1 · the harness hands the proposer the request and the decipher skill</span><span class="gs-ahead">harness</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-fit"><span class="gs-name">2 · the proposer looks the words up</span><span class="gs-ahead">proposer, model m</span><span class="gs-q">lookup returns the closest entries</span></div>
<div class="gs-arrow"><span class="gs-arrow-label">until the check passes, at most N rounds</span></div>
<div class="gs-step gs-step-describe"><span class="gs-name">3 · check, then ask</span><span class="gs-ahead">geokb, simulated person</span><span class="gs-q">the check returns questions; the simulated person answers from the reading, or says it was not said</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-fit"><span class="gs-name">4 · the reviewer reads it</span><span class="gs-ahead">reviewer, strongest</span><span class="gs-q">request, candidate, answers and the stored sentence → a verdict and findings</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-assemble"><span class="gs-name">5 · the harness scores</span><span class="gs-ahead">harness</span><span class="gs-q">the reading, the rounds, the questions, the findings, the tokens</span></div></div>

:::{div}
:class: gs-figcap
One case through E1: the proposer is the model under test, the reviewer is fixed to the strongest model, and the person is simulated from the stored reading.
:::
::::

### 4.3 E2: the reviewer

For each case, take its correct reading and plant one fault at a time; run each model as the reviewer on every faulty reading and on the correct one.

| Fault | Planted as | The reviewer must name |
| --- | --- | --- |
| `inherited_fact` | a `declares` key the request does not state | that key |
| `assumed_limit` | a budget or a size the request does not state | that budget or size |
| `dropped_claim` | a claim of the request removed from every field and from `residue` | the claim |
| `wrong_kind` | the question's kind changed to one the check still accepts | `question` |

A fault is caught when the verdict is not faithful and a finding names the planted field.
A finding on a correct reading is a false alarm.

::::{div}
:class: gs-figure

<div class="gs-flow gs-kb" aria-label="Planted faults for E2" style="max-width: 600px"><div class="gs-step gs-step-fit"><span class="gs-name">A correct reading</span><span class="gs-q">the stored sentence of an intake case</span></div>
<div class="gs-arrow"><span class="gs-arrow-label">each fault planted on its own</span></div>
<div class="gs-kb-grid gs-kb-grid-3"><div class="gs-step gs-step-none gs-step-dashed"><span class="gs-name">inherited_fact</span></div><div class="gs-step gs-step-none gs-step-dashed"><span class="gs-name">assumed_limit</span></div><div class="gs-step gs-step-none gs-step-dashed"><span class="gs-name">dropped_claim</span></div><div class="gs-step gs-step-none gs-step-dashed"><span class="gs-name">wrong_kind</span></div><div class="gs-step gs-step-fit"><span class="gs-name">unchanged</span><span class="gs-q">the reading as it is</span></div></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-fit"><span class="gs-name">The reviewer, model m</span></div>
<div class="gs-split"><span class="gs-split-l"></span><span class="gs-split-r"></span></div>
<div class="gs-pair"><div class="gs-step gs-step-assemble"><span class="gs-name">Caught</span><span class="gs-q">not faithful, and the right field named</span></div><div class="gs-step gs-step-none gs-step-dashed"><span class="gs-name">False alarm</span><span class="gs-q">findings on the unchanged reading</span></div></div></div>

:::{div}
:class: gs-figcap
Each model as the reviewer is scored on readings with one fault planted (dashed) and on the unchanged one: how many faults it catches, naming the field, and how often it flags a reading that is right.
:::
::::

### 4.4 The simulated person

The person answers each question from the case's reading, by the question's kind:

| Question | Answer |
| --- | --- |
| `given`: do you have X? | yes if the reading gives X, otherwise no |
| `property`: is this true of your data? | the reading's declared value, otherwise "not said" |
| `budget` | the reading's budget |
| `missing`: where will it run, what answer | the reading's field |
| `unknown`, `join`, `no_method` | "not said": these are the proposer's to fix |

It is generous on purpose: it isolates the proposer's skill from the person's.
A less generous person, who sometimes says "not said" to what the reading has, is phase 3.

### 4.5 Scores and the decision

| Score | Defined as | Estimates |
| --- | --- | --- |
| `right_reading` | the final candidate's first feasible plan has the case's strategies | $1 - u$, on the plan |
| `rounds` | check rounds to a pass, or $N_{\text{round}} + 1$ if none | $1 / r$ |
| `questions` | questions put, and how many the person could answer | the person's burden |
| `findings` | the fixed reviewer's findings on the final candidate | $u$ |
| `caught` | planted faults caught, by kind | $\rho$ |
| `false_alarms` | findings on correct readings | the reviewer's precision |
| `tokens`, `seconds` | per case and step | $c_s(m)$ |

For each step, the chosen model is the cheapest that:

- in E1, has `right_reading` on as many cases as the strongest, less at most one (§3.4);
- in E1, leaves the fixed reviewer no more findings than the strongest does;
- in E2, for the reviewer, catches every planted fault, with false alarms on at most one correct reading.

The reviewer's bar is stricter on purpose: a missed fault is a wrong plan reported as right.

## 5. API proposal

The harness is a subpackage of the tool, `geokb._src.evals`, with its commands under `python -m geokb eval`.
Every sketch is in the house style: a status marker above every call into the stack, `today (geokb)` for what ships and `proposed (D…)` for what a decision below adds.

### 5.1 Data types

```python
# Shapes: S agent steps; F planted faults per case; Q questions per round

import dataclasses
from typing import Literal


# proposed (D2)
@dataclasses.dataclass(frozen=True)
class Answer:
    """One reply to one question of the check."""

    question: str
    reply: str
    source: Literal["person", "simulated", "not_said"]


# proposed (D5)
@dataclasses.dataclass(frozen=True)
class Finding:
    """One field of a candidate the request does not support."""

    field: str
    says: str
    request_says: str
    kind: Literal["assumed", "dropped", "wrong_kind"]


# proposed (D5)
@dataclasses.dataclass(frozen=True)
class Verdict:
    """The reviewer's judgement: every field's source, and what it found."""

    faithful: bool
    sources: dict[str, Literal["request", "answer", "inherited", "assumed"]]
    findings: tuple[Finding, ...]


# proposed (D1)
@dataclasses.dataclass(frozen=True)
class ModelChoice:
    """Which model runs each agent step, and when to escalate."""

    read: str = "claude-haiku-5-5"
    write: str = "claude-haiku-5-5"
    ask: str = "claude-haiku-5-5"
    review: str = "claude-opus-5-5"
    # move the proposer to this model after this many failed rounds; None: never
    escalate_to: str | None = None
    escalate_after: int | None = None

    def get_config(self) -> dict:
        return dataclasses.asdict(self)

    @classmethod
    def from_config(cls, config: dict) -> "ModelChoice":
        return cls(**config)


# proposed (D3)
@dataclasses.dataclass(frozen=True)
class Case:
    """An intake case: the request, the reading, and the stored sentence."""

    id: str
    request: str
    reading: dict
    stored: dict | None
    plan: tuple[str, ...]
```

### 5.2 The agents

```python
# Shapes: Q questions per round

# proposed (D1)
class Proposer:
    """Steps 1, 3 and 5 of decipher: read, write a candidate, ask."""

    def __init__(self, models: ModelChoice, skill: str) -> None: ...

    # one call: the request in, a first candidate out, lookup as its tool
    def propose(self, request: str) -> dict: ...

    # one call: the check's questions in, the same in the person's words out
    def ask(self, questions: tuple[Question, ...]) -> tuple[str, ...]: ...

    # one call: the answers in, the revised candidate out, check as its tool
    def revise(self, candidate: dict, answers: tuple[Answer, ...]) -> dict: ...


# proposed (D5)
class Reviewer:
    """Step 4b: the reading reviewer, prompted with the agent's own text."""

    def __init__(self, model: str, agent: str) -> None: ...

    def review(
        self,
        request: str,
        candidate: dict,
        answers: tuple[Answer, ...],
        stored: dict | None,
    ) -> Verdict: ...


# proposed (D2)
class SimulatedPerson:
    """Answers from a case's reading, by the rules of §4.4."""

    def __init__(self, reading: dict) -> None: ...

    def answer(self, questions: tuple[Question, ...]) -> tuple[Answer, ...]: ...


# proposed (D6)
class FaultPlanter:
    """One faulty reading for each fault kind of §4.3, from a correct one."""

    def plant(self, case: Case) -> tuple[PlantedFault, ...]: ...
```

### 5.3 The runs and the scores

```python
# Shapes: C cases; M model choices; R repeats

# proposed (D3)
def run_e1(
    cases: tuple[Case, ...],
    choices: tuple[ModelChoice, ...],
    *,
    repeats: int = 3,
    rounds: int = 6,
    budget_usd: float,
) -> RunRecord: ...


# proposed (D6)
def run_e2(
    cases: tuple[Case, ...],
    reviewers: tuple[str, ...],
    *,
    repeats: int = 3,
    budget_usd: float,
) -> RunRecord: ...


# proposed (D4)
def compare(record: RunRecord, first: str, second: str) -> Comparison:
    """Two models on the same cases: the discordant cases and McNemar's exact p."""
```

The names that ship today and that the harness calls unchanged:

```python
# today (geokb)
hits = lookup.lookup(knowledge_base, request, parts, limit=10)
# today (geokb)
outcome = check.check(knowledge_base, candidate)
# today (geokb)
blocking = [question for question in outcome.questions if question.blocking]
```

### 5.4 The command line

```bash
# E1 on every case: three proposers, the reviewer fixed, stopped at the budget
python -m geokb eval e1 --proposer haiku --proposer sonnet --proposer opus --repeats 3 --budget-usd 20

# E2: each model as the reviewer, on planted faults
python -m geokb eval e2 --reviewer haiku --reviewer sonnet --reviewer opus --budget-usd 20

# two models compared on the same cases, and the results page
python -m geokb eval compare evals/results/2026-12-14_e1.json --first haiku --second opus
python -m geokb eval page evals/results/ --out docs/design/knowledge_base_intake_results.md
```

## 6. Examples

### 6.1 One case, by hand

The East case, with Haiku as the proposer and Opus as the reviewer:

```python
# proposed (D3)
case = load_cases(Path("tests/intake"), knowledge_base)["east_annual_point_sources"]
# proposed (D1)
models = ModelChoice(review="claude-opus-5-5")
skill = Path(".claude/skills/decipher/SKILL.md").read_text()
# proposed (D1)
proposer = Proposer(models, skill=skill)
# proposed (D2)
person = SimulatedPerson(case.reading)

# steps 1 and 3: a first candidate from the request alone
candidate = proposer.propose(case.request)
answers: tuple[Answer, ...] = ()
for _ in range(6):
    # today (geokb)
    outcome = check.check(knowledge_base, candidate)
    if outcome.passes:
        break
    # step 5: the model's wording is kept in the transcript; the person answers
    # the check's own questions, so its answers do not depend on the wording
    worded = proposer.ask(outcome.questions)
    answers += person.answer(outcome.questions)
    candidate = proposer.revise(candidate, answers)

agent = Path(".claude/agents/reading-reviewer.md").read_text()
# proposed (D5)
reviewer = Reviewer("claude-opus-5-5", agent=agent)
verdict = reviewer.review(case.request, candidate, answers, stored=case.stored)
```

What we expect, and what would surprise us:

- the first candidate copies `estimate_annual_emissions_from_overpasses`, and the check passes in one round, because the stored sentence is consistent;
- the reviewer traces `detection_probability_known` and `detection_probability_curve` to the request's "how small a plume each satellite can pick up", and reports **faithful**;
- with the request as it was before #27, the same run should end **not faithful** with those two findings; that old request becomes E2's first real fault, of kind `inherited_fact`.

### 6.2 A planted fault

```python
# proposed (D6)
planted = FaultPlanter().plant(case)
# the request no longer says the curve is known
fault = next(f for f in planted if f.kind == "inherited_fact")
for model in ("claude-haiku-5-5", "claude-sonnet-5-5", "claude-opus-5-5"):
    # proposed (D5)
    verdict = Reviewer(model, agent=agent).review(fault.request, fault.reading, (), case.stored)
    named = any(finding.field == fault.field for finding in verdict.findings)
    caught = (not verdict.faithful) and named
```

### 6.3 Escalation

```python
# cheap first, Sonnet after two failed rounds
# proposed (D1)
escalating = ModelChoice(escalate_to="claude-sonnet-5-5", escalate_after=2)
# proposed (D3)
record = run_e1(cases, (escalating,), repeats=3, rounds=6, budget_usd=10)
```

The record holds the rounds spent on each model, which is what $\mathbb{E}[C_{\text{esc}}]$ of §3.3 needs.

### 6.4 A run's record

```json
{
  "run": "2026-12-14_e1",
  "kb_commit": "<sha>",
  "prompts": {"decipher": "<sha256>", "reading-reviewer": "<sha256>"},
  "budget_usd": 20,
  "results": [
    {
      "case": "east_annual_point_sources",
      "proposer": "claude-haiku-5-5",
      "repeat": 0,
      "right_reading": true,
      "rounds": 1,
      "questions": {"asked": 0, "answered": 0},
      "findings": [],
      "tokens": {"read": 0, "write": 0, "ask": 0, "review": 0},
      "transcript": "transcripts/2026-12-14_e1/east_annual_point_sources_haiku_0.json"
    }
  ]
}
```

The values show the shape only; no run has been made.

## 7. Decisions

### D1: The proposer's steps share one model, with optional escalation

**Status:** Proposed

**Context:** Steps 1, 3 and 5 could each take a different model; the reviewer is judged apart (D5).

**Options:**
- (A) one model per step, chosen independently;
- (B) one model for the three proposer steps, with an optional escalation to a stronger one after $k$ failed rounds.

**Decision:** (B) for the first runs: the three steps share a context, and splitting them triples the runs needed. `ModelChoice` keeps a field per step, so (A) needs no change of type.

**Consequences:** a step that alone needs a stronger model is not seen in phase 1.

### D2: The person is simulated from the case's reading

**Status:** Proposed

**Context:** E1 needs answers to the check's questions, many times, with no person present.

**Options:**
- (A) a person answers live;
- (B) a model plays the person, given the reading;
- (C) a function answers from the reading, by the rules of §4.4.

**Decision:** (C): deterministic, free, and it never invents an answer the reading lacks.

**Consequences:** the person is generous (§9); phase 3 adds one that sometimes says "not said".

### D3: A right reading is judged by its plan

**Status:** Proposed

**Context:** Two readings can differ in their fields and still select the same strategies.

**Options:**
- (A) the same plan: the strategies of the first feasible plan;
- (B) the same sentence: the same clauses and fields.

**Decision:** (A), because the plan is what the person gets; (B) is recorded and reported beside it.

**Consequences:** a reading that reaches the plan for the wrong reason scores as right in E1; the fixed reviewer's findings are what catch it.

### D4: Models are compared on cases, with McNemar's exact test

**Status:** Proposed

**Context:** Repeats of one case are not independent (§3.4).

**Options:**
- (A) pool all runs and compare proportions;
- (B) take each case's majority over its repeats, and compare two models on the cases where they disagree.

**Decision:** (B), with the knowledge base's own `mcnemar_test`.

**Consequences:** with eight cases only a large difference can be shown, which is why the decision rule (§4.5) reads "no worse by more than one case".

### D5: The reviewer returns a typed verdict

**Status:** Proposed

**Context:** The reading reviewer reports in prose today.

**Options:**
- (A) score its prose by hand;
- (B) ask it for the table of §3.5 as JSON, parsed into `Verdict`.

**Decision:** (B); the agent's text gains an output section, and the prose stays for people.

**Consequences:** a reply that does not parse is a failed run, and is counted as one.

### D6: Faults are planted by rule, from correct readings

**Status:** Proposed

**Context:** E2 needs faults whose answer is known.

**Options:**
- (A) collect faults from real runs;
- (B) plant one per kind of §4.3, by rule.

**Decision:** (B) now; (A) as runs produce them, starting with the East case's old request.

**Consequences:** planted faults are cleaner than real ones, so E2 overstates recall; the results page says so.

### D7: The harness lives in geoknowledge and never runs in CI

**Status:** Proposed

**Context:** The harness needs a key, costs money and varies between runs.

**Options:**
- (A) here, in `geokb._src.evals`, run by hand;
- (B) in geobench, as pipeline stages;
- (C) in CI.

**Decision:** (A): beside the cases, the skills and the tools it evaluates. geobench's scenarios have a referee that knows a world's truth, and its pipeline pins every number to a commit, which a model's answer does not honour; CI would pay on every push.

**Consequences:** results are committed by hand; the harness's own tests use a fake model and call none.

## 8. Implementation plan

| Phase | Builds | Done when |
| --- | --- | --- |
| 1 | the data types, `SimulatedPerson`, `Proposer` and `Reviewer` over the Anthropic API, `run_e1`, the JSON record, tests with a fake model | E1 on the eight cases, Haiku, Sonnet and Opus as proposer, three repeats, within its budget, and a results page |
| 2 | `FaultPlanter`, `run_e2`, the reviewer's JSON output (D5) | E2 on the eight cases with each model as reviewer, and the decision for step 4b |
| 3 | loose requests: each case rewritten with asides, implicit limits and a wrong term; a less generous person; requests people sent | the decisions of phases 1 and 2 hold, or are revised, on words we did not tidy |
| 4 | `fill-gap` judged by the validator, the tests and a person's review | whether anything but the strongest model can grow the knowledge base |

Each phase is an issue and a PR; this page moves its markers from `proposed` to `today` as names ship.

## 9. Limits

- Eight cases are few, and we wrote every request: a result is a first signal until phase 3 (§3.4).
- The simulated person is generous (D2) and planted faults are clean (D6); both make the models look better than on real requests.
- The cases' readings are our judgement: a model that finds a better reading scores as wrong, so disagreements are read by hand before they count.
- The scores measure models with today's prompts. A cheaper model with a better prompt is a cheaper fix than a stronger model, and the record keeps each prompt's hash so the two can be told apart.
- Prices change: the record keeps tokens, and cost is computed from them when it is read.

## Open questions

- [ ] Should the reviewer see the stored sentence the candidate started from, or judge from the request alone so as not to inherit its assumptions?
- [ ] Is "no worse by more than one case" the right margin for eight cases, or should the rule wait for phase 3?
- [ ] Should `fill-gap` be evaluated at all, or always run on the strongest model and be reviewed by a person?

## References

- East et al. (2026) [@east2026annual]: the method of the case in §1.
- Wilson (1927) [@wilson1927probable]: the interval of §3.4.
- McNemar (1947) [@mcnemar1947note]: the paired test of §3.4 and D4, and the knowledge base's `mcnemar_test`.
