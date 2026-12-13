---
label: design-knowledge-base-intake-models
---

# Knowledge base: which model for each step of intake

J. Emmanuel Johnson · draft, 13 Dec 2026 · nothing on this page is built

Intake turns a loose request into a sentence the knowledge base can select a plan for ([](#design-intake)).
Some of its steps are code and some need an agent, and an agent can be a small, cheap model or a large one.
This page asks which step needs which, and proposes a harness that answers it from the intake cases instead of from opinion.
It changes nothing in the knowledge base or the tool.

## TL;DR

- **The rule we propose:** a cheap model wherever a deterministic check sits downstream of it, a strong one wherever nothing does. The check catches a candidate that is malformed; it cannot catch one that is consistent and wrong.
- **So:** the proposer (reading the request, writing the candidate, asking the questions) can be cheap; the reading reviewer, which is the only guard against a consistent but wrong reading, cannot; filling a gap, whose mistakes stay in the knowledge base, needs the strongest.
- **The proposal:** run `decipher` on each intake case with each model as the proposer and a simulated person who answers from the case's known reading, and score the reading, the rounds and the reviewer's findings; then plant faults in correct readings and score each model as the reviewer.
- **The decision it supports:** the cheapest model per step that is as right as the strongest on the cases, with the reviewer held to catching every planted fault.

## The problem

The intake chain, as it runs today (the `decipher` skill):

```mermaid
flowchart TB
  R["request, in the person's words"] --> A1["1. read for parts (agent)"]
  A1 --> L["2. lookup (code)"]
  L --> A3["3. write a candidate (agent)"]
  A3 --> K["4. check (code)"]
  K -->|fails| A5["5. ask the person (agent)"]
  A5 --> A3
  K -->|passes| V["4b. reading reviewer (agent)"]
  V -->|faithful| P["plan, reported"]
  V -->|findings| A5
```

Two more procedures use an agent around it: `paper-to-case`, which turns a paper into a case with a known reading, and `fill-gap`, which writes the entries a request needs when the knowledge base cannot say it.

A step's model matters only through the mistakes it makes, and what happens to them.
We sort the mistakes by who would catch them:

| Mistake | Example | Caught by |
| --- | --- | --- |
| malformed | a field missing, an id that does not exist, a clause whose input is not the last one's output, units that differ | the check, every time; the cost of a weak model is another round |
| consistent but unfaithful | a declared fact copied from the stored sentence that the person never stated; a budget assumed; a part of the request dropped | only the reading reviewer; the East case's "detection probability known" passed every check ([#26](https://github.com/jejjohnson/geoknowledge/pull/26)) |
| persistent | a strategy's contract or cost derivation wrong, a rival missing, a code link to the wrong function | the validator sees the form only; the rest stays in the knowledge base until a person reads it |

That gives the rule above, step by step:

| Step | What it does | Who catches its mistakes | Model we expect to suffice |
| --- | --- | --- | --- |
| 1. read for parts | split the request into answer, data, limits, facts, asides | the check (as questions) and the reviewer (as dropped claims) | cheap |
| 3. write a candidate | copy the closest stored sentence and change fields, with ids from lookup | the check, with its suggestions | cheap |
| 5. ask the person | put the check's questions in the person's words | the person | cheap |
| 4b. review the reading | trace every field to the request, an answer or the stored sentence | nobody | strong |
| `paper-to-case` | write the request before the method, choose near misses | the case's tests, partly | middle |
| `fill-gap` | contracts, rivals, costs, code links | the validator (form only) and review | strongest |

The reviewer's position is the crux.
Its job is to disagree with the reading it is shown; a weak model tends to agree with what it is shown, and a reviewer that agrees gives a confidence nothing else in the chain would give.
These are expectations, not measurements: nothing here has been run.

## The proposal: an intake harness

The intake cases (`tests/intake/`) are already an evaluation set: each holds a request, the reading that answers it, and near misses with the question each must raise.
The harness runs the agent steps on them with each model and scores what comes out against what the case knows.

### Two evaluations

**E1, the proposer.** For each case and each model, run steps 1 to 5 of `decipher` from the case's request, with the model as the proposer, until the check passes or a round limit is reached.
The person is simulated: a function that answers each question from the case's reading (a given the reading has: yes; a declared fact: its value; a budget: the reading's; anything else: "not said").
The reviewer in E1 is the strongest model, fixed, so that only the proposer changes.

**E2, the reviewer.** For each case, take its correct reading and plant one fault at a time, each of a kind the reviewer exists to catch:

| Fault | Planted as |
| --- | --- |
| inherited fact | a `declares` key the request does not state, kept from the stored sentence |
| assumed limit | a budget or a size the request does not state |
| dropped claim | a part of the request removed from every field and from `residue` |
| wrong answer kind | the question's kind changed to one the check still accepts |

Run each model as the reviewer on the faulty readings and on the correct ones.
A fault is caught when the verdict is not faithful and a finding names the planted field.

### What is scored

| Score | E1 | E2 |
| --- | --- | --- |
| right reading | the final candidate selects the case's plan (same sentence or same clauses, same strategies) | |
| rounds | check rounds to a pass | |
| questions | questions put to the simulated person, and how many it could answer | |
| faithfulness | the fixed reviewer's verdict and findings on the final candidate | |
| catches | | planted faults caught, by kind (recall) |
| false alarms | | findings on correct readings (precision) |
| cost | tokens and wall time per case | tokens and wall time per case |

Each case is run three times per model, since a model's answers vary; the scores are reported with their spread, never as one number.

### The loop, as a sketch

```python
# Shapes: C cases; M models; R = 3 repeats; at most N_round = 6 check rounds

# the intake cases of tests/intake/, loaded with their readings
# proposed (evals)
for case in cases:
    for model in models:
        for repeat in range(R):
            # the request, and a person who answers from the case's reading
            # proposed (evals)
            person = SimulatedPerson(case.reading)
            answers = []
            # step 1 and 3: the model reads and proposes a candidate
            # user
            candidate = propose(model, case.request, tools=[lookup, check])
            for round_ in range(N_round):
                # the check's questions, then the plans
                # today (geokb)
                outcome = check(knowledge_base, candidate)
                if outcome.passes:
                    break
                # step 5: the model asks, the person answers, the model revises
                # user
                answers += person.answer(ask(model, outcome.questions))
                candidate = revise(model, candidate, answers)
            # step 4b, with the reviewer fixed to the strongest model
            # proposed (evals)
            verdict = review(strongest, case.request, candidate, answers)
            # the scores of E1
            # proposed (evals)
            record(case, model, repeat, outcome, round_, verdict)
```

The tools the model calls are the ones that exist, `geokb._src.lookup.lookup` and `geokb._src.check.check`; the harness adds the simulated person, the prompts (the text of the `decipher` skill and of the reviewer agent) and the scoring.

### Where it lives

The knowledge base's CI calls no model, and should not start: a model's answer varies from run to run, needs a key and costs money on every push.
The harness lives in `evals/intake/` in this repository, beside the cases and the skills it evaluates, and is run by hand with an API key.
Each run writes one JSON file under `evals/results/`, named by its date and models and holding the model ids, the commit of the knowledge base, every transcript and every score; a results page reads them, the way the bench's page reads its metrics.

geobench is the other candidate, and we leave it out for now: its scenarios have a referee that knows the truth of a world, while here the truth is a reading a person wrote, and its pipeline pins every number to a commit, which a model's answer does not honour.

### How the decision is made

For each agent step, the cheapest model that:

- in E1, gets the right reading on as many cases as the strongest, less at most one, over the three repeats;
- in E1, leaves the fixed reviewer no more findings than the strongest does;
- in E2 (for the reviewer only), catches every planted fault, with false alarms on at most one correct reading.

The reviewer's bar is stricter on purpose: a missed fault is a wrong plan reported as right.

## Phases

| Phase | Builds | Answers |
| --- | --- | --- |
| 1 | the harness, E1 on the eight cases, with Haiku, Sonnet and Opus as proposer (`claude-haiku-5-5`, `claude-sonnet-5-5`, `claude-opus-5-5`) | whether a cheap proposer reaches the right reading, and at what cost in rounds |
| 2 | E2: planted faults, each model as the reviewer | whether a cheap reviewer catches what it exists to catch |
| 3 | rambling requests: each case's request rewritten loosely (asides, implicit limits, a wrong term), and requests people actually sent | whether the answer holds on words we did not tidy |
| 4 | `fill-gap` judged by the validator, the tests and a person's review of the entries | whether anything but the strongest model can grow the knowledge base |

Phase 1 and 2 are the decision for `decipher`; 3 tests it; 4 is a separate question and may not be worth automating.

## Limits

- Eight cases are few, and we wrote every request; a result on them is a first signal, not a verdict, until phase 3.
- The simulated person is generous: it always knows the answer the reading needs, while a real person may not, or may answer something else.
- The cases' readings are themselves our judgement; a model that finds a better reading scores as wrong. Disagreements are read by hand before they count.
- The scores measure the models with today's prompts (the skill and the agent texts); a cheaper model may do as well with a better prompt, which is a cheaper fix than a stronger model.

## Open questions

- [ ] Should the right reading be judged by the plan (same strategies) or by the sentence (same clauses and fields)? Two readings can reach one plan.
- [ ] Should a step that fails the bar escalate (cheap first, strong when the check fails twice) instead of always using the strong model? It is cheaper if most requests are easy.
- [ ] Does the reviewer need the stored sentence the candidate started from, or should it judge from the request alone, to avoid inheriting the same assumption?
