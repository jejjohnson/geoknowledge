---
title: "The filter that improves itself"
subtitle: "GeoStack · background · mathematical modelling"
short_title: "The self-improving filter"
label: "bg-self-improving-filter"
description: "Recursive self-improvement explained with data assimilation: the loops of the modelling cycle switched on one at a time in a simulated ocean with a Kalman filter, what each one buys, why it levels off, and a filter that marks its own homework."
date: "2026-12-22"
keywords: [data assimilation, Kalman filter, policy, self-improvement, targeted observations]
---

Recursive self-improvement can be explained with data assimilation. Anyone who has cycled a Kalman filter has already run the first loop. We add the others one at a time, on the graph of the [decision stack](#decision-stack), and measure what each one buys on a small simulated ocean.

- **Cycling is recursion, but it isn't self-improvement.** Today's analysis starts tomorrow's forecast, and after a while the error settles at a level set by the model and the observing system.
- **Self-improvement means the filter changes its own rules:** its error settings, its physics, where it looks, and how it decides where to look.
- **The loops multiply.** In the experiment below, learning the noise alone cuts the error by 0.11 cm, and choosing where to look alone also by 0.11 cm. Together they cut it by 1.21 cm.
- **It levels off.** The error reaches a floor that no tuning gets under. Only something from outside the loop, such as more instruments, lowers the floor.
- **It must not mark its own work.** When the same filter was scored by its own error bars, it reported 0.23 cm while the real error was 7.7 cm.

(bg-self-improving-filter-graph)=
## The cycle has three loops, and needs a fourth

This is [the cycle of the decision stack](#fig-decision-stack-loop) with its loops numbered, and one box added at the bottom. In the original the policy decides, but nothing ever asks whether the policy itself is any good.

::::{figure}
:label: fig-bg-self-improving-filter-cycle
:no-subfigures:

```{image} ../images/background_self_improving_filter/cycle-light.svg
:class: gs-only-light
:alt: The modelling cycle. The real-world system feeds a model and observations, which meet at compare. Random misfit goes to the inner loop, whose belief becomes the next prior: loop 1. Systematic misfit goes to the outer loop, which revises the model or the observing system: loop 2. The belief goes to decide, whose action changes the system or what is seen: loop 3. A new box, improve the policy, judges the policy's choices and hands back better settings: loop 4.
```

```{image} ../images/background_self_improving_filter/cycle-dark.svg
:class: gs-only-dark
:alt: The modelling cycle. The real-world system feeds a model and observations, which meet at compare. Random misfit goes to the inner loop, whose belief becomes the next prior: loop 1. Systematic misfit goes to the outer loop, which revises the model or the observing system: loop 2. The belief goes to decide, whose action changes the system or what is seen: loop 3. A new box, improve the policy, judges the policy's choices and hands back better settings: loop 4.
```

Loops 1 to 3 are in the decision stack's figure. Loop 4 is our addition: the policy is itself judged and changed. Dashed lines change what the next observations look like or what the model is.
::::

:::{table} What each loop changes, and what it holds fixed.
:label: tbl-bg-self-improving-filter-loops
| Loop | What it changes | What it holds fixed | Forecasting version |
| --- | --- | --- | --- |
| **1 · Belief** | the state $\vect{x}_t$ | everything else | the analysis cycle, every few days |
| **2 · System** | the parameters $\gvect{\theta}$: noise, drift | the policy | retuning error covariances, then a model upgrade |
| **3 · Policy** | the action $\vect{a}_t$: where to look | the rule that picks it | targeted observations, glider tasking |
| **4 · Policy's rule** | the settings $\gvect{\phi}$ of the policy | the goal, and who checks it | redesigning the observing strategy |
:::

Each loop runs more slowly than the one before, because it needs many turns of the inner one to learn from. Each also stands on the one before: a wrong setting outside spoils every turn inside.

(bg-self-improving-filter-ocean)=
## The ocean we will use

A section of ocean is cut into 24 boxes, and we want the sea level anomaly in each. Eddies drift along it. A few boxes near a jet are energetic, the rest are quiet. We can visit only 3 boxes per cycle. Because this is a simulation, we know the truth and can score every map against it.

::::{figure}
:label: fig-bg-self-improving-filter-ocean
:no-subfigures:

```{image} ../images/background_self_improving_filter/ocean-light.svg
:class: gs-only-light
:alt: Bars of the true model noise in each of the 24 boxes: about 1.5 cm in quiet boxes, rising to 8 cm at the centre of the jet. A dashed line at 4 cm is the filter's first guess, the same in every box.
```

```{image} ../images/background_self_improving_filter/ocean-dark.svg
:class: gs-only-dark
:alt: Bars of the true model noise in each of the 24 boxes: about 1.5 cm in quiet boxes, rising to 8 cm at the centre of the jet. A dashed line at 4 cm is the filter's first guess, the same in every box.
```

How much new, unpredictable sea level appears in each box per cycle. The filter doesn't know this. It starts by assuming 4 cm everywhere, and that nothing drifts.
::::

:::{table} The running example: a 1,200 km ocean section, simulated.
:label: tbl-bg-self-improving-filter-setup
| Quantity | Value |
| --- | --- |
| Boxes $D_x$, and their width | 24, 50 km |
| Cycle length | 10 days |
| Boxes seen per cycle $D_y$ | 3 |
| True drift: one box per cycle | 5.8 cm s⁻¹ |
| Memory kept per cycle $c_\text{damp}$ | 0.9 |
| Observation error $\sigma_\varepsilon$ | 2 cm |
| True model noise $\sigma_{\eta,d}$, quiet to jet | 1.5 to 8 cm |
| Typical size of the anomaly | 8.5 cm |
| Length of a run: 10 generations of 20 cycles | 5.5 years |
:::

We ran each setup on the same 48 simulated oceans. Errors below are for the whole section, averaged over the second half of the run, unless we say otherwise.

$t$ counts cycles, $d$ counts boxes, and $i$ counts generations, the turns of the slow loops.

:::{table} The symbols and their shapes.
:label: tbl-bg-self-improving-filter-symbols
| Symbol | Meaning | Shape |
| --- | --- | --- |
| $\vect{x}_t$ | state: sea level anomaly, cm | $\mathbb{R}^{D_x}$ |
| $\vect{y}_t$ | the observations of cycle $t$, cm | $\mathbb{R}^{D_y}$ |
| $\vect{a}_t$ | action: which boxes to visit | $\{1, \ldots, D_x\}^{D_y}$ |
| $\mat{H}_a$ | picks the visited boxes out of the state | $\mathbb{R}^{D_y \times D_x}$ |
| $\mat{F}$ | the model: drift, then damp | $\mathbb{R}^{D_x \times D_x}$ |
| $q_t$ | belief: mean $\gvect{\mu}_{x,t \mid t}$, covariance $\gmat{\Sigma}_{x,t \mid t}$ | $\mathbb{R}^{D_x}$, $\mathbb{R}^{D_x \times D_x}$ |
| $\gmat{\Sigma}_\eta, \gmat{\Sigma}_\varepsilon$ | model-noise and observation-error covariances | $\mathbb{R}^{D_x \times D_x}$, $\mathbb{R}^{D_y \times D_y}$ |
| $\gvect{\theta}$ | what loop 2 learns: the drift, and one $\sigma_{\eta,d}$ per box | $\mathbb{R}^{D_x + 1}$ |
| $\gvect{\phi}$ | settings of the policy | $\mathbb{R}^{D_\phi}$ |
:::

(bg-self-improving-filter-belief)=
## Loop 1: the belief

This is the ordinary Kalman filter. The forecast carries the belief forward, the innovation $\vect{r}_t$ says how wrong the forecast was, and the gain $\mat{G}_t$ decides how much of that to believe. First the forecast:

$$
\gvect{\mu}_{x,t \mid t-1} = \mat{F} \gvect{\mu}_{x,t-1 \mid t-1}
$$

$$
\gmat{\Sigma}_{x,t \mid t-1} = \mat{F} \gmat{\Sigma}_{x,t-1 \mid t-1} \mat{F}^\top + \gmat{\Sigma}_\eta
$$

Then the comparison with the new data, with $\vect{r}_t \in \mathbb{R}^{D_y}$, $\gmat{\Sigma}_{y,t} \in \mathbb{R}^{D_y \times D_y}$ and $\mat{G}_t \in \mathbb{R}^{D_x \times D_y}$:

$$
\vect{r}_t = \vect{y}_t - \mat{H}_a \gvect{\mu}_{x,t \mid t-1}
$$

$$
\gmat{\Sigma}_{y,t} = \mat{H}_a \gmat{\Sigma}_{x,t \mid t-1} \mat{H}_a^\top + \gmat{\Sigma}_\varepsilon
$$

$$
\mat{G}_t = \gmat{\Sigma}_{x,t \mid t-1} \mat{H}_a^\top \gmat{\Sigma}_{y,t}^{-1}
$$

And the analysis:

$$
\gvect{\mu}_{x,t \mid t} = \gvect{\mu}_{x,t \mid t-1} + \mat{G}_t \vect{r}_t
$$

$$
\gmat{\Sigma}_{x,t \mid t} = \gmat{\Sigma}_{x,t \mid t-1} - \mat{G}_t \mat{H}_a \gmat{\Sigma}_{x,t \mid t-1}
$$

**It is recursive, but it settles.** Each cycle the observations remove some uncertainty and the model noise puts some back. When the two balance, the average error stops falling. Another thousand cycles won't help, because none of them changes $\mat{F}$, $\gmat{\Sigma}_\eta$ or $\mat{H}_a$.

**It can also make things worse.** Our filter starts out believing that eddies stay put. Its error is 7.89 cm. If we stop cycling and start every map afresh from the long-term average, the error is lower, 7.33 cm. The filter carries yesterday's eddy forward in the wrong place, and it does so with confidence.

:::{tip}
Feeding a result back in amplifies whatever the rules are. With good rules it accumulates knowledge. With wrong ones it accumulates error.
:::

(bg-self-improving-filter-system)=
## Loop 2: the system

If the misfits were only random, loop 1 would be enough. A misfit that keeps the same shape says a rule is wrong. The score to use is the *evidence*: how probable the new data were under the forecast made before seeing them.

$$
\log p(\vect{y}_{1:T} \mid \vect{a}_{1:T}; \gvect{\theta}) = -\frac{1}{2} \sum_{t=1}^{T} ( \vect{r}_t^\top \gmat{\Sigma}_{y,t}^{-1} \vect{r}_t + \log \vert 2 \pi \gmat{\Sigma}_{y,t} \vert )
$$

$$
\gvect{\theta}^{(i+1)} = \mathrm{argmax}_{\gvect{\theta}} ( \log p(\vect{y}_{1:T} \mid \vect{a}_{1:T}; \gvect{\theta}) + \log p(\gvect{\theta}) )
$$

$T$ is the number of cycles so far. The first term punishes surprises. The second punishes vague forecasts, so the filter can't win by claiming huge error bars. This is the full-likelihood cousin of the innovation checks used in forecasting centres [@desroziers2005diagnosis; @tandeo2020review]. It climbs the ladder of the [outer loop](#outer-loop), and the order of the rungs matters:

::::{figure}
:label: fig-bg-self-improving-filter-system
:no-subfigures:

```{image} ../images/background_self_improving_filter/system-light.svg
:class: gs-only-light
:alt: Real error with nothing learned 7.89 cm, noise only 7.93 cm, drift only 5.02 cm, drift and noise 4.91 cm.
```

```{image} ../images/background_self_improving_filter/system-dark.svg
:class: gs-only-dark
:alt: Real error with nothing learned 7.89 cm, noise only 7.93 cm, drift only 5.02 cm, drift and noise 4.91 cm.
```

Real error of the whole section, with the 3 visits on a fixed rota.
::::

Learning the drift is the big step. Learning the noise while the drift is still wrong buys nothing here: the filter blames the noise for what is really missing physics.

**Choosing where to look doesn't spoil this score.** The policy picked the boxes from past data only, and those data are already in the sum, so the policy's factor in the joint doesn't involve $\gvect{\theta}$ and drops out. A plain average of the misfits *would* be spoiled, since it comes only from boxes the policy found interesting.

(bg-self-improving-filter-policy)=
## Loop 3: the policy

Until now the 3 visits went round the boxes on a fixed rota. A policy uses the belief instead:

$$
\vect{a}_t = \pi(q_{t-1}; \gvect{\theta}, \gvect{\phi})
$$

The simplest useful one asks which visits would shrink the total uncertainty the most:

$$
\vect{a}_t = \mathrm{argmin}_{\vect{a}} \mathrm{tr}( \gmat{\Sigma}_{x,t \mid t}(\vect{a}; \gvect{\theta}) )
$$

$\gmat{\Sigma}_{x,t \mid t}(\vect{a}; \gvect{\theta})$ is the covariance the filter expects to have after visiting $\vect{a}$, and we pick the boxes greedily, one at a time. This rule sits partway up the [ladder of planning approximations](#decision-stack-approximation):

:::{table} Five policies, from blind to learned.
:label: tbl-bg-self-improving-filter-policies
| Policy | What it sees | In this ocean |
| --- | --- | --- |
| **Rota** | nothing, it follows a list | ran, as the baseline |
| **Certainty equivalence** | the best estimate only, so it never pays to look | can't choose: every visit looks worthless |
| **One step ahead** | the error bars after the next visit | ran, as "choose where to look" |
| **Planner** | several cycles ahead, replanned each time | not run |
| **[Learned policy](#decision-stack-policy)** | the belief, through a trained map $\pi(\vect{a} \mid q; \gvect{\phi})$ | not run |
:::

**A fact worth pausing on.** In a linear, Gaussian filter the covariance never depends on the values observed. So with $\gvect{\theta}$ fixed, this policy's whole itinerary could be printed before the first ship leaves. It only starts reacting to the data once loop 2 lets the data change $\gvect{\theta}$. That is where the loops join up.

(bg-self-improving-filter-together)=
## Together, the loops multiply

::::{figure}
:label: fig-bg-self-improving-filter-curves
:no-subfigures:

```{image} ../images/background_self_improving_filter/curves-light.svg
:class: gs-only-light
:alt: Real error against generation. Cycling only stays near 7.9 cm, worse than not cycling at all, near 7.3. Learning the drift brings it to 5.02, learning the noise as well to 4.91, and choosing where to look as well to 3.81, close to the floor at 3.73 cm.
```

```{image} ../images/background_self_improving_filter/curves-dark.svg
:class: gs-only-dark
:alt: Real error against generation. Cycling only stays near 7.9 cm, worse than not cycling at all, near 7.3. Learning the drift brings it to 5.02, learning the noise as well to 4.91, and choosing where to look as well to 3.81, close to the floor at 3.73 cm.
```

Real error in cm, average of 48 simulated oceans, as the loops are added from the top down. The labels give the average over the second half. Grey: the other combinations. Dashed: the floor, reached by a filter told the true drift and noise from the start.
::::

Now take the drift as learned, and compare the last two loops:

::::{figure}
:label: fig-bg-self-improving-filter-together
:no-subfigures:

```{image} ../images/background_self_improving_filter/together-light.svg
:class: gs-only-light
:alt: Real error with the rota and the noise not learned 5.02 cm, policy only 4.91 cm, learned noise only 4.91 cm, both 3.81 cm.
```

```{image} ../images/background_self_improving_filter/together-dark.svg
:class: gs-only-dark
:alt: Real error with the rota and the noise not learned 5.02 cm, policy only 4.91 cm, learned noise only 4.91 cm, both 3.81 cm.
```

Real error with the drift learned in all four runs.
::::

Neither one helps much alone. The policy without the learned noise thinks every box is equally unpredictable, so it spreads its visits: 29 % go to the jet, which is 29 % of the section. Once the noise is learned, 99.9 % go there. **Learning tells the policy where looking matters, and the policy turns that into a better map.** The two together save 1.21 cm. Added separately they would save about 0.22 cm.

::::{dropdown} All the numbers
:::{table} Every run: the real error, with its standard error over the 48 oceans, and where the visits went in the last generation.
:label: tbl-bg-self-improving-filter-runs
| Loops switched on | Real error, cm | Visits to the jet |
| --- | --- | --- |
| none: every map starts from the long-term average | 7.33 ± 0.07 | 28 % |
| cycling only | 7.89 ± 0.09 | 28 % |
| cycling, policy | 7.67 ± 0.09 | 29 % |
| cycling, drift | 5.02 ± 0.03 | 28 % |
| cycling, drift, policy | 4.91 ± 0.04 | 29 % |
| cycling, noise | 7.93 ± 0.09 | 28 % |
| cycling, noise, policy | 6.54 ± 0.06 | 69 % |
| cycling, drift, noise | 4.91 ± 0.03 | 28 % |
| **all: cycling, drift, noise, policy** | 3.81 ± 0.04 | 100 % |
| all, 1 visit of 3 on the rota | 4.08 ± 0.03 | 74 % |
| all, 2 visits of 3 on the rota | 4.21 ± 0.03 | 53 % |
| told the true drift and noise, policy | 3.73 ± 0.03 | 100 % |
| told the true drift and noise, rota | 4.90 ± 0.03 | 28 % |
| told the true drift and noise, policy, 6 visits | 2.78 ± 0.01 | 67 % |
:::
::::

(bg-self-improving-filter-rule)=
## Loop 4: improving the policy

We chose the rule "shrink the uncertainty" by hand. Loop 4 asks whether that rule is any good, and changes it. Here $\gvect{\phi}$ is a single setting: how many of the 3 visits stay on the rota, as insurance against a wrong model.

::::{figure}
:label: fig-bg-self-improving-filter-insurance
:no-subfigures:

```{image} ../images/background_self_improving_filter/insurance-light.svg
:class: gs-only-light
:alt: Real error with 0 visits on the rota 3.81 cm, 1 of 3 4.08 cm, 2 of 3 4.21 cm, all 3 4.91 cm.
```

```{image} ../images/background_self_improving_filter/insurance-dark.svg
:class: gs-only-dark
:alt: Real error with 0 visits on the rota 3.81 cm, 1 of 3 4.08 cm, 2 of 3 4.21 cm, all 3 4.91 cm.
```

Real error against the number of visits kept on the rota, with every other loop on.
::::

In this ocean insurance costs more than it saves, so loop 4 would set it to zero. That does not carry over to a real one. The drift here sweeps every eddy past the visited boxes, so nothing stays hidden for long. Where water stays put, a box that is never visited can be wrong forever.

Control theory calls this the *dual control* problem, after Feldbaum: an action both does a job and teaches us about the system, and the two pull against each other [@klenske2016dual]. A policy that only does the job can starve the learning it depends on.

We scored this against the simulated truth. A real system has none, so loop 4 has to be judged on observations the policy didn't choose, which is the subject of [the section on marking its own homework](#bg-self-improving-filter-homework).

(bg-self-improving-filter-recursive)=
## So what exactly is recursive self-improvement?

Put everything the system carries into one bundle $\mathcal{B}$ (belief, parameters, policy settings), and write one generation as an update $\mathcal{U}$ of the whole bundle, all four loops run once:

$$
\mathcal{B}^{(i)} = (q^{(i)}, \gvect{\theta}^{(i)}, \gvect{\phi}^{(i)})
$$

$$
\mathcal{B}^{(i+1)} = \mathcal{U}(\mathcal{B}^{(i)}, \mathcal{D}^{(i)})
$$

$$
\mathcal{D}^{(i)} \sim p(\mathcal{D} \mid \mathcal{B}^{(i)})
$$

$\mathcal{D}^{(i)}$ is the data gathered in generation $i$. Three things to read off:

- **Recursive:** the output of one update is the input of the next. Loop 1 alone already has this.
- **Self:** the bundle holds the rules, $\gvect{\theta}$ and $\gvect{\phi}$, and not only the answer $q$. And through the policy, the bundle decides what data it will learn from next.
- **Improvement:** the real error falls. That has to be measured, and nothing in the equations promises it.

The strongest version, the one people worry about in AI, goes one step further and lets the system rewrite $\mathcal{U}$ itself. I. J. Good imagined it in the 1960s: a machine that designs better machines, each better at designing the next [@good1966ultraintelligent]. Our filter doesn't do that. We wrote $\mathcal{U}$, and it stays as we wrote it.

### Why ours levels off

Let $\Delta_i$ be how much the error drops in generation $i$, and $\rho$ the ratio of one drop to the one before:

$$
\Delta_{i+1} = \rho \Delta_i
$$

$$
\sum_{i=0}^{\infty} \Delta_i = \frac{\Delta_0}{1 - \rho} \text{ if } 0 \leq \rho < 1
$$

If each gain makes the next one smaller, the total is finite. If each gain made the next one *larger*, $\rho > 1$, it would take off. With all loops on, our error went 7.91, 4.44, 3.89 cm. The drops are 3.47 and 0.55, so $\rho$ is about 0.16. After that, the changes are lost in the sampling noise.

There are three reasons, and they aren't special to this toy:

- **The floor is set by the world.** Three visits per cycle and an ocean that keeps making new eddies leave 3.73 cm even to a filter that knows all the right rules.
- **Learning a fixed thing slows down.** Each generation adds a similar amount of information about $\gvect{\theta}$, so its error bar shrinks like $1 / \sqrt{i}$.
- **The return path is weak.** Better parameters gave a better policy, but the better policy didn't speed up the learning: the filter with a policy got close to its floor no sooner than the one on a rota did. The feedback runs mostly one way.

**To go lower, change something the loop can't reach.** Doubling the visits from 3 to 6 moves the floor from 3.73 to 2.78 cm. That is the last rung of the outer loop, the observing system. So the question to ask of any self-improving system is what sets its floor, and whether the system can move it.

(bg-self-improving-filter-homework)=
## The loop that marks its own homework

Here is the same filter with the right drift and one knob left: the overall size of the model noise. Each generation it makes its visits, replays that same record with the knob a bit lower, the same, and a bit higher, and keeps whichever scores best. The only difference between the two panels is what gives the score.

::::{figure}
:label: fig-bg-self-improving-filter-examiners
:no-subfigures:

```{image} ../images/background_self_improving_filter/examiners-light.svg
:class: gs-only-light
:alt: Two panels over 16 generations. Scored by its own error bars, the reported error falls steadily to 0.23 cm while the real error stays under 4 cm for seven generations and then climbs to 7.7 cm. Scored on forecasts of new data, the reported and the real error meet near 3.7 cm after a few generations and stay together.
```

```{image} ../images/background_self_improving_filter/examiners-dark.svg
:class: gs-only-dark
:alt: Two panels over 16 generations. Scored by its own error bars, the reported error falls steadily to 0.23 cm while the real error stays under 4 cm for seven generations and then climbs to 7.7 cm. Scored on forecasts of new data, the reported and the real error meet near 3.7 cm after a few generations and stay together.
```

Real error against the error the filter reports, in cm, by generation. Average of 48 simulated oceans.
::::

On the left, the filter finds the easy way to look accurate: assume the model is perfect. Its error bars shrink, the gain goes to zero, and it stops listening to the observations. This is filter divergence, reached by optimisation.

**The dangerous part is the beginning.** At first the left filter really does improve, since the knob started too high, and the real error stays under 4 cm until generation 7. By then it reports 1.7 cm. Its own dashboard shows nothing but progress.

:::{table} Four guards against marking our own homework.
:label: tbl-bg-self-improving-filter-guards
| Guard | In data assimilation | What it stops |
| --- | --- | --- |
| **Score before you learn** | compare the forecast with the data *before* assimilating them | grading on answers already seen |
| **Keep some data aside** | a few visits at random, never used for tuning | a policy that only looks where it does well |
| **Check the error bars** | real misfit against reported spread | growing confidence without growing skill |
| **Keep the examiner outside** | the loop can't change the goal, the test data or the pass mark | improving the score in place of the map |
:::

(bg-self-improving-filter-code)=
## The whole thing as code

The four loops nest. Every function below is a placeholder that the reader would define (the `user` marker), so none is a GeoStack call.

```python
# D_x = 24 boxes, D_y = 3 visits per cycle, 20 cycles per generation
#
# belief           q      mean (D_x,), covariance (D_x, D_x)
# params           θ      the drift () and the noise (D_x,)
# policy_settings  φ      ()

for generation in range(num_generations):
    for cycle in range(cycles_per_generation):
        # user · q_t∣t-1 = 𝒩(F μ, F Σ_x Fᵀ + Σ_η)          → (D_x,), (D_x, D_x)
        forecast = predict(belief, params)
        # user · LOOP 3: a_t = π(q; θ, φ)                   → (D_y,)
        visits = policy(forecast, params, policy_settings)
        # user · y_t                                        → (D_y,)
        observations = go_and_measure(visits)
        # user · score first: ℓ_t = log 𝒩(y_t; H_a μ, Σ_y)  → ()
        evidence = log_evidence(forecast, visits, observations)
        record.append((visits, observations, evidence))
        # user · LOOP 1: μ ← μ + G r                        → (D_x,), (D_x, D_x)
        belief = analyse(forecast, visits, observations)
    # user · LOOP 2: θ ← argmax_θ log p(y_1:T; θ) + log p(θ)
    params = fit_system(record)
    # user · LOOP 4: φ ← the settings that did best on visits kept aside
    policy_settings = improve_policy(policy_settings, held_out)
```

(bg-self-improving-filter-ours)=
## Back to GeoKnowledge, GeoBench and GeoStack

The same four loops, with a method in place of an eddy. This mapping is a suggestion, not something the three projects have agreed to.

:::{table} The filter's loops, read as the method loop (suggested).
:label: tbl-bg-self-improving-filter-ours
| In the ocean | In the three projects | What it would take |
| --- | --- | --- |
| **Truth** | which method really works, and where | never seen whole |
| **An observation** | one GeoBench run | works today |
| **1 · Belief** | what GeoKnowledge says a method is good for | write down every win and loss |
| **2 · System** | how much we trust each kind of evidence, and our own guesses | score the predictions made before each run |
| **3 · Policy** | which gap, method or exam comes next | pick the run that would change a decision |
| **4 · Policy's rule** | the protocol itself | a repeated surprise proposes a rule, a person decides |
| **Examiner outside** | real data, locked records, a person's yes | keep some records nobody has tuned on |
:::

It also sharpens the three levels on [How the loop improves itself](#method-loop-improves). "A better start" is loop 1, so it levels off, and with a wrong rule it can do harm. "A better way of working" is really three loops, 2, 3 and 4, and we would build them in that order. **Scoring the guesses comes before letting the record pick the next test**, because in the experiment a policy steering by an untested belief bought very little.

Loop 3 and the noise half of loop 2 are entries of the knowledge base, and GeoBench has run both on real sea level across the Gulf Stream: [learning the noise from the misfits](https://github.com/jejjohnson/geoknowledge/blob/main/pages/strategies/noise_from_misfits.md) and [choosing the visits that shrink the error](https://github.com/jejjohnson/geoknowledge/blob/main/pages/strategies/visits_that_shrink_the_error.md).

(bg-self-improving-filter-check)=
## Check yourself

:::{dropdown} You double the number of cycles but change nothing else. Does the error keep falling?
No. Loop 1 settles once the observations remove as much uncertainty per cycle as the model noise adds. More cycles do give loop 2 more data to learn from, if it is switched on.
:::

:::{dropdown} Your filter's reported error has dropped for five generations in a row. Is it improving?
You can't tell from that. The left panel above did the same. Look at how well it forecast data it hadn't used yet.
:::

:::{dropdown} You can afford one of two things this month: a smarter tasking policy, or a better estimate of the model error. Which first?
In this ocean each saves only about 0.1 cm on its own, so this month it is a tie. The gain comes from having both. We would start with the model error, because the policy steers by it: on the wrong one it did little better than a rota.
:::

:::{dropdown} What would make $\rho$ larger than 1?
Each gain would have to make the next one bigger, and the floor would have to keep moving. For a filter, that means its better maps would have to win it more ships, faster than the easy gains run out.
:::

(bg-self-improving-filter-limits)=
## What this does not show

The ocean is simulated and small: a ring of 24 boxes, linear and Gaussian, with the damping, the observation error and the spatial pattern of the noise in the last experiment given to the filter. The drift is chosen between two candidates, 0 and 1 box per cycle. The sizes of the effects belong to this setup. The noise is fitted with a smooth prior by maximising the evidence every 20 cycles. The planner and the learned policy were not run.

Every number comes from [`self_improving_filter.py`](https://github.com/jejjohnson/geoknowledge/blob/main/notebooks/background/self_improving_filter.py), which writes the file the figures are drawn from. Three of the sources, {cite:t}`desroziers2005diagnosis`, {cite:t}`klenske2016dual` and {cite:t}`good1966ultraintelligent`, are cited from general knowledge and were not reread for this page.
