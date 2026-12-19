---
title: "Experiment tutorials: the contents tree"
subtitle: "GeoStack · courses · a reference for planning other tutorial series"
short_title: "Experiments"
description: "The contents tree of the pipekit tutorials on running experiments, Run it again, 68 notebooks in 26 chapters and nine parts, kept here as a reference for planning the other GeoStack tutorial series. The full page, with what each chapter teaches, lives in pipekit."
label: "tutorials-experiments"
date: "2026-12-19"
keywords: ["experiments", "reproducibility", "operators", "content hash", "caching", "simulation", "ensembles", "reanalysis", "observing-system experiments", "training", "emulators", "model registry", "provenance", "tutorials", "contents", "pipekit"]
---

+++ {"part": "abstract"}

pipekit has a tutorial series on running experiments, called *Run it again*.
It treats simulations, analyses, reanalyses, training runs and learning loops as one kind of thing: a pipeline of operators whose config has a hash, so a run can be cached, stored, compared and repeated.
It runs on one example throughout, the sea-surface temperature of one ocean basin, simulated with Hasselmann's stochastic climate model, analysed, reanalysed, emulated and learned from.
This page keeps only the tree, as context for planning a new series.
[The full page in pipekit](https://jejjohnson.github.io/pipekit/tutorials/) is the source: it says what each chapter is, its objectives, its symbols and key equations, what runs under the hood, where it breaks, and what each notebook will be built on.

+++

(tutorials-experiments-order)=
## How it is ordered

The whole series hangs on one idea: an experiment is a pipeline of operators, each with a config, and the hash of the config names the run, so the same config gives the same name, a cached result, a stored model and a score that point at each other.
Part I builds one step as an operator with a record and a hash, and Part II runs it many times, with failures as values and stops that can be resumed.
Parts III to VII each take one kind of experiment: simulation, analysis, reanalysis (with observing-system experiments), training, and learning inside the experiment.
Part VIII keeps what a run made, in a registry and a run record, and Part IX reruns whole experiments from one hash.
The 35 notebooks with a ★ are a core path that can be read alone.

pipekit owns the loops and the seams, not the algorithms: the models, analyses, networks, samplers and scores the experiments run stay in the series of sesmax, vardax, geonnax, pyrox and diagnostix, and a notebook here uses a few lines of toy code in their place.

(tutorials-experiments-tree)=
## The tree

The tree is a copy of the one on [the page in pipekit](https://jejjohnson.github.io/pipekit/tutorials/); when the two differ, pipekit is right.

```text
Run it again (68)        ★ = core path, ⚒ = needs new code

I · One step                                                  pipekit-ops, pipekit-array
  1  A step is an operator
     1.1 ★ An operator: a function with a config, a name and a record
     1.2 ★ Pipes, graphs and branches
     1.3   Seeing inside a pipeline: summaries, diagrams, taps and timings
  2  The same config, the same name
     2.1 ★ The record and its hash
     2.2 ★ Cache by hash: a rerun reads instead of computing
     2.3   Loading a pipeline you did not write: the sandbox
     2.4   Your own operator: the round-trip and hash tests
  3  Arrays by dim name
     3.1 ★ Dims by name on NumPy, JAX and xarray
     3.2   One kernel on every carrier
     3.3   NumPy or JAX, and the guard that reports a move

II · Many runs                                                pipekit-ops
  4  One input, then a thousand
     4.1 ★ Map over regions with a bounded window
     4.2 ★ Failures that do not stop the run
     4.3   Fold and Prefetch: forty years of files in one pass
  5  Loops that stop and resume
     5.1 ★ Until, Stop and a run that resumes
     5.2   When a stage is due: schedules and their combinations
     5.3   Deadlines and signals: a job that is killed and picks up

III · Simulation                                              pipekit-cycle, pipekit-jax, sesmax-experiment
  6  A simulation is a cycle
     6.1 ★ A model step as a forward model, a run as a cycle
     6.2   Composite models and the history a run keeps
  7  The whole run under one jit
     7.1 ★ ScanCycle and Rollout: n steps in one scan
     7.2 ★ Gradients through a rollout: store, checkpoint or truncate
     7.3   JaxOperator and its contract check
  8  Ensembles and perturbed parameters
     8.1 ★ An ensemble of initial states, looped and vmapped
     8.2 ★ A perturbed-parameter ensemble: a grid, a map and a cache
  9  Long runs
     9.1 ★ Years in chunks: monitors, checkpoints and a restart
     9.2   A scenario as a spec file, and the command line

IV · Analysis                                                 pipekit-ops, pipekit-array, pipekit-evaluate
  10 An analysis is a graph
     10.1 ★ Anomalies, a climatology and a trend as one pipeline
     10.2   Patches in padded batches, and a scikit-learn model over named dims
     10.3   A trained model over a region, as a pipeline
  11 Scores you can diff
     11.1 ★ Scorers, tags and the evaluation report
     11.2 ★ Two runs compared: filter, diff, rank and the report's hash
  12 The benchmark ladder
     12.1 ★ Tasks, rungs and the oracle: the benchmark cube
     12.2   Which reference each rung is scored against

V · Reanalysis                                                pipekit-cycle
  13 Forecast, then analysis
     13.1 ★ A DA cycle: forward model, observation operator, analysis step
     13.2 ★ Ensembles, with inflation and localisation as protocols
     13.3   Windows: smoothers, sliding windows and back-and-forth nudging
  14 A reanalysis production run
     14.1 ★ Thirty years in windows: cached, stored and restartable
     14.2   What was assimilated: the provenance of a reanalysis
     14.3   Two versions of a reanalysis: diff the pipelines, diff the scores
  15 Observing-system experiments
     15.1 ★ A nature run, synthetic observations and a free run              ⚒
     15.2   Irregular observations aligned to windows                        ⚒
     15.3   Does a new buoy array help? The OSSE benchmark                   ⚒

VI · Training                                                 pipekit-train
  16 A fit is an operator
     16.1 ★ The training loop: an MLP, an emulator and the artifact
     16.2 ★ Datasets and their hashes: arrays, iterables, mixtures, a cache
     16.3   Splits that do not leak, by year and by region                   ⚒
     16.4   Feeding the loop from Grain, and resuming mid-epoch
  17 Losses, callbacks and sweeps
     17.1 ★ Losses, callbacks and the run's history
     17.2 ★ A sweep over the learning rate and the width
  18 Bayesian backends
     18.1 ★ SVI and NUTS through the loop, with NumPyro
     18.2   NUTS from BlackJAX on the same model
  19 Other trainers, more devices
     19.1   One config on Keras
     19.2   A batch over a mesh of devices

VII · Learning                                                pipekit-train, pipekit-cycle
  20 Simulate, train, swap in
     20.1 ★ An emulator trained on simulations replaces the model in the cycle
     20.2   The same simulations read backwards: an amortised posterior
  21 Learning from the cycle
     21.1 ★ The model's error, learned from thirty years of analysis increments
     21.2   Retraining as new years arrive: a growing dataset and a moving tag
  22 The experiment that chooses its next run
     22.1 ★ Fit, choose, simulate, refit: a loop of experiments
     22.2   Stopping when the answer stops changing

VIII · Keep it                                                pipekit-experiment, pipekit-jax
  23 Models stored under their hash
     23.1 ★ Store, tag and load: the registry
     23.2 ★ Weights by hash, the skeleton in code
     23.3   Train, register, forecast
  24 The record of a run
     24.1 ★ Run, metrics, artifacts and provenance
     24.2   Writers and trackers: JSON lines, MLflow, a fan-out
     24.3   Steps a crash cannot corrupt
  25 Outside orchestrators
     25.1   Configs from Hydra, steps in Metaflow
     25.2   Data versions with DVC, recorded in the run

IX · Capstones
  26 Capstones
     26.1 ★ The basin end to end: simulate, reanalyse, train, score, store, rerun from one hash
     26.2   A gyre's perturbed-parameter ensemble, scored on the ladder
     26.3 ★ An emulator benchmark: three rungs, two reanalyses, one report
```
