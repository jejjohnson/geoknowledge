# ---
# jupyter:
#   jupytext:
#     text_representation:
#       extension: .py
#       format_name: percent
#       format_version: '1.3'
#       jupytext_version: 1.16.0
#   kernelspec:
#     display_name: Python 3
#     language: python
#     name: python3
# ---

# %% [markdown]
# # Background · the filter that improves itself
#
# Computes every number on `docs/background/self_improving_filter.md`: a simulated ocean
# section of 24 boxes, cycled by a Kalman filter whose loops are switched on one at a time
# (the belief, the drift, the noise, the choice of where to look, the share of the visits
# kept on a rota), and one filter tuned by two different examiners.
#
# Needs: NumPy and JAX. Run it by hand from the repository's root, in the one environment here with JAX:
#
#     pixi run -e coordax python notebooks/background/self_improving_filter.py
#
# It writes `docs/images/background_self_improving_filter/results.json`, which
# `make_svgs.py` beside it draws. Seeded, and in float64. A few minutes on a laptop.

# %%
"""Which loops of a cycled assimilation improve what, on a small simulated ocean."""

from __future__ import annotations

import itertools
import json
import pathlib

import jax
import jax.numpy as jnp
import numpy as np


jax.config.update("jax_enable_x64", True)

OUT = pathlib.Path(__file__).parents[2] / "docs/images/background_self_improving_filter"

# %% [markdown]
# ## The ocean
#
# A ring of 24 boxes of 50 km. The sea-level anomaly drifts one box per 10-day cycle, keeps
# 0.9 of itself, and takes new noise that is smooth along the section and strong near a jet.

# %%
# Shapes: D = 24 boxes; V = visits per cycle; T = cycles of a run
D = 24
CYCLES, GENERATIONS, SEEDS = 20, 10, 48                       # cycles in a generation
T = CYCLES * GENERATIONS
DAMP, SIGMA_OBS, SIGMA_GUESS = 0.9, 2.0, 4.0                  # -, cm, cm
TRUE_DRIFT = 1                                                # boxes per cycle
JET = 8                                                       # the most energetic box, 0-based
JET_BOXES = jnp.arange(5, 12)                                 # the 7 boxes counted as the jet

box = jnp.arange(D)
apart = jnp.abs(box[:, None] - box)
apart = jnp.minimum(apart, D - apart)                         # (D, D) boxes apart, on the ring
NOISE_CORR = jnp.exp(-0.5 * (apart / 1.2) ** 2) + 1e-6 * jnp.eye(D)
NOISE_CHOL = jnp.linalg.cholesky(NOISE_CORR)
sigma_true = 1.5 + 6.5 * jnp.exp(-0.5 * (apart[JET] / 2.2) ** 2)   # (D,) cm

# the prior on log(σ / 4 cm): smooth along the section, standard deviation 0.7
PRIOR_PRECISION = jnp.linalg.inv(0.7**2 * jnp.exp(-0.5 * (apart / 2.0) ** 2) + 0.01 * jnp.eye(D))


def noise_cov(sigma):
    """Σ_η = diag(σ) C diag(σ), shape (D, D)."""
    return NOISE_CORR * sigma[:, None] * sigma


def stationary_cov(sigma, drift):
    """The covariance the model settles to with no observations, shape (D, D)."""
    q = noise_cov(sigma)

    def step(p, _):
        return DAMP**2 * jnp.roll(p, (drift, drift), (0, 1)) + q, None

    return jax.lax.scan(step, jnp.zeros((D, D)), None, length=60)[0]


def simulate(keys, cycles, visits):
    """The true anomalies (cycles, D) and the errors of the visits (cycles, V)."""
    key_start, key_noise, key_obs = keys
    start = jnp.linalg.cholesky(stationary_cov(sigma_true, TRUE_DRIFT)) @ jax.random.normal(key_start, (D,))
    noise = jax.random.normal(key_noise, (cycles, D)) @ NOISE_CHOL.T * sigma_true

    def step(x, eta):
        x = DAMP * jnp.roll(x, TRUE_DRIFT) + eta
        return x, x

    return jax.lax.scan(step, start, noise)[1], SIGMA_OBS * jax.random.normal(key_obs, (cycles, visits))


# %% [markdown]
# ## The filter and the policy

# %%
def predict(mean, cov, q, drift):
    """Loop 1, forecast: μ ← F μ, Σ ← F Σ Fᵀ + Σ_η."""
    return DAMP * jnp.roll(mean, drift), DAMP**2 * jnp.roll(cov, (drift, drift), (0, 1)) + q


def analyse_one(mean, cov, j, y):
    """Loop 1, analysis of one visit to box j, and the log evidence of its reading."""
    s = cov[j, j] + SIGMA_OBS**2
    r = y - mean[j]
    gain = cov[:, j] / s
    evidence = -0.5 * (r * r / s + jnp.log(2 * jnp.pi * s))
    return mean + gain * r, cov - jnp.outer(gain, cov[j]), evidence


