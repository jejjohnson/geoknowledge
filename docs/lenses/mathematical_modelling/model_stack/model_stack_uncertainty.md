---
title: "The uncertainty"
subtitle: "GeoStack · lens 3 · the model stack"
short_title: "Uncertainty"
description: "The fourth rung of Gupta's hypothesis ladder: what we admit we do not know; where the spread goes, what shape it has, then their cross product, then sea-surface height and a methane plume, there and back."
label: "model-stack-uncertainty"
date: "2026-12-22"
---

+++ {"part": "abstract"}

The uncertainty is the last rung of [Gupta's hypothesis ladder](#model-stack-theory-first), $H_\text{UN}$: the distributions that say how wrong the three rungs above may be. This page asks two questions on their own: where the spread goes (and what the model does to it on the way), and what shape it has. Then it crosses them, tests the choices on a toy atmosphere, first in a forecast and then in a filter, and takes sea-surface height and a methane plume through the rung and back.

+++

(model-stack-uncertainty-where-it-sits)=
## Where this rung starts

**A model is never right, and this rung says by how much.** On the [process-law page](#model-stack-process-law) we fitted closures to a toy atmosphere, and the dots had [a spread that no curve could follow](#fig-model-stack-process-law-closures). A deterministic model pretends that this spread is zero. Here we write it down.

A model with this rung no longer returns one number. It is a recipe for drawing an observation, and the recipe has four draws:

*The four lines of this rung*

$$
\begin{aligned} (\gvect{\theta}, \vect{w}) &\sim p(\gvect{\theta}, \vect{w}) && \text{the parameters} \\ \vect{x}_0 &\sim p(\vect{x}_0) && \text{the start} \\ \vect{x}_t &\sim p(\vect{x}_t \mid \vect{x}_{\lt t}, \vect{u}, \gvect{\theta}, \vect{w}) && \text{the step} \\ \vect{y}_t &\sim p(\vect{y}_t \mid \vect{x}_t, \gvect{\theta}) && \text{the observation} \end{aligned}
$$ (eq-model-stack-uncertainty-recipe)

Here $\gvect{\theta}$ are the parameters of the model and $\vect{w}$ those of the forcing $\vect{u}$, $\vect{x}_t \in \mathbb{R}^{D_x}$ is the state at time $t$ (with $\vect{x}_{\lt t}$ the past ones), and $\vect{y}_t \in \mathbb{R}^{D_y}$ the observations, say the sea-surface height (SSH) under an altimeter. Each $p$ can have any shape: one peak or two, a long tail, a hard edge at zero, or all its mass on one value, which is what a deterministic model chooses. Run the recipe many times and we get a whole distribution of what the altimeter could see. That is the promise of the model, and the real observation should look like one more draw from it.

We only ever see the errors together. In the simplest case they are small and add up. For one observation $y$, with $h(\hat{\vect{x}})$ what a single best run $\hat{\vect{x}}$ predicts through the observation operator $h$, we can write:

*One misfit, and the four places we can put it*

$$
\begin{aligned} d &= y - h(\hat{\vect{x}}) && \text{the misfit} \\ &\approx \delta_\text{obs} && \text{the observation} \\ &+ \delta_\theta && \text{the parameters} \\ &+ \delta_0 && \text{the start} \\ &+ \delta_\eta && \text{the step} \end{aligned}
$$ (eq-model-stack-uncertainty-misfit)

Each $\delta$ is the effect of one error on this observation, in the units of $y$, and has a distribution of its own. These are four places in the model and not a list of causes. The literature has many more names (epistemic, aleatoric, model inadequacy), and we [place them below](#model-stack-uncertainty-the-names-in-the-literature). We measure $d$ and never the four parts, so the four distributions decide who takes the blame.

Nothing so far is Gaussian, and most of the page does not need it to be. [A table below](#model-stack-uncertainty-when-does-the-gaussian-enter) says what each tool assumes.

:::::::{figure}
:label: fig-model-stack-uncertainty-questions
:class: gs-figure
:no-subfigures:

::::::{grid} 1
:::::{div}
:class: gs-flow gs-flow-levels gs-mm-ladder

:::{div}
:class: gs-flow-title
Where the spread goes · then what shape it has
:::

::::{div}
:class: gs-mm-rungs

:::{div}
:class: gs-step gs-step-physics
<span class="gs-name">The observation</span>{span .gs-tags .gs-lvl}`$p(\vect{y}_t \mid \vect{x}_t, \gvect{\theta})$`<span class="gs-q">the instrument, and what the grid cannot hold</span><span class="gs-q">the error is there at once, and does not travel</span>
:::

:::{div}
:class: gs-arrow
<span class="gs-arrow-label">the model admits more</span>
:::

:::{div}
:class: gs-step gs-step-physics
<span class="gs-name">The parameters</span>{span .gs-tags .gs-lvl}`$p(\gvect{\theta}, \vect{w})$`<span class="gs-q">numbers we do not know</span><span class="gs-q">the error has the same sign every time</span>
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-step gs-step-physics
<span class="gs-name">The start</span>{span .gs-tags .gs-lvl}`$p(\vect{x}_0)$`<span class="gs-q">where the run begins</span><span class="gs-q">the error is carried by the flow</span>
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-step gs-step-physics
<span class="gs-name">The step</span>{span .gs-tags .gs-lvl}`$p(\vect{x}_t \mid \vect{x}_{\lt t}, \vect{u}, \gvect{\theta}, \vect{w})$`<span class="gs-q">what the model misses each time it moves</span><span class="gs-q">the error piles up with time</span>
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-step gs-step-fit gs-step-dashed
<span class="gs-name">What shape the spread has</span>{span .gs-tags .gs-lvl}`$p(\cdot)$`<span class="gs-q">one width, a width that follows, errors that go together, a tail or a bound</span><span class="gs-q">claim only the shape we know</span>
:::

<span class="gs-mm-loop"><span class="gs-mm-loop-lab">compare the misfits with the spread we promised</span></span>
::::
:::::
::::::

The uncertainty rung, drawn conceptually: four places to put a spread, and the shape it is given. A misfit is read against the distribution that the model promised. The [same rung with the stack's libraries](#model-stack-uncertainty-the-ladder-in-the-stack) is further down.
:::::::

(model-stack-uncertainty-where-the-spread-goes)=
## Where the spread goes

(model-stack-uncertainty-the-likelihood-belongs-to-the-model-too)=
### The observation

An observation is wrong for two reasons. The instrument has noise, which is in its handbook. The model also cannot represent everything the instrument sees: an altimeter passes over an eddy of 30 km that a 1/4° grid does not hold. This second part is the representativeness error [@janjic2018]. It belongs to our grid and not to the satellite, so it changes when we change the grid.

It is over-constrained when we only read the handbook, and the model is then pulled towards eddies it cannot carry. It is under-constrained when the error is made so large that the data no longer matter.

(model-stack-uncertainty-integrate-heterogeneity-as-a-distribution)=
### The parameters

A drag or an emission rate is one number that we do not know, so it gets a prior $p(\gvect{\theta}, \vect{w})$. Its error does not change during the run, which makes it look like a bias: every eddy a bit too weak, every plume a bit too wide.

The same idea works inside one element. A cell with a rough and a smooth half has two drags, and we can [average the closure over a distribution of drags](#model-stack-architecture) instead of picking one.

It is over-constrained when a number from a table is taken as exact. It is under-constrained when two parameters do the same thing to the data (the rate $Q$ of a plume and the wind $U$, which only appear as $Q / U$) and both are left wide.

(model-stack-uncertainty-the-start)=
### The start

The run begins from a state that nobody measured in full. For a map of SSH it is yesterday's map, good under the tracks and poor between them. The flow then carries this error along.

It is over-constrained when the start is a point, and under-constrained when it allows states the ocean never visits, such as eddies one cell wide.

(model-stack-uncertainty-the-step)=
### The step

The last place is the model itself. Each step adds what the closure missed, and the transition $p(\vect{x}_t \mid \vect{x}_{\lt t}, \vect{u}, \gvect{\theta}, \vect{w})$ says how much that can be. In data assimilation a model with no error here is called strong constraint, and one with an error is called weak constraint.

It is over-constrained when the model is taken as perfect. It is under-constrained when the step is allowed to be so wrong that it goes through every observation, and the physics no longer decides anything.

(model-stack-uncertainty-the-names-in-the-literature)=
### Epistemic, aleatoric and the other names

There are many more sources of error than four. {cite:t}`kennedy2001` list six for a computer model, and data assimilation and climate science have their own. What this rung asks of each one is which line it is written on:

| In the literature | An example | The line it goes on | Can we learn it away? |
|---|---|---|---|
| observation error | altimeter noise | the observation | no, only average it |
| representativeness error | eddies smaller than the grid | the observation | with a finer grid |
| parameter uncertainty | the drag | the parameters | with more data |
| parametric variability, forcing error | the wind of the day | the parameters, one value per scene | with a better wind |
| initial-condition error | yesterday's map | the start | with more tracks |
| model inadequacy, structural error | a missing layer, a wrong closure | the step (or the observation, if the model is steady) | with a better model |
| residual or internal variability | the weather inside a climate | the step | no |
| code uncertainty, numerical error | an emulator, a coarse time step | the step | with more runs, smaller steps |
| the choice of model | two closures that both fit | none of the four | with data that separate them |
| the scenario | future emissions | none of the four, it is another forcing $\vect{u}$ | no |
| approximate inference | 40 members instead of 4000 | none of the four, it belongs to the [inference stack](#inference-stack-approximation) | with more computing |

**Epistemic and aleatoric are the last column.** They do not say where an error enters. They say whether we could reduce it by learning more (epistemic) or not (aleatoric), so they cut across the four lines. In general, what we believe about a new observation $y$ is an average over all that we do not know. Let $\mathcal{D}$ be the data, $H$ one candidate model, and $\gvect{\theta}$ here everything inside it that the data can teach us:

*What we believe about a new observation*

$$
\begin{aligned} p(y \mid \mathcal{D}) = \int \int & p(y \mid \gvect{\theta}, H) && \text{aleatoric: left when all is known} \\ \times & p(\gvect{\theta} \mid H, \mathcal{D}) && \text{epistemic: inside one model} \\ \times & p(H \mid \mathcal{D}) \mathrm{d}\gvect{\theta} \mathrm{d}H && \text{epistemic: between models} \end{aligned}
$$ (eq-model-stack-uncertainty-predictive)

This holds for any distributions. If the variances are finite, the three factors give three terms that add, again without a Gaussian:

*The law of total variance, used twice*

$$
\begin{aligned} \mathbb{V}[y \mid \mathcal{D}] &= \mathbb{E}_{H, \gvect{\theta}}[\mathbb{V}[y \mid \gvect{\theta}, H]] && \text{aleatoric} \\ &+ \mathbb{E}_H[\mathbb{V}_{\gvect{\theta}}[\mathbb{E}[y \mid \gvect{\theta}, H]]] && \text{epistemic: inside one model} \\ &+ \mathbb{V}_H[\mathbb{E}[y \mid H]] && \text{epistemic: between models} \end{aligned}
$$ (eq-model-stack-uncertainty-total)

with the outer means and variances taken over what we believe after seeing $\mathcal{D}$. The third line is the one to be careful with. The four lines of this page live inside one $H$, so none of them can hold it, and a single model reports it as zero. We need a second model to see it, which is what [Gupta's outer loop](#outer-loop) is for.

**The label also depends on the model.** On the process-law page, a closure that reads one cell [misses 39% of the target's spread](#model-stack-process-law-the-front-what-each-dial-bought) however many pairs we give it, so for that closure the miss is aleatoric. Let it read the neighbours and the past and the miss drops to 26%. The difference was epistemic, and the first model had no way of knowing. {cite:t}`derkiureghian2009` make this point: the split is a choice of the modeller, and it matters because an epistemic error is shared. All the samples it touches are wrong together, as with the wind in the [methane example](#model-stack-uncertainty-example-the-emission-rate-of-a-methane-plume) below.

(model-stack-uncertainty-propagation)=
### How an error travels

An error is made in one place and seen in another. An eddy is misplaced in today's map, and the altimeter finds out ten days later, when the eddy has drifted 40 km west. In between, the model carried the error, and it changed on the way. For a step that reads only the last state, the whole distribution moves like this:

*A distribution is carried, and then seen*

$$
\begin{aligned} p(\vect{x}_{t+1}) &= \int p(\vect{x}_{t+1} \mid \vect{x}_t) p(\vect{x}_t) \mathrm{d}\vect{x}_t && \text{carried, and spread by the step} \\ p(\vect{y}_t) &= \int p(\vect{y}_t \mid \vect{x}_t) p(\vect{x}_t) \mathrm{d}\vect{x}_t && \text{seen, and spread by the observation} \end{aligned}
$$ (eq-model-stack-uncertainty-pushforward)

A parameter fits in too, as a part of the state that never moves, and so does an error of the step that remembers. The shape changes on the way. An eddy that drifts towards an island passes it on one side or on the other, so a start with one peak becomes a map with two, and the average of the two is an eddy on the island, which nobody will ever see.

When the errors are small and one peak is enough, we can follow only a mean and a covariance. Let $\mat{F}_t \in \mathbb{R}^{D_x \times D_x}$ be the Jacobian of one step, $\mat{H} \in \mathbb{R}^{D_y \times D_x}$ that of the observation operator, and $\gmat{\Sigma}_t \in \mathbb{R}^{D_x \times D_x}$ the covariance of the state's error:

*The same for small errors, with covariances only*

$$
\begin{aligned} \gmat{\Sigma}_{t+1} &= \mat{F}_t \gmat{\Sigma}_t \mat{F}_t^\top && \text{carried by the model} \\ &+ \gmat{\Sigma}_\eta && \text{added by the step} \\ \mathbb{V}[\vect{d}_t] &= \mat{H} \gmat{\Sigma}_t \mat{H}^\top && \text{seen through } h \\ &+ \gmat{\Sigma}_\varepsilon && \text{added by the observation} \end{aligned}
$$ (eq-model-stack-uncertainty-propagation)

with $\gmat{\Sigma}_\eta$ and $\gmat{\Sigma}_\varepsilon$ the covariances of the step's and the observation's errors, and $\vect{d}_t \in \mathbb{R}^{D_y}$ the misfits. This assumes finite variances and small, independent errors, and says nothing about their shape. In both forms, this rung sets the distributions where the errors are born, and the three rungs above decide what becomes of them, because the thing that carries them is their model.

**A model stretches some errors and forgets others.** The toy atmosphere of the process-law page has eight slow variables, so an error at the start can point in eight directions:

:::{figure}
:label: fig-model-stack-uncertainty-growth
:no-subfigures:

```{image} ../../../images/lens_model_stack/uncertainty_growth-light.svg
:class: gs-only-light
:alt: The factor by which an error at the start has grown, against time, on a logarithmic axis, for the eight directions of the toy atmosphere. Three directions grow: after half a time unit by 7, 3 and 1.3, and after one unit by 22, 4 and 1.3. Five shrink, the last to less than a hundredth.
```

```{image} ../../../images/lens_model_stack/uncertainty_growth-dark.svg
:class: gs-only-dark
:alt: The factor by which an error at the start has grown, against time, on a logarithmic axis, for the eight directions of the toy atmosphere. Three directions grow: after half a time unit by 7, 3 and 1.3, and after one unit by 22, 4 and 1.3. Five shrink, the last to less than a hundredth.
```

How much an error at the start has grown, in the eight directions of the toy atmosphere (the singular values of its Jacobian from time zero). Medians over 300 starts. Computed, with the cubic closure and an exact step.
:::

After half a time unit one direction has grown 7 times, and the last has shrunk to a hundredth. This is why a few directions carry most of the forecast error, and why an ensemble with far fewer members than unknowns can work at all. It is also why a start error that looks harmless is not: one of 2% of the climate's spread becomes 22% after one unit.

**The linear formula has a limit.** It predicts a growth of 13.7 times after one unit. An ensemble of the full model agrees when the start error is very small (13.5), gives 11.2 for our 2%, and only 5.6 for an error of 10%, since an error cannot grow larger than the climate. How to carry a distribution when the formula fails is a question of method, and it is on the [solve page of the inference stack](#inference-stack-solve-carrying-a-spread).

**A steady plume carries errors too**, in one step from the input to the rate. The image fixes $Q / U$, so an error of 30% in the wind is an error of 30% in the rate. The width of the template only passes on half: from [its formula](#eq-model-stack-architecture-class-switch), a width that is wrong by a few percent moves the rate by half as many. So the wind deserves the effort before the width does.

(model-stack-uncertainty-who-pays)=
### Who pays for a misfit

Suppose the four errors are independent, each with its own density $p_i$ at the observation, after it has [travelled there](#model-stack-uncertainty-propagation). We see their sum $d$. What we should believe about the four parts is every split of the bill that adds up to $d$, weighted by how plausible each part is:

*The bill is split by what each error finds plausible*

$$
p(\delta_\text{obs}, \delta_\theta, \delta_0, \delta_\eta \mid d) \propto \prod_i p_i(\delta_i) \text{ over all splits with } \sum_i \delta_i = d
$$ (eq-model-stack-uncertainty-split)

A line that puts all its mass on zero never pays, and its share goes to the others. For the rest, the shape matters as much as the width. Take two accounts, the observation with a variance of 16 $\mathrm{cm^2}$ and everything in the model with 24, and change only the shapes:

:::{figure}
:label: fig-model-stack-uncertainty-tails
:no-subfigures:

```{image} ../../../images/lens_model_stack/uncertainty_tails-light.svg
:class: gs-only-light
:alt: The part of a miss that is charged to the observation, against the size of the miss, for three pairs of distributions with the same variances. When both are Gaussian it is 40 percent for every miss. When the observation has a heavy tail it rises from 25 percent to more than 90. When the model has the heavy tail it falls from 60 percent to less than 5.
```

```{image} ../../../images/lens_model_stack/uncertainty_tails-dark.svg
:class: gs-only-dark
:alt: The part of a miss that is charged to the observation, against the size of the miss, for three pairs of distributions with the same variances. When both are Gaussian it is 40 percent for every miss. When the observation has a heavy tail it rises from 25 percent to more than 90. When the model has the heavy tail it falls from 60 percent to less than 5.
```

The part of a miss charged to the observation, for three pairs of shapes. The variances are the same in all three (16 and 24 $\mathrm{cm^2}$). The heavy tail is a Student-t with three degrees of freedom. Computed from {eq}`eq-model-stack-uncertainty-split`.
:::

A miss of 30 cm is a bad datum if the observation has the long tail, which pays 88% of it, and a missed eddy if the model has it (the observation pays 8%). With two Gaussians the observation pays 40% of every miss, however absurd. So a Gaussian is a strong claim here: it says that a large error is a small one, only larger.

**The Gaussian case** is the one that everybody uses, because the split becomes a formula. With variances $\sigma_i^2$, each line pays in proportion:

*For Gaussian errors, the shares are the variances*

$$
\mathbb{E}[\delta_i \mid d] = \frac{\sigma_i^2}{\sigma_\text{obs}^2 + \sigma_\theta^2 + \sigma_0^2 + \sigma_\eta^2} d
$$ (eq-model-stack-uncertainty-shares)

For errors that are not Gaussian this is still the best guess that is linear in $d$, but a better one that is not linear may exist.

:::{figure}
:label: fig-model-stack-blame-budget
:no-subfigures:

```{image} ../../../images/lens_model_stack/uncertainty_shares-light.svg
:class: gs-only-light
:alt: Who pays for one miss of 8 cm, as stacked bars. When the step is exact, the start pays 5.5 cm and the observation 2.5. When the step may err, the start pays 1.8, the step 3.0 and the observation 3.2. With an uncertain parameter as well, the start pays 1.5, the parameters 1.3, the step 2.5 and the observation 2.7.
```

```{image} ../../../images/lens_model_stack/uncertainty_shares-dark.svg
:class: gs-only-dark
:alt: Who pays for one miss of 8 cm, as stacked bars. When the step is exact, the start pays 5.5 cm and the observation 2.5. When the step may err, the start pays 1.8, the step 3.0 and the observation 3.2. With an uncertain parameter as well, the start pays 1.5, the parameters 1.3, the step 2.5 and the observation 2.7.
```

A miss of 8 cm in SSH, five days after the last pass, split by three models with Gaussian errors. Computed from {eq}`eq-model-stack-uncertainty-shares`. The start has a variance of 9 $\mathrm{cm^2}$ in all three. The first model gives the observation 4 (the instrument) and the step none. The second gives them 16 (with the unresolved eddies) and 15, and the third adds 8 for a parameter. The variances are those of the [SSH example](#model-stack-uncertainty-example-sea-surface-height), except the 8, which is made up.
:::

Look at the first row. The model says it is exact, so an error that came from the physics is charged to the start, and the map is moved by 5.5 cm to excuse it. When the step may err as well, and the unresolved eddies are counted in the observation, the start pays 1.8.

One misfit cannot tell us who was really at fault, whatever the shapes. The split only returns the distributions that we wrote down. For that we need many misfits, and the different ways in which the four errors behave (how they change with time, with distance, and from one instrument to the next). This is how both examples below are solved.

(model-stack-uncertainty-what-shape-it-has)=
## What shape it has

Now we fix the place and ask what the distribution looks like. There are four stops, and each one claims to know more about the error.

**One width.** Every error comes from the same distribution, independently of the others, and one number says how wide it is. The shape is still open.

**A width that follows something.** The width changes with a quantity we know: larger over a dark surface, larger far from the last pass, larger where the closure is active. It is over-constrained when a hard pixel counts as much as an easy one, and under-constrained when every datum gets its own width and nothing to estimate it from.

**Errors that go together.** Two errors that share a cause are not two pieces of information. An orbit error moves a whole track up. In general this needs the joint distribution of all $D$ errors. The usual summary is a covariance $\gmat{\Sigma} \in \mathbb{R}^{D \times D}$, which only knows about pairs, and even that is too much to estimate freely: for a map of 14,400 cells it has about 104 million numbers. A kernel describes it with two, a variance and a length scale.

**A tail or a bound.** A Student-t allows a few very large errors, so that a cloud edge does not drag the fit. A lognormal keeps an emission rate positive. For example, a rate of 100 $\mathrm{kg\ h^{-1}}$ with a Gaussian error of 70 puts 8% of its probability on a leak that absorbs methane. At the far end the shape is learned, as with a prior on maps trained on model runs.

(model-stack-uncertainty-noise-and-damping-come-in-pairs)=
### The shape in time

The third stop is easy to forget when the errors go together in *time*. We can measure this in the toy atmosphere, eight slow variables coupled to many fast ones [@lorenz1996], where we know at every instant what the closure missed. The cubic closure misses the target by an amount that we call $\eta$. It has a standard deviation of 1.85 and forgets itself in about 0.055 time units, which is 11 steps of the coarse model. The simplest process with a size and a memory is the Ornstein–Uhlenbeck one:

*An error with a size and a memory*

$$
\begin{aligned} \mathrm{d}\eta &= -\frac{\eta}{\tau} \mathrm{d}t && \text{damping: it forgets} \\ &+ \sqrt{\frac{2 \sigma_\eta^2}{\tau}} \mathrm{d}W && \text{noise: it is renewed} \end{aligned}
$$ (eq-model-stack-uncertainty-ou)

with $\tau$ the memory, $\sigma_\eta$ here the standard deviation of $\eta$ and $W$ a Wiener process. (This makes $\eta$ Gaussian, which the toy's miss is only roughly. What follows uses its size and its memory, and holds for any shape with both.) The two lines come as a pair. The noise has to balance the damping, or the variance drifts away from $\sigma_\eta^2$. When the [hidden scales](#model-stack-architecture-how-long-is-the-memory) are in equilibrium this is a law of physics, the fluctuation–dissipation relation, and the size of one fixes the other.

The usual shortcut is to draw fresh noise of the right size at every step. This looks harmless. However, the state adds these errors up, and what matters is the variance of the sum after a time $t$ much longer than $\tau$:

*What the state feels after a time t*

$$
\begin{aligned} \mathbb{V}\left[ \int_0^t \eta \mathrm{d}t' \right] &\approx 2 \sigma_\eta^2 \tau t && \text{with memory} \\ \mathbb{V}\left[ \sum_n \eta_n \Delta t \right] &= \sigma_\eta^2 t \Delta t && \text{fresh at every step } \Delta t \end{aligned}
$$ (eq-model-stack-uncertainty-integrated)

The first line is [Taylor's plume](#eq-model-stack-process-law-taylor) again, with an error in place of the velocity. With $\tau = 11 \Delta t$ the fresh noise is 22 times too small in variance, because neighbouring kicks cancel. Halving the time step would halve it again, and a property of the atmosphere should not depend on our time step.

:::{figure}
:label: fig-model-stack-uncertainty-memory
:no-subfigures:

```{image} ../../../images/lens_model_stack/uncertainty_memory-light.svg
:class: gs-only-light
:alt: The spread of an ensemble over its error, against lead time, for four ensembles of the toy atmosphere. With noise of the right size and memory the ratio stays near one. With the same size and no memory, or with a spread at the start only, it falls to about a half. With a closure per member it starts below one and ends above it.
```

```{image} ../../../images/lens_model_stack/uncertainty_memory-dark.svg
:class: gs-only-dark
:alt: The spread of an ensemble over its error, against lead time, for four ensembles of the toy atmosphere. With noise of the right size and memory the ratio stays near one. With the same size and no memory, or with a spread at the start only, it falls to about a half. With a closure per member it starts below one and ends above it.
```

The spread of an ensemble over its error, against lead time. All four start from the same uncertain state. Two of them also add noise to the step, with the size we measured. Computed, on synthetic data (300 forecasts of 40 members).
:::

Fresh noise is hardly better than no noise. Both ensembles claim about half of the error they make. With the memory, which is how {cite:t}`wilks2005` closed this toy, the spread and the error agree to within 11% at all times. One more ensemble puts the spread in the parameters instead: each member keeps a closure of its own, fitted on 30 pairs. It is too narrow at first, when the misses that change from day to day matter the most, and too wide later, because a wrong closure is wrong in the same direction all the time. (How wide depends on the 30 pairs. Another draw reached twice the error.)

(model-stack-uncertainty-when-does-the-gaussian-enter)=
### When does the Gaussian enter?

Later than one might think. Each tool on this page needs a little more than the one before it:

| The tool | What it assumes about the errors |
|---|---|
| the four lines, [the predictive distribution](#eq-model-stack-uncertainty-predictive), [propagation](#eq-model-stack-uncertainty-pushforward), [the score](#eq-model-stack-uncertainty-score) | nothing, only probabilities |
| [checking the promise](#model-stack-uncertainty-the-whole-rung), by where each observation falls in it | a smooth distribution, or one more random draw where there are jumps |
| [splitting a variance](#eq-model-stack-uncertainty-total) | finite variances |
| [carrying a covariance](#eq-model-stack-uncertainty-propagation), adding variances in a misfit | finite variances, small errors, no correlation between the lines |
| a weight for each datum, as in a Kalman filter | the same, and it is the best *linear* answer |
| that weight as the whole answer, with an exact posterior | Gaussian errors and a linear model |
| a squared distance as minus the log, as in [4D-Var](#model-stack-uncertainty-example-4d-var) | Gaussian errors |

So a mean and a covariance are a summary, and a Gaussian is the claim that there is nothing else to know. The claim is cheap and it is often good enough. It fails for a rate that cannot be negative, a cloud edge, or an eddy that may pass on either side of an island.

(model-stack-uncertainty-the-cross-product)=
## The cross product

**Each cell is one hypothesis: where the error is made, and how much we claim to know about its shape.**

:::{figure}
:label: fig-model-stack-uncertainty-grid
:no-subfigures:

```{image} ../../../images/lens_model_stack/uncertainty_grid-light.svg
:class: gs-only-light
:alt: Where the spread goes against what shape it has. Down, the observation, the parameters, the start, the step. Across, one width, a width that follows something, errors that go together, a tail or a bound. The observation: one variance per satellite; a variance per pixel; an orbit error on a track; a Student-t for artefacts. The parameters: a Gaussian on the drag; a width per stability class; a drag field, smooth in space; a lognormal for the rates. The start: one variance for the map; larger far from a pass; eddies as wide as eddies are; a learned prior. The step: fresh noise at each step; noise that grows with the state; noise that remembers; a random closure curve.
```

```{image} ../../../images/lens_model_stack/uncertainty_grid-dark.svg
:class: gs-only-dark
:alt: Where the spread goes against what shape it has. Down, the observation, the parameters, the start, the step. Across, one width, a width that follows something, errors that go together, a tail or a bound. The observation: one variance per satellite; a variance per pixel; an orbit error on a track; a Student-t for artefacts. The parameters: a Gaussian on the drag; a width per stability class; a drag field, smooth in space; a lognormal for the rates. The start: one variance for the map; larger far from a pass; eddies as wide as eddies are; a learned prior. The step: fresh noise at each step; noise that grows with the state; noise that remembers; a random closure curve.
```

Where the spread goes (down) against what shape it has (across), drawn generically. A model picks a cell in each row it opens, and can combine shapes. The orange cells have a counterpart in the [toy runs](#model-stack-uncertainty-the-front-calibration-against-cost) below.
:::

**One rule fills the grid: put the spread where the error is made, and claim only the shape you know.** A spread in the wrong place corrects the wrong thing, even when its size is right. A spread with the wrong shape counts the same evidence twice, or not at all.

(model-stack-uncertainty-the-front-calibration-against-cost)=
### What each choice bought

A forecast that comes with a spread is judged on two things. The truth should fall inside the spread as often as it claims (calibration), and the spread should be narrow (sharpness). The continuous ranked probability score (CRPS) rewards both [@gneiting2007], and lower is better. We start 300 forecasts from a state known to about 2% of the climate's spread, with 40 members each, and score them after half a time unit (two or three days, by Lorenz's scaling):

| The spread sits in | Shape | Spread over error | Inside the 90% band | CRPS |
|---|---|---|---|---|
| the start | one width | 0.44 | 47% | 8.7 |
| the parameters | a closure per member | 0.87 | 81% | 7.7 |
| the start and the step | fresh at each step | 0.50 | 56% | 8.5 |
| the start and the step | with memory | **1.08** | **92%** | **7.7** |
| the start and the step | memory, and a size that follows the state | 1.06 | 91% | 7.7 |

The CRPS is in percent of the climate's spread. The band runs from the second lowest member to the second highest, so a perfect ensemble would have the truth inside it 90% of the time. The parameters' row also has the spread at the start.

The error of the mean is 15% in every row. None of these choices made the forecast better, they only made it honest. The last row is also useful. The misses do grow with the state (from 1.6 at rest to 2.3 at $X_k = 15$, for a slow variable $X_k$), so the claim is true, and it bought nothing. We would leave it out. If the start is five times worse, the spread at the start alone is enough (a ratio of 0.97), because the step's error is small beside it.

(model-stack-uncertainty-inside-a-filter)=
### Inside a filter

In a forecast, a wrong spread is only a wrong claim. In data assimilation it does damage, because the spread decides how much we listen to the data. We observe the eight slow variables every 0.1 time units with noise of 10% of the climate's spread, and correct the model with an ensemble Kalman filter (whose update only uses means and covariances). Then we ask four things: how large the misfits are against what the filter promised, whether one misfit predicts the next, how wrong the corrected state is, and how wrong it thinks it is. The last two are in units of the instrument's error.

| The filter believes | Misfit over promise | Correlation with the next misfit | Error of the state | Claimed error |
|---|---|---|---|---|
| the step is exact | 3.99 | 0.59 | 3.73 | 0.25 |
| the step is exact, and the instrument's variance is 7 times larger | **1.01** | 0.53 | 2.33 | 0.71 |
| the step errs, fresh each time | 1.33 | 0.27 | 0.79 | 0.33 |
| the step errs, with memory | **1.01** | **0.00** | **0.53** | 0.50 |

The first filter trusts its model, stops listening and drifts away. Its state is almost four times worse than the raw observations, and it claims to be four times better.

The second row is the one to remember. We raised the instrument's variance until the misfits had the size we promised. By that test the filter is now perfect, with the same 1.01 as the last row, and its state is still more than twice as bad as the instrument alone. The total is right and the wrong account is paying: the filter was told to distrust the only thing that was correct. What gives it away is the third column. When every account is right, a misfit carries no news about the next one, and here they are correlated at 0.53. (The first two rows move with the draw, between 3.3 and 4.5 and between 2.1 and 2.7 for the error in three trials. The other two do not.)

(model-stack-uncertainty-the-maximum-entropy-rule)=
### Claim only what you know

How much shape should we claim? {cite:t}`jaynes1957` gives the rule that Gupta uses for this ladder [@gupta2017horton]: among all the distributions that agree with what we know, take the one that assumes the least.

*The maximum-entropy rule*

$$
p^\star = \underset{p}{\mathrm{argmax}} \mathbb{H}[p] \text{ subject to } \mathbb{E}_p[c_k] = \bar{c}_k, \text{ } k = 1, \dots, N_k
$$ (eq-model-stack-uncertainty-maxent)

Here $\mathbb{H}[p]$ is the entropy, and the $c_k$ are the $N_k$ things we know, with values $\bar{c}_k$. It turns facts into shapes:

| What we know | The shape it gives |
|---|---|
| two bounds | a uniform |
| a mean, and that it is positive | an exponential |
| a mean and a variance | a Gaussian |
| a mean and a variance of the logarithm | a lognormal |
| a variance, and the correlation at one lag | the Ornstein–Uhlenbeck process, sampled at that lag |

So a Gaussian is not a default. It is what we get when a mean and a variance are all we have. The rule also works on a whole closure: Gupta replaces a fixed flux curve by [random curves that obey the bounds](#fig-model-stack-flux-three-ways), which {cite:t}`gharari2021` call minimally restrictive process laws. The bounds are $H_\text{PP}$, and the distribution over the curves is this rung.

**A learned spread** sits at the other end. A prior trained on model runs (`BilinAEPrior2D`) knows what an ocean looks like, and a network can predict one variance per pixel. Both have to be scored on calibration, since a network that fits well can be badly wrong about how well it fits.

(model-stack-uncertainty-the-whole-rung)=
## The whole rung

In the [model anatomy](#model-stack-data-first-the-general-form-the-model-anatomy) this rung owns the four lines that are distributions:

*The model anatomy: what this rung fixes*

$$
\begin{aligned} \partial_t \vect{x} &= f(\vect{x}) && \text{drift: resolved dynamics} \\ &+ p(\vect{x}, \vect{x}_{\lt t}, \vect{u}; \gvect{\theta}) && \text{drift: closure} \\ &+ S(\vect{x}, \vect{u}; \vect{w}) && \text{drift: sources} \\ &+ \int_0^t K(\vect{x}(t - \tau), \tau) \mathrm{d}\tau && \text{drift: memory} \\ \vect{x}_t &\sim \underbrace{p(\vect{x}_t \mid \vect{x}_{\lt t}, \vect{u}, \gvect{\theta}, \vect{w})}_{\text{the step}} && \text{transition} \\ c_\text{eq}(\vect{x}) &= \vect{0} && \text{constraints} \\ c_\text{ineq}(\vect{x}) &\le \vect{0} && \text{inequalities} \\ B(\vect{x}) &= b(\vect{u}) \text{ on } \partial \Omega && \text{boundaries} \\ \vect{x}_0 &\sim \underbrace{p(\vect{x}_0)}_{\text{the start}} && \text{initial state} \\ \vect{y}_t &\sim \underbrace{p(\vect{y}_t \mid \vect{x}_t, \gvect{\theta})}_{\text{the observation}} && \text{observation} \\ (\gvect{\theta}, \vect{w}) &\sim \underbrace{p(\gvect{\theta}, \vect{w})}_{\text{the parameters}} && \text{parameters} \end{aligned}
$$

This is [the anatomy](#eq-model-stack-anatomy) with its lines annotated, and the symbols are defined there. The test for this rung is one question: is it a distribution over something we chose not to pin down? A noise whose size follows the state is split in two. The formula for the size is a [process law](#membership-tests-stochastic-closures-hpp-or-hun), and the noise is ours.

| The choice | Over-constrained | Under-constrained | The misfits |
|---|---|---|---|
| the observation | the handbook's noise only | the data no longer matter | are large at once, in one instrument, and do not grow |
| the parameters | a table's number taken as exact | two wide priors on one effect | keep the same sign |
| the start | a point | states the ocean never visits | are large at first, and move with the flow |
| the step | a perfect model | a step that can explain anything | grow with the time since the last data |
| the shape | shared errors counted as independent | a free covariance | are correlated with each other |

**The last column is the diagnosis.** A wrong architecture leaves a pattern and a wrong process law leaves a curve. A wrong uncertainty leaves misfits of the wrong *size*. The test needs no particular shape. For each observation, ask what fraction of the promised distribution lies below it:

*Where an observation falls in what was promised*

$$
v_t = P(Y_t \le y_t) \text{ under the model, before } y_t \text{ was seen}
$$ (eq-model-stack-uncertainty-pit)

If the promise was right, the $v_t$ are spread evenly between 0 and 1, and none of them helps to guess the next. (This needs a smooth distribution. If some values have a probability of their own, such as a rain of exactly zero, the distribution jumps there, and we draw $v_t$ at random between the bottom and the top of the jump. Tied ensemble members are handled in the same way.) Too many near 0 and 1 means that the model was too sure, and too many in the middle that it was too vague. (With an ensemble this is the rank histogram.) The quick version is what the filter's table did: divide each misfit by its promised standard deviation, and look for a mean of zero, a variance of one and no correlation. If the size is wrong, the last column says which line to open. If the misfits lean to one side, it is not a spread at all. Something is missing, and the question goes back up the ladder. In the outer loop this is the [first step](#lens-mathematical-modelling-revise-data).

(model-stack-uncertainty-the-score-before-any-gaussian)=
### From the four lines to a score

Multiply the four lines together and take minus the logarithm, and we get the function that every inference method on these pages minimizes or samples:

*The general score: one term per line of this rung*

$$
\begin{aligned} -\log p(\vect{x}_{0:T}, \vect{y}_{1:T}, \gvect{\theta}, \vect{w} \mid \vect{u}) &= -\log p(\vect{x}_0) && \text{the start} \\ &- \sum_{t=1}^{T} \log p(\vect{x}_t \mid \vect{x}_{\lt t}, \vect{u}, \gvect{\theta}, \vect{w}) && \text{the step} \\ &- \sum_{t=1}^{T} \log p(\vect{y}_t \mid \vect{x}_t, \gvect{\theta}) && \text{the observations} \\ &- \log p(\gvect{\theta}, \vect{w}) && \text{the parameters} \end{aligned}
$$ (eq-model-stack-uncertainty-score)

It assumes that each observation depends only on the state at its own time, and nothing about the shapes. The [score](#inference-stack-score) of the inference stack reads these terms.

(model-stack-uncertainty-example-4d-var)=
### Example: 4D-Var

This is where the Gaussian earns its place, because it turns the score into squared distances. 4D-Var is the score after five assumptions, one or two per line:

| | Assumption | In symbols |
|---|---|---|
| A1 | the step reads only the last state | $p(\vect{x}_t \mid \vect{x}_{\lt t}, \vect{u}, \gvect{\theta}, \vect{w}) = p(\vect{x}_t \mid \vect{x}_{t-1}, \vect{u}, \gvect{\theta}, \vect{w})$ |
| A2 | the start is Gaussian around a background | $\vect{x}_0 \sim \mathcal{N}(\gvect{\mu}_x, \gmat{\Sigma}_x)$ |
| A3 | the step is Gaussian around the solve | $\vect{x}_t \sim \mathcal{N}(\mathcal{M}_{\Delta t}(\vect{x}_{t-1}), \gmat{\Sigma}_\eta)$ |
| A4 | the observation is Gaussian around $h$ | $\vect{y}_t \sim \mathcal{N}(h(\vect{x}_t), \gmat{\Sigma}_\varepsilon)$ |
| A5 | the parameters are known | $-\log p(\gvect{\theta}, \vect{w})$ is a constant |

Here $\mathcal{M}_{\Delta t}$ is one step of the solve, $\gvect{\mu}_x \in \mathbb{R}^{D_x}$ the background, $\gmat{\Sigma}_x, \gmat{\Sigma}_\eta \in \mathbb{R}^{D_x \times D_x}$ and $\gmat{\Sigma}_\varepsilon \in \mathbb{R}^{D_y \times D_y}$. Data assimilation calls the three covariances $\mat{B}$, $\mat{Q}$ and $\mat{R}$. Each Gaussian becomes half a squared distance:

*Weak-constraint 4D-Var in its state form [@tremolet2006]*

$$
\begin{aligned} \mathcal{J}(\vect{x}_{0:T}) &= \frac{1}{2} \Vert \vect{x}_0 - \gvect{\mu}_x \Vert^2_{\gmat{\Sigma}_x^{-1}} && \text{the start: A2} \\ &+ \frac{1}{2} \sum_{t=1}^{T} \Vert \vect{x}_t - \mathcal{M}_{\Delta t}(\vect{x}_{t-1}) \Vert^2_{\gmat{\Sigma}_\eta^{-1}} && \text{the step: A1, A3} \\ &+ \frac{1}{2} \sum_{t=1}^{T} \Vert \vect{y}_t - h(\vect{x}_t) \Vert^2_{\gmat{\Sigma}_\varepsilon^{-1}} && \text{the observations: A4} \end{aligned}
$$ (eq-model-stack-uncertainty-weak)

Strong constraint is the limit $\gmat{\Sigma}_\eta \to \mat{0}$. The middle term becomes a constraint, every state follows from the first, $\vect{x}_t = \mathcal{M}_{\Delta t}^{t}(\vect{x}_0)$, and only the start is left to pay:

*Strong-constraint 4D-Var*

$$
\begin{aligned} \mathcal{J}(\vect{x}_0) &= \frac{1}{2} \Vert \vect{x}_0 - \gvect{\mu}_x \Vert^2_{\gmat{\Sigma}_x^{-1}} && \text{the start} \\ &+ \frac{1}{2} \sum_{t=1}^{T} \Vert \vect{y}_t - h(\mathcal{M}_{\Delta t}^{t}(\vect{x}_0)) \Vert^2_{\gmat{\Sigma}_\varepsilon^{-1}} && \text{the observations} \end{aligned}
$$ (eq-model-stack-uncertainty-strong)

(model-stack-uncertainty-the-ladder-in-the-stack)=
### The rung in the stack's libraries

| Object | It sits in | Shape | Numbers to set |
|---|---|---|---|
| `plumax` `GaussianNoise` | the observation | one width | 1: $\sigma$ |
| `plumax` `HeteroscedasticNoise` | the observation | a width that follows | one per pixel, read from the retrieval |
| `plumax` `StudentTNoise` | the observation | a tail | 2: the scale, the degrees of freedom |
| `pipekit_cycle` `ObservationNoise` | the observation | any covariance you give it | up to $D_y (D_y + 1) / 2$ |
| `sesmax_param` `with_prior`, `WithPrior` | the parameters | a prior on each | depends on the prior |
| `plumax` `LognormalMark` | the parameters | a bound | 2: $\mu$, $\sigma$ |
| `kernellib` `Matern` | the start | errors that go together | 2 or more: a variance, a length |
| `vardax` `BilinAEPrior2D` | the start | learned | the weights of a network |
| `sesmax_param` `ModelError`, `vardax` `ModelErrorBasis` | the step | errors that go together | $N_c + N_d$ scales |
| `plumax` `OUTurbulence` | the step | errors that go together | 2 or more: $\sigma_u$, $\tau_L$ |

`ModelError` writes the error of the step as $N_c$ patterns in time crossed with $N_d$ patterns in space, so there are $N_c N_d$ unknown coefficients instead of one error per cell and step. This is what makes weak constraint affordable. `vardax` has both versions of 4D-Var (`StrongFourDVar`, `WeakFourDVar`), and `diagnostix` the scores (`crps`, `energy_score`, `rank_histogram`).

(model-stack-uncertainty-example-sea-surface-height)=
## Sea-surface height, through the rung and back

**There: choosing the spreads.** The [process-law page](#model-stack-process-law-example-the-eddy-closure-for-sea-surface-height) left us with a quasi-geostrophic model at 1/4° and a biharmonic closure. We make a daily map with it from the altimeter tracks, and start with the usual choice, strong constraint. We only follow variances here, so no shape is assumed. The instrument has an error of 2 cm. The start has one of 3 cm, with a length scale of 100 km, about the size of an eddy. The step is exact and the parameters are fixed. So wherever a track crosses the map, the model promises a misfit with a variance of $4 + 9 = 13\ \mathrm{cm^2}$, or 3.6 cm. (We assume that the flow moves the start's error around and does not make it grow.)

**Back: reading the misfits.** Suppose we collect a year of them and nothing is left to fix above: they average to zero, show no lobes around the eddies, and draw no curve against the flow. They are only too large. Sorted by the days $t$ since the last pass nearby, their variance is

*What was promised, and what was found*

$$
\begin{aligned} \mathbb{V}[d]_\text{promised} &= 13\ \mathrm{cm^2} && \text{on every day} \\ \mathbb{V}[d]_\text{found} &= 25\ \mathrm{cm^2} && \text{just after a pass} \\ &+ 3\ \mathrm{cm^2\ day^{-1}}\ t && \text{and growing} \end{aligned}
$$ (eq-model-stack-uncertainty-ssh)

:::{figure}
:label: fig-model-stack-uncertainty-ssh
:no-subfigures:

```{image} ../../../images/lens_model_stack/uncertainty_ssh-light.svg
:class: gs-only-light
:alt: Left, the variance of the SSH misfit against days since the last pass: the model promised 13 square centimetres on every day, the misfits rise from 25 to 55, and a larger observation error gives a flat 41.5. Right, the covariance of two misfits on one track against their separation: 25 at zero, 21 just beside it, a fast fall over about 50 km, then a slow one.
```

```{image} ../../../images/lens_model_stack/uncertainty_ssh-dark.svg
:class: gs-only-dark
:alt: Left, the variance of the SSH misfit against days since the last pass: the model promised 13 square centimetres on every day, the misfits rise from 25 to 55, and a larger observation error gives a flat 41.5. Right, the covariance of two misfits on one track against their separation: 25 at zero, 21 just beside it, a fast fall over about 50 km, then a slow one.
```

Two ways to sort the same misfits. Left: by the days since the last pass. Right: by the distance between two points of one track, just after a pass. Drawn from the numbers of the text, which are made up for the example.
:::

The cheapest revision is to raise the observation error until the average is right. This needs a promise of 41.5 $\mathrm{cm^2}$, and it is the second row of the filter's table. It promises too much on the day after a pass (28 was found) and too little after ten days (55). It also reduces the weight of a new track on the map from 0.69 to 0.22, so the map stops listening to the altimeter because the model was wrong. One number again has two jobs.

So we read the shape of the green line, in two parts.

**The slope is the step.** An instrument does not get worse while we wait, and only the model's error grows with the time since the data. That gives the step 3 $\mathrm{cm^2}$ per day. If the flow were [stretching the start's error](#fig-model-stack-uncertainty-growth) instead, the line would bend upwards.

**The intercept is shared, and distance separates it.** Just after a pass we find 25 and promised 13. We take two misfits on the same track and ask how alike they are, against the distance between them. {cite:t}`hollingsworth1986` did this with radiosondes, and it works because each error has its own length. The instrument's noise is different at every point, so it only counts at zero distance (4 $\mathrm{cm^2}$). The error of the start is as wide as the eddies, and it is what remains at 100 km and beyond. It extrapolates back to 9, as we said. In between there are 12 $\mathrm{cm^2}$ that are almost gone by 60 km. These are the small eddies that the altimeter sees and the grid cannot hold.

The revised rung therefore has a third variance and a step that errs:

*The revised uncertainty, at one point of the track*

$$
\begin{aligned} \mathbb{V}[d] &= 4 && \text{the observation: instrument, independent} \\ &+ 12 && \text{the observation: grid, about 25 km} \\ &+ 9 && \text{the start, about 100 km} \\ &+ 3 t && \text{the step} \end{aligned}
$$ (eq-model-stack-uncertainty-ssh-revised)

in $\mathrm{cm^2}$, with $t$ in days. A new track now gets a weight of 0.43 one day after the last pass, when the model still knows a lot, and 0.71 after ten days. In the stack this is `WeakFourDVar` with a `ModelErrorBasis`. The error of the step should be put on the fluxes or on the streamfunction, so that it [does not create water](#model-stack-conservation).

**When to go back up.** The step's error admits that something is missing, and does not say what. If its variance follows the eddy energy, there is a stochastic closure to write, and its size is a process law. If 30 $\mathrm{cm^2}$ per day were needed instead of 3, the spread after ten days would be larger than most eddies, and the model would be adding nothing. A step that has to be that wide says that the form is wrong, in the same way as a parameter that needs two values.

(model-stack-uncertainty-example-the-emission-rate-of-a-methane-plume)=
## A methane plume, through the rung and back

**There: one width.** We estimate the rate $Q$ of a leak from one image. The [process-law page](#model-stack-process-law-example-the-dispersion-widths-of-a-methane-plume) gave us the widths, so we know the shape of the plume, $\vect{g} \in \mathbb{R}^{N_y}$, for a unit rate in a wind $U$ of 5 $\mathrm{m\ s^{-1}}$. A steady plume has no step and no start, and two lines are left. We say that the pixel errors $\gvect{\varepsilon} \in \mathbb{R}^{N_y}$ average to zero and are independent, with a variance $\sigma_\varepsilon^2$, and fit $Q$ by least squares:

*The rate from one image, and its error*

$$
\begin{aligned} \vect{y} &= Q \vect{g} + \gvect{\varepsilon} && \text{the pixels} \\ \hat{Q} &= \frac{\vect{g}^\top \vect{y}}{\vect{g}^\top \vect{g}} && \text{the rate} \\ \mathbb{V}[\hat{Q}] &= \frac{\sigma_\varepsilon^2}{\vect{g}^\top \vect{g}} && \text{its variance} \end{aligned}
$$ (eq-model-stack-uncertainty-plume)

This variance is right for any shape of $\gvect{\varepsilon}$. A Gaussian would add that no other estimate does better, and a few artefacts in the image are enough to make that false.

For a leak of 1000 $\mathrm{kg\ h^{-1}}$, pixels of 60 m and a noise of 2% of the methane column, a thousand pixels over the first 3 km of the plume give an error of 7.6%, or 76 $\mathrm{kg\ h^{-1}}$.

**Back: reading the misfits.** Suppose the operator tells us that the leak is steady, and that we see it on five days. The five rates should agree to within 8%, and they scatter by about 35%. The misfit is four or five times the promise.

The cheap revision is again the pixel noise. If we multiply it by 4.5, the five rates agree with each other. But the noise in the images is now 4.5 times larger than what we see between two pixels outside the plume, so we know it is false. It would also promise that pixels of 30 m, four times as many, halve the error. That is the test, because each error averages over something different:

| The error | In the anatomy | It averages out over |
|---|---|---|
| pixel noise | the observation, one width | pixels |
| a bright field or a dark road under the plume | the observation, errors that go together | plumes over different ground |
| the wind of the day | the parameters, one value per scene | days |

**The surface goes together.** The retrieval is a little wrong over a bright field, and it is wrong by the same amount over the whole field. With a general covariance $\gmat{\Sigma}_\varepsilon \in \mathbb{R}^{N_y \times N_y}$ the variance of the same estimate is

*The error of the rate, for any covariance of the pixels*

$$
\mathbb{V}[\hat{Q}] = \frac{\vect{g}^\top \gmat{\Sigma}_\varepsilon \vect{g}}{(\vect{g}^\top \vect{g})^2}
$$ (eq-model-stack-uncertainty-plume-sigma)

A surface error of only a quarter of the pixel noise, but 300 m wide, gives an error of 14% on its own. It is twice as important as the noise that is four times larger, because the fit cannot average it away.

**The wind is shared by the whole scene.** The image only knows $Q / U$, so a wind that is 30% too strong gives a rate that is 30% too large in every pixel at once. The images fit perfectly, and no residual shows it.

:::{figure}
:label: fig-model-stack-uncertainty-pixels
:no-subfigures:

```{image} ../../../images/lens_model_stack/uncertainty_pixels-light.svg
:class: gs-only-light
:alt: The relative error of an emission rate against the number of pixels in the scene. If the pixels are independent the error falls from 34 percent towards 2. With a surface that varies smoothly it stops near 14. With one wind error for the whole scene it stops near 33.
```

```{image} ../../../images/lens_model_stack/uncertainty_pixels-dark.svg
:class: gs-only-dark
:alt: The relative error of an emission rate against the number of pixels in the scene. If the pixels are independent the error falls from 34 percent towards 2. With a surface that varies smoothly it stops near 14. With one wind error for the whole scene it stops near 33.
```

The error of the emission rate against the number of pixels, as the pixels go from 200 m to 20 m with the same noise in each. Every curve adds one error to the one below it. Computed from {eq}`eq-model-stack-uncertainty-plume-sigma`, for a synthetic plume.
:::

The three together give 34%, which is the scatter of the five days. The wind is most of it, so the revision is a new line on the parameters:

*The revised uncertainty: one wind error per scene*

$$
\begin{aligned} \vect{y}_j &= Q e^{\omega_j} \vect{g}_j + \gvect{\varepsilon}_j && \text{scene } j \\ \omega_j &\sim p(\omega) && \text{its wind error, about 30\%} \end{aligned}
$$ (eq-model-stack-uncertainty-plume-revised)

Here $\vect{y}_j \in \mathbb{R}^{N_y}$ is the image of day $j$, and $\vect{g}_j$ its plume for the wind we were told. The exponential keeps the wind positive. Now the model knows what to ask for. A sharper camera takes the error from 34% to 33%. Five passes in different weather take it to 15%, as long as the wind errors, and the ground under the plume, change from day to day.

**When to go back up.** If the five rates follow the wind speed, high on windy days and low on calm ones, then the wind error is not random. A steady leak does not know about the wind, so a curve there is a bias in how we turn a wind at 10 m into the wind that carries the plume, and it goes to the process law.

(model-stack-uncertainty-from-the-data-side)=
## Where the uncertainty meets the game

**The [game of dependencies](#model-stack-data-first) starts where this ladder ends.** Its first move writes a family and a prior, its second an observation around a hidden state. Those are the observation line and the parameter line, before there is any physics. Its choice between strong and weak constraint is the step. The grouped move is the shape: samples in one group share an error, as the pixels of one scene share a wind. Gupta's ladder opens the same lines because something was left out, and it asks what that was. [Gupta's page](#model-stack-theory-first-where-the-ladder-meets-the-game) reads the meeting line by line.

(model-stack-uncertainty-where-this-page-meets-the-other-levels)=
## Where this rung meets the other levels

**The [conservation laws](#model-stack-conservation) restrict the noise.** An independent error on every cell makes and destroys mass at every step.

**The [architecture](#model-stack-architecture) decides what is unresolved.** The same small eddies push the state and are seen by the altimeter, so the errors of the step and of the observation can be correlated. Counting them twice as if they were independent makes the model too vague, and counting them nowhere makes it too sure.

**The [process law](#model-stack-process-law) takes back every spread that turns out to be a curve.** Each time it does, the spread that is left has to be measured again.

**[The emulator](#model-stack-emulator)** has an error of its own, which adds to the step.

**In the inference stack, the four lines are the [score](#inference-stack-score).** The [target](#inference-stack-target) decides which of the unknowns they open are estimated, and which are integrated out. **In the evaluation stack**, the observation line is the noise floor: no model can be scored more finely than the data it is scored against.
