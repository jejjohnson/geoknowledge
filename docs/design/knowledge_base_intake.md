---
title: "Intake"
subtitle: "Knowledge base · design · built · 12 December 2026"
short_title: "Intake"
label: "design-intake"
description: "From a request in loose words to a sentence the knowledge base can select a plan for: an agent proposes, and lookup and check decide."
date: "2026-12-12"
---

People rarely bring a sentence. They bring a rambling ("the satellites catch a plume from this site now and then, but most passes show nothing … what's it putting out on average?"), an email or a paper, and the decipher use starts there.
The step from those words to a sentence cannot be deterministic, so we split it: an agent proposes, and the knowledge base checks.

```mermaid
flowchart TB
  R["request, in its own words"] -->|"agent: proposes"| C["candidate sentence (outside kb/)"]
  C --> L["lookup: words → entries"]
  L --> K["check: fields, words, joins, selection"]
  K -->|passes| P["plans, ranked on declared claims"]
  K -->|fails| Q["questions to the person"]
  Q -->|answers| C
```

Everything after the proposal is fixed by rule: the same candidate gives the same questions and the same plans.

- **Lookup** (`geokb lookup`) scores each entry by the rare words it shares with the request, twice for a word in its id or aliases, and breaks ties by id. Words are cut to their stems (warms, warming and warmed meet) and filler words and single letters are dropped. Looking up each sentence's own text finds 164 of the 184 clauses of its accepted parses in the first ten; that is a floor the tests keep, not a target.
- **Check** (`geokb check`) runs the knowledge base's own rules on a candidate kept outside `kb/` and turns each failure into a question: a field it must say, the closest entries to a word it does not know, the clause that would join a broken chain, a given the person may have, a fact about the data a method needs, a budget no method meets. A question blocks only when no reading has a plan; what the parse set aside is a note.
- **Selection** was already deterministic; ties between plans of equal cost now break by id, and a test shuffles the order the entries load in.

The proposal is the agent's (the `decipher` skill). The cases in `tests/intake/` keep it honest: each is a request in loose words with where it came from and the reading that answers it; the near misses that must raise a named question are stored on that reading's sentence, beside its parses (`near_misses:`), so the literature holds both kinds of wrong reading.
Four come from the maintainer's papers, with requests we wrote as someone might have asked before knowing the method:

| Paper | Request (illustrative) | Reading | Outcome |
| --- | --- | --- | --- |
| Spain's temperature extremes against global warming [@collazo2026spatial] | how the hottest summer days respond to warming, station by station, stations sharing what they can | `fit_many_stations_together`, with prediction between stations as residue | passes; the fully spatial model's mapping between stations has no clause yet |
| Annual mean emissions of point sources from plume imagers [@east2026annual] | what a site that is only sometimes seen puts out over the year | `estimate_annual_emissions_from_overpasses` | passes; without the detection curve, or without saying it is known, the check asks for it |
| Particulate organic carbon profiles with machine learning [@sauzede2020estimation] | the carbon in particles all the way down, from ocean colour and Argo profiles | `particle_backscatter_profiles_from_floats` (added from the paper) | passes, with the step from backscattering to carbon set aside; without saying the floats to fill are like the ones trained on, the check asks |
| Information measures by Gaussianization [@laparra2020information] | how much twenty variables share, without assuming a Gaussian | `shared_information_at_a_mooring` (added from the paper) | passes, by RBIG; the joint histogram is ruled out by its 10²⁰ cells, and the Gaussian closed form waits on whether the data are Gaussian |

Two findings come out of the cases.
Lookup finds the problem, not the method: from the loose words, the right sentence is among the first ten for every case that passes, while its method often is not (the thinned point process is not, from "what's it putting out on average"), so the agent reads methods off the clauses.
And a gap is now visible at intake: the two papers the knowledge base could not say were each a short list of missing words, which is what the improvement loop needs.
We filled both from the papers (12 Dec 2026): three strategies for how much variables share (RBIG, a Gaussian fitted, a joint histogram), a network fitted to pairs, a property (`jointly_gaussian`), a principle (`curse_of_dimensionality`), and the nouns, clauses and sentences, with links to gauss_flows for the first two and recorded searches for the others. Filling them found a bug in gauss_flows (jejjohnson/gauss_flows#283: its flow total correlation fits a Gaussian to every marginal, so independent non-Gaussian variables share something).