def analyse(mean, cov, boxes, ys):
    """Every visit of a cycle, one after the other."""
    total = 0.0
    for v in range(boxes.shape[0]):
        mean, cov, evidence = analyse_one(mean, cov, boxes[v], ys[v])
        total += evidence
    return mean, cov, total


def choose(cov, t, ties, visits, on_rota):
    """Loop 3: `on_rota` visits follow a list, the rest shrink tr Σ the most, greedily.

    With the same noise in every box many visits are equally good, and rounding would pick
    one of them. `ties`, shape (D,), draws among them instead.
    """
    boxes = []
    for v in range(visits):
        if v < on_rota:
            j = (t * on_rota + v) * 7 % D
        else:
            j = jnp.argmax(jnp.sum(cov**2, 0) / (jnp.diag(cov) + SIGMA_OBS**2) + ties)
        cov = cov - jnp.outer(cov[:, j], cov[j]) / (cov[j, j] + SIGMA_OBS**2)
        boxes.append(j)
    return jnp.stack(boxes)


def tie_breaks(key, cycles):
    """Random preferences far smaller than any real difference in tr Σ, cm², shape (cycles, D)."""
    return 1e-6 * jax.random.uniform(jax.random.fold_in(key, 1), (cycles, D))


def run_generation(mean, cov, sigma, drift, truth, errors, ties, first, on_rota, cycling=True):
    """Cycle the filter through one generation; the scores of each cycle come back."""
    q, climate = noise_cov(sigma), stationary_cov(sigma, drift)

    def step(state, inputs):
        x, e, tie, t = inputs
        mean, cov = predict(*state, q, drift)
        if not cycling:
            mean, cov = jnp.zeros(D), climate
        boxes = choose(cov, t, tie, errors.shape[1], on_rota)
        ys = x[boxes] + e
        mean, cov, evidence = analyse(mean, cov, boxes, ys)
        return (mean, cov), (boxes, ys, jnp.mean((mean - x) ** 2), jnp.trace(cov) / D, evidence)

    return jax.lax.scan(step, (mean, cov), (truth, errors, ties, first + jnp.arange(truth.shape[0])))


# %% [markdown]
# ## Loop 2: fit the system to the record

# %%
def minus_log_evidence(theta, drift, boxes, ys):
    """−log p(y | a; θ) of every cycle so far; θ = log(σ / 4 cm), shape (D,)."""
    sigma = SIGMA_GUESS * jnp.exp(theta)
    q = noise_cov(sigma)

    def step(state, inputs):
        mean, cov, evidence = analyse(*predict(*state, q, drift), *inputs)
        return (mean, cov), evidence

    start = (jnp.zeros(D), stationary_cov(sigma, drift))
    return -jax.lax.scan(step, start, (boxes, ys))[1].sum()


def penalised(theta, *record):
    return minus_log_evidence(theta, *record) + 0.5 * theta @ PRIOR_PRECISION @ theta


def fit_noise(theta, *record):
    """45 steps of Adam on the penalised evidence, from the last fit."""

    def step(state, k):
        theta, m, v = state
        g = jax.grad(penalised)(theta, *record)
        m, v = 0.9 * m + 0.1 * g, 0.99 * v + 0.01 * g**2
        size = (m / (1 - 0.9 ** (k + 1))) / (jnp.sqrt(v / (1 - 0.99 ** (k + 1))) + 1e-8)
        return (theta - 0.08 * size, m, v), None

    return jax.lax.scan(step, (theta, 0 * theta, 0 * theta), jnp.arange(45))[0][0]


# %% [markdown]
# ## The runs: which loops are on

# %%
def experiment(*, noise, drift, on_rota, visits=3, cycling=True, oracle=False):
    """One setup on the 48 simulated oceans; each score has shape (SEEDS, GENERATIONS)."""

    def one(key):
        truth, errors = simulate(jax.random.split(key, 3), T, visits)
        ties = tie_breaks(key, T)
        theta = jnp.log(sigma_true / SIGMA_GUESS) if oracle else jnp.zeros(D)
        c = jnp.array(TRUE_DRIFT if oracle else 0)
        fits = jnp.stack([theta, theta])                      # (2, D), one per candidate drift
        all_boxes, all_ys = jnp.zeros((T, visits), int), jnp.zeros((T, visits))
        mean, cov = jnp.zeros(D), stationary_cov(SIGMA_GUESS * jnp.exp(theta), 0)
        scores = []
        for g in range(GENERATIONS):
            now, end = slice(g * CYCLES, (g + 1) * CYCLES), (g + 1) * CYCLES
            args = (truth[now], errors[now], ties[now], g * CYCLES, on_rota, cycling)
            runs = [run_generation(mean, cov, SIGMA_GUESS * jnp.exp(theta), k, *args) for k in (0, 1)]
            (mean, cov), (boxes, ys, mse, spread, _) = jax.tree.map(lambda a, b: jnp.where(c == 0, a, b), *runs)
            all_boxes, all_ys = all_boxes.at[now].set(boxes), all_ys.at[now].set(ys)
            scores.append((mse.mean(), spread.mean(), c, jnp.isin(boxes, JET_BOXES).mean()))
            if g < GENERATIONS - 1 and (noise or drift):
                record = (all_boxes[:end], all_ys[:end])
                if noise:
                    fits = jnp.stack([fit_noise(fits[k], k, *record) for k in (0, 1)])
                if drift:
                    c = jnp.argmin(jnp.stack([penalised(fits[k], k, *record) for k in (0, 1)]))
                theta = fits[c]
        return jax.tree.map(lambda *a: jnp.stack(a), *scores)

    return [np.asarray(a) for a in jax.jit(jax.vmap(one))(jax.random.split(jax.random.key(7), SEEDS))]


def summary(**setup):
    """Root-mean-square errors, cm: by generation, and over the second half of the run."""
    mse, spread, drift, jet = experiment(**setup)
    late = mse[:, GENERATIONS // 2 :]
    per_ocean = np.sqrt(late.mean(1))
    return dict(
        real_by_generation=np.sqrt(mse.mean(0)).round(3).tolist(),
        reported_by_generation=np.sqrt(spread.mean(0)).round(3).tolist(),
        real=round(float(np.sqrt(late.mean())), 3),
        std_error=round(float(per_ocean.std(ddof=1) / SEEDS**0.5), 3),
        found_the_drift=round(float(drift[:, -1].mean()), 3),
        visits_to_the_jet=round(float(jet[:, -1].mean()), 3),
    )


results = {"no_cycling": summary(noise=False, drift=False, on_rota=3, cycling=False)}
for noise, drift, look in itertools.product((False, True), repeat=3):
    on = [name for name, flag in (("drift", drift), ("noise", noise), ("look", look)) if flag]
    results["+".join(["cycle", *on])] = summary(noise=noise, drift=drift, on_rota=0 if look else 3)
for on_rota in (1, 2):
    results[f"cycle+drift+noise+look, {on_rota} on the rota"] = summary(noise=True, drift=True, on_rota=on_rota)
results["told the truth, look"] = summary(noise=False, drift=False, on_rota=0, oracle=True)
results["told the truth, rota"] = summary(noise=False, drift=False, on_rota=3, oracle=True)
results["told the truth, look, 6 visits"] = summary(noise=False, drift=False, on_rota=0, visits=6, oracle=True)
for name, r in results.items():
    print(f"{name:42s} {r['real']:.2f} ± {r['std_error']:.2f} cm, jet {r['visits_to_the_jet']:.2f}")


# %% [markdown]
# ## One knob, two examiners
#
# The filter knows the drift and the pattern of the noise. Each generation it makes its visits
# with the size it has, then replays that one record with the size at three quarters, the same
# and four thirds, and keeps what its examiner scores best.

# %%
def replay(mean, cov, sigma, boxes, ys):
    """Cycle the filter over visits already made; the reported spread and log evidence of each."""
    q = noise_cov(sigma)

    def step(state, inputs):
        mean, cov, evidence = analyse(*predict(*state, q, TRUE_DRIFT), *inputs)
        return (mean, cov), (jnp.trace(cov) / D, evidence)

    return jax.lax.scan(step, (mean, cov), (boxes, ys))[1]


def tuned_by(examiner, generations=16, factor=0.75):
    """`own`: the smallest reported spread wins. `new data`: the largest log evidence does."""

    def one(key):
        cycles = CYCLES * generations
        truth, errors = simulate(jax.random.split(key, 3), cycles, 3)
        ties = tie_breaks(key, cycles)
        log_size = jnp.log(2.0)
        mean, cov = jnp.zeros(D), stationary_cov(2 * sigma_true, TRUE_DRIFT)
        scores = []
        for g in range(generations):
            now = slice(g * CYCLES, (g + 1) * CYCLES)
            args = (truth[now], errors[now], ties[now], g * CYCLES, 0)
            start = (mean, cov)
            (mean, cov), (boxes, ys, mse, spread, _) = run_generation(
                *start, jnp.exp(log_size) * sigma_true, TRUE_DRIFT, *args
            )
            scores.append((mse.mean(), spread.mean()))
            tries = log_size + jnp.log(factor) * jnp.array([1.0, 0.0, -1.0])
            replays = [replay(*start, jnp.exp(size) * sigma_true, boxes, ys) for size in tries]
            spreads, evidences = (jnp.stack([r[i].mean() for r in replays]) for i in (0, 1))
            log_size = tries[jnp.argmin(spreads) if examiner == "own" else jnp.argmax(evidences)]
        return jax.tree.map(lambda *a: jnp.stack(a), *scores)

    real, spread = jax.jit(jax.vmap(one))(jax.random.split(jax.random.key(11), SEEDS))
    return dict(
        real_by_generation=np.sqrt(np.asarray(real).mean(0)).round(3).tolist(),
        reported_by_generation=np.sqrt(np.asarray(spread).mean(0)).round(3).tolist(),
    )


examiners = {name: tuned_by(name) for name in ("own", "new data")}

OUT.mkdir(parents=True, exist_ok=True)
page = dict(sigma_true=np.asarray(sigma_true).round(3).tolist(), loops=results, examiners=examiners)
(OUT / "results.json").write_text(json.dumps(page, indent=1) + "\n")
