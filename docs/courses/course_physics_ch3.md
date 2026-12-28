---
title: "The conservation law, from a bucket to a marine heatwave"
subtitle: "GeoStack · Physics · chapter 3 · 28 December 2026"
short_title: "3 · The conservation law"
description: "Chapter 3 of the physics course, written for someone meeting the conservation law for the first time. It starts with a bucket, moves to heat, puts boxes side by side, makes them thinner until the law becomes an equation, and then uses it to find out where the heat of the 2022 Mediterranean marine heatwave came from. There is something to try at every step."
label: "course-physics-ch3-built"
date: "2026-12-28"
keywords: ["physics", "conservation law", "flux", "heat budget", "marine heatwave", "Mediterranean"]
numbering:
  figure: true
  table: true
  equation: true
---

+++ {"part": "abstract"}

This is [chapter 3](#course-physics-ch3) of the [physics course](#course-physics). We learn one law here, and we build it ourselves from a bucket of water. At the end we use it on a real event: in the summer of 2022 the western Mediterranean ran almost 5 °C above its usual temperature, and we will find out where that heat came from.

+++

:::{note} Before you start
**You need** to multiply and divide with units, and to know that a derivative is a slope. We rebuild everything else.

**At the end you can** say what makes the amount of anything in a box go up or down, write that as an equation, and find the missing piece when the numbers do not add up.

**How to read it.** Every step starts with a question. Try it before you open the answer, because a wrong guess helps you more than a right answer that you only read.
:::

(course-physics-ch3-built-bucket)=
## Step 1 · A bucket with a leak

A bucket holds 10 litres. You open a tap that brings 3 litres every minute. There is also a hole, and 1 litre leaks out every minute.

::::{exercise} How much is in it after 5 minutes?
:label: ex-course-physics-ch3-built-bucket
Try it in your head, and notice *how* you do it.
::::

::::{solution} ex-course-physics-ch3-built-bucket
:class: dropdown
20 litres. Every minute 3 come in and 1 goes out, so the bucket gains 2. Five minutes make 10, and it had 10 already.
::::

What you just did is the whole chapter. You did not need to know how the water swirls inside. You looked at what comes in and what goes out, and you subtracted:

| Minute | In | Out | Change | Total |
|--:|--:|--:|--:|--:|
| 0 | | | | 10 L |
| 1 | 3 L | 1 L | +2 L | 12 L |
| 2 | 3 L | 1 L | +2 L | 14 L |
| 5 | 3 L | 1 L | +2 L | 20 L |

Now play with it. Can you make the bucket stay the same with the tap *open*?

::::{figure}
:label: fig-course-physics-ch3-built-bucket

:::{anywidget} ../images/course_physics_ch3/tries.mjs

{
  "try": "bucket",
  "alt": "Two sliders, for the tap and the leak, and the litres in the bucket over ten minutes"
}
:::

Move the tap and the leak. When both are the same the line is flat, although water is running all the time.
::::

Two different kinds of number appeared here, and they get names:

- The **stock** is how much there is. It is in litres.
- A **flow** is how much crosses the edge of the bucket in a given time. It is in litres *per minute*.

So a flow is what changes a stock, and we can write that for a time $\Delta t$:

*The first version of our law*

$$
\begin{aligned} \text{change of the stock} &= (\text{in} - \text{out}) \Delta t \end{aligned}
$$ (eq-course-physics-ch3-built-words)

Let's check the units: litres on the left, and litres per minute times minutes on the right. They match.

There is one more way to change a stock. If something *made* water inside the bucket, we would have to add it. For water in a bucket that sounds silly, but a leaking gas well makes methane inside a box of air. We call that a **source**, and we keep a place for it.

(course-physics-ch3-built-heat)=
## Step 2 · From water to heat

The sea can gain and lose heat as the bucket gains and loses water. But what is the stock?

::::{exercise} A cup and a bath
:label: ex-course-physics-ch3-built-cup
A cup of tea and a full bath are both at 40 °C. You want to warm them both by 1 °C. Is it the same amount of heat?
::::

::::{solution} ex-course-physics-ch3-built-cup
:class: dropdown
No. The bath needs several hundred times more, because it has several hundred times more water. They have the same temperature, but not the same amount of heat. If you pour the cup into the bath you do not get 80 °C: temperatures do not add up, and a stock has to.
::::

So temperature is not a stock. **Heat is.** To warm 1 kg of seawater by 1 °C you need 3,990 joules, so the heat that a body of water gains is

*Heat gained = mass × 3,990 × warming*

$$
\Delta H = m c_p \Delta T
$$ (eq-course-physics-ch3-built-heat)

where $\Delta H$ is the heat in joules, $m$ the mass in kg, $c_p$ = 3990 J/kg/°C the *specific heat*, and $\Delta T$ the warming in °C.

Let's use it for the sea. In summer the top of the sea is a warm layer that floats on colder water. Take one square metre of the surface and the warm water under it, 15 m deep. We go slowly, one line at a time:

1. **How much water?** 1 m × 1 m × 15 m = 15 m³.
2. **How heavy is it?** One m³ of seawater is 1,025 kg, so 15 × 1,025 = 15,375 kg.
3. **How much heat for 1 °C?** 15,375 × 3,990 = 61 million joules.
4. **How much comes in?** On a May day the sea gains about 150 watts per square metre. A watt is one joule per second, and a day has 86,400 seconds, so 150 × 86,400 = 13 million joules.
5. **How much does it warm?** 13 / 61 = 0.21 °C in one day.

It is the bucket again. The stock is heat, the flow comes through the surface, and at the end we translate the stock back into a temperature.

::::{exercise} A shallower layer
:label: ex-course-physics-ch3-built-shallow
The same 150 W/m², but the warm layer is only 5 m deep. How much does it warm in a day? You can redo the five lines, or find the shortcut.
::::

::::{solution} ex-course-physics-ch3-built-shallow
:class: dropdown
0.63 °C, three times more. There is a third of the water, and the same heat. So *a thin warm layer heats up fast*, which will matter a lot for the heatwave.
::::

(course-physics-ch3-built-wall)=
## Step 3 · Two boxes share a wall

One box is easy. The interesting things happen between boxes. Here are two, side by side, and something flows through them from left to right:

::::{figure}
:label: fig-course-physics-ch3-built-shared
:no-subfigures:

```{image} ../images/course_physics_ch3/shared-light.svg
:class: gs-only-light
:alt: Two boxes side by side. An arrow with 5 enters the left box, an arrow with 3 crosses the wall they share, and an arrow with 1 leaves the right box.
:width: 428px
```

```{image} ../images/course_physics_ch3/shared-dark.svg
:class: gs-only-dark
:alt: Two boxes side by side. An arrow with 5 enters the left box, an arrow with 3 crosses the wall they share, and an arrow with 1 leaves the right box.
:width: 428px
```

Two boxes with a wall in common. The numbers are what crosses each wall every second.
::::

::::{exercise} Fill in the question marks
:label: ex-course-physics-ch3-built-shared
5 come in from the left, 3 cross the wall in the middle, 1 leaves on the right (every second). How much does each box gain per second? And the two together?
::::

::::{solution} ex-course-physics-ch3-built-shared
:class: dropdown
The left box gains 5 − 3 = 2, and the right box gains 3 − 1 = 2. Together that is 4, which is also 5 − 1. You could have found the total without ever looking at the wall in the middle.
::::

Look at what happened to the 3. It left the left box, and it entered the right one. In the total it is gone. **What leaves one box enters its neighbour**, so a wall inside can move the stock around, but it can never change how much there is.

Let's see it with five boxes. All 16 units start in the first one, and the two ends are closed. Before you press the button, guess: where will it all end up in each of the two cases, and what will the total do?

::::{figure}
:label: fig-course-physics-ch3-built-row

:::{anywidget} ../images/course_physics_ch3/tries.mjs

{
  "try": "row",
  "alt": "Five boxes in a row with buttons to make one step at a time, and the total of the five"
}
:::

Five boxes with closed ends. Press *One step* a few times, then choose the other way of moving and start again.
::::

Did you notice two things?

- The total stays at 16, whatever you choose and however long you go on.
- A box fills up when *more comes in through its left wall than goes out through its right wall*. It does not matter how large the two numbers are, only how different.

Keep the second one in mind. It becomes the equation.

(course-physics-ch3-built-thin)=
## Step 4 · Make the box thinner

With a 15 m box we get one temperature for the whole 15 m. What if we want to know what happens *at* 5 m? We make the box thinner, until it is almost a point. This is the only step with calculus in it, and we do it with numbers first.

### With numbers

Sunlight goes down into the sea, and the water absorbs it on the way. In our box of the Mediterranean, 98.3 W/m² are still going down at a depth of 5 m, and only 94.1 at 6 m.

::::{exercise} One metre of water
:label: ex-course-physics-ch3-built-layer
How much of the sunlight stays in the layer between 5 and 6 m?
::::

::::{solution} ex-course-physics-ch3-built-layer
:class: dropdown
98.3 − 94.1 = 4.2 W for each square metre. It came in at the top and it did not go out at the bottom, so the water has it. Again in minus out.
::::

Now we do the same for thinner and thinner layers that all start at 5 m. *In* is what enters at the top, *out* is what leaves at the bottom, and both are in W/m². In the last column we divide by the thickness, because a thick layer catches more only because it is thick:

| Thick | In | Out | Stays | Per m |
|--:|--:|--:|--:|--:|
| 10 m | 98.29 | 63.63 | 34.66 | 3.47 |
| 1 m | 98.29 | 94.11 | 4.18 | 4.18 |
| 0.1 m | 98.29 | 97.86 | 0.43 | 4.26 |
| 0.01 m | 98.29 | 98.25 | 0.04 | 4.27 |

The amount that stays goes to zero, but the amount *per metre* settles on a number, 4.27. You have seen this before: it is a slope. So at a point, what counts is how steeply the flow falls.

### With letters

Now we write down what we just did. We need two new letters:

- $\phi$ (phi) is how much stuff there is in each cubic metre. For heat it is in J/m³.
- $J$ is the **flux**: how much crosses one square metre of wall every second. For heat it is in W/m².

::::{figure}
:label: fig-course-physics-ch3-built-thin
:no-subfigures:

```{image} ../images/course_physics_ch3/thin-light.svg
:class: gs-only-light
:alt: A thin layer. The flux at x enters on the left, the flux at x plus delta x leaves on the right, and the layer holds phi times delta x.
:width: 316px
```

```{image} ../images/course_physics_ch3/thin-dark.svg
:class: gs-only-dark
:alt: A thin layer. The flux at x enters on the left, the flux at x plus delta x leaves on the right, and the layer holds phi times delta x.
:width: 316px
```

One thin layer. The thicker arrow says that more enters than leaves, so the layer is filling up.
::::

The layer is $\Delta x$ thick, and we look at one square metre of it, so its volume is $\Delta x$ and it holds $\phi \Delta x$. We use the law of the bucket, change = (in − out) × time:

$$
\Delta \phi \Delta x = \left( J(x) - J(x + \Delta x) \right) \Delta t
$$ (eq-course-physics-ch3-built-layer)

We want the change of $\phi$ per second, so we divide both sides by $\Delta x$ and by $\Delta t$:

$$
\frac{\Delta \phi}{\Delta t} = - \frac{J(x + \Delta x) - J(x)}{\Delta x}
$$ (eq-course-physics-ch3-built-divided)

We also turned the two terms around, which is where the minus sign comes from. The right side is the *per metre* column of our table. When $\Delta x$ and $\Delta t$ become very small, both sides become slopes:

*The conservation law in one direction*

$$
\frac{\partial \phi}{\partial t} = - \frac{\partial J}{\partial x}
$$ (eq-course-physics-ch3-built-one)

The curly $\partial$ only says that there is more than one variable, and that we change one and hold the other still.

**Read it out loud:** *how fast it fills up here = how steeply the flux falls here.* If the flux falls along the way, less leaves than enters, and the rest stays. That is what the minus sign is for.

::::{exercise} What if the flux grows?
:label: ex-course-physics-ch3-built-sign
Somewhere the flux $J$ gets *larger* along the way. Does $\phi$ go up or down there?
::::

::::{solution} ex-course-physics-ch3-built-sign
:class: dropdown
Down. More leaves than enters, so this place is emptied. The slope $\partial J / \partial x$ is positive and the minus sign turns it into a loss. And if $J$ is the same everywhere, nothing changes, even if $J$ is huge.
::::

### In three directions

A real box has six walls and not two. So we do the same for each pair of walls and we add the three results. Then we add the source $s$, which we promised to keep a place for:

$$
\frac{\partial \phi}{\partial t} = - \left( \frac{\partial J_x}{\partial x} + \frac{\partial J_y}{\partial y} + \frac{\partial J_z}{\partial z} \right) + s
$$ (eq-course-physics-ch3-built-three)

The sum in the brackets is long to write, so it has a short name, the **divergence**, written $\nabla \cdot \vect{J}$. It means *out minus in, for a very small box*. With it, the law fits on one short line:

*The conservation law*

$$
\frac{\partial \phi}{\partial t} = - \nabla \cdot \vect{J} + s
$$ (eq-course-physics-ch3-built-law)

There is nothing in it that was not in the bucket.

(course-physics-ch3-built-flux)=
## Step 5 · How do things cross a wall?

The law tells us what to do with the flux. It does not tell us what the flux *is*. In water there are two ways to cross a wall, and we can work out both.

### The water moves and carries it

::::{figure}
:label: fig-course-physics-ch3-built-slab
:no-subfigures:

```{image} ../images/course_physics_ch3/slab-light.svg
:class: gs-only-light
:alt: A slab of water of length u times delta t on the left of a wall. All of it goes through the wall in the time delta t.
:width: 314px
```

```{image} ../images/course_physics_ch3/slab-dark.svg
:class: gs-only-dark
:alt: A slab of water of length u times delta t on the left of a wall. All of it goes through the wall in the time delta t.
:width: 314px
```

The water that goes through a wall in the time $\Delta t$.
::::

The water moves at a speed $u$. In a time $\Delta t$, all the water that is closer to the wall than $u \Delta t$ goes through. For one square metre of wall that is a volume $u \Delta t$, and each cubic metre of it holds $\phi$. So $\phi u \Delta t$ crosses in the time $\Delta t$, and *per second* it is

$$
J_\text{carried} = u \phi
$$ (eq-course-physics-ch3-built-carried)

::::{exercise} Salt through a wall
:label: ex-course-physics-ch3-built-salt
Seawater here holds about 39 kg of salt per m³, and the current is 0.1 m/s. How much salt goes through one square metre in a second?
::::

::::{solution} ex-course-physics-ch3-built-salt
:class: dropdown
0.1 × 39 = 3.9 kg. In one second a slab of 10 cm goes through, which is a tenth of a cubic metre. The units agree: m/s × kg/m³ = kg/m²/s, an amount per square metre and per second, which is what a flux has to be.
::::

### The water swaps places

Now the water goes nowhere on average, but it is turbulent. Small eddies push some water to the right, and the same amount comes back to the left.

::::{figure}
:label: fig-course-physics-ch3-built-swap
:no-subfigures:

```{image} ../images/course_physics_ch3/swap-light.svg
:class: gs-only-light
:alt: Two boxes at 20 and 16 degrees. The same amount of water goes right and left through the wall between them.
:width: 396px
```

```{image} ../images/course_physics_ch3/swap-dark.svg
:class: gs-only-dark
:alt: Two boxes at 20 and 16 degrees. The same amount of water goes right and left through the wall between them.
:width: 396px
```

The same amount of water goes both ways, but it does not carry the same heat.
::::

No water is gained or lost, but heat is. Warm water goes right and cool water comes back, so heat goes from the warm side to the cool side. Suppose that 0.01 m³ crosses in each direction every second, and count in *degrees times m³*: 0.01 × 20 = 0.20 goes right and 0.01 × 16 = 0.16 goes left, so the net is 0.04 to the right.

::::{exercise} Change the temperatures
:label: ex-course-physics-ch3-built-swap
What is the net if the two sides are at 20 and 12 °C? And if both are at 20?
::::

::::{solution} ex-course-physics-ch3-built-swap
:class: dropdown
0.20 − 0.12 = 0.08, twice as much for twice the difference. With 20 on both sides the net is zero. The water still swaps, but what leaves is the same as what comes back.
::::

So the net flux follows the *difference* between neighbours, and it always goes from more to less. For close neighbours the difference is a slope again:

$$
J_\text{spread} = - K \frac{\partial \phi}{\partial x}
$$ (eq-course-physics-ch3-built-spread)

where $K$ says how strong the swapping is, in m²/s. The minus sign is there because the flux goes *down* the slope. In the row of boxes, the first choice was carrying and the second one was spreading.

### Which one matters?

We can add the two, and often we can drop one. Over a distance $L$, the carried flux is about $u \phi$ and the spread one about $K \phi / L$. We divide the first by the second, $\phi$ cancels, and what is left has no units:

*The Péclet number*

$$
Pe = \frac{u L}{K}
$$ (eq-course-physics-ch3-built-peclet)

If it is much larger than 1, the currents do the work and we can forget the spreading. If it is much smaller than 1, it is the other way round.

::::{exercise} Our piece of the Mediterranean
:label: ex-course-physics-ch3-built-peclet
The currents run at 0.13 m/s, the temperature changes over about 42 km, and we assume $K$ = 100 m²/s for the small eddies. Can we forget the spreading?
::::

::::{solution} ex-course-physics-ch3-built-peclet
:class: dropdown
$Pe$ = 0.13 × 42,000 / 100 = 55, so yes. We can also check it on the real maps: cell by cell, the currents move 45 W/m² and the spreading 1.3, which is 34 times less. The estimate was not exact, but it was good enough to decide.
::::

(course-physics-ch3-built-sea)=
## Step 6 · Where did the heat come from?

You now have everything that you need for the real problem. This is the sea on 20 July 2022:

::::{figure}
:label: fig-course-physics-ch3-built-data

:::{anywidget} ../images/course_physics_ch3/figures.mjs
:css: ../images/course_physics_ch3/figures.css

{
  "figure": "data",
  "alt": "Two maps of the western Mediterranean on 20 July 2022: on the left the sea surface temperature, on the right how far it is above the usual for the date. A box between the Balearic Islands and Sardinia is marked."
}
:::

The sea surface on 20 July 2022, and our box. Tap a cell to read it, pinch to zoom.
::::

::::{figure}
:label: fig-course-physics-ch3-built-season

:::{anywidget} ../images/course_physics_ch3/figures.mjs
:css: ../images/course_physics_ch3/figures.css

{
  "figure": "season",
  "alt": "Mean temperature of the box from 1 May to 31 July 2022, rising from 17 to 28 degrees, above the dashed curve of a usual year."
}
:::

The mean temperature of the box. The sea warms every spring, and in 2022 it did so earlier and further.
::::

We take the box on the map, between the Balearic Islands and Sardinia. On 1 May 2022 its surface was at 17.1 °C, and on 31 July it was at 26.5 °C. So it warmed by 9.4 °C in three months. **Can our law explain that number?**

:::{note} What is real here
The temperature is from satellites ([NOAA's OISST](https://coastwatch.pfeg.noaa.gov/erddap/info/ncdcOisst21Agg_LonPM180/index.html), [@huang2021]), and *usual* is its 1971 to 2000 mean. The heat through the surface is from ERA5 [@hersbach2020], a weather model that has seen the observations. The currents are from [altimetry](https://coastwatch.pfeg.noaa.gov/erddap/info/nesdisSSH1day/index.html). Nobody measured the depth of the warm layer for us, so that is the number we will have to find.
:::

We always start in the same way: draw the box, and ask what crosses each wall.

::::{figure}
:label: fig-course-physics-ch3-built-walls
:no-subfigures:

```{image} ../images/course_physics_ch3/walls-light.svg
:class: gs-only-light
:alt: A box of sea that holds heat. Through the surface, sunlight comes in and glow, evaporation and contact with the air go out. Through the floor, some sunlight passes and the water below mixes in. Through the sides, currents carry heat in and out.
:width: 560px
```

```{image} ../images/course_physics_ch3/walls-dark.svg
:class: gs-only-dark
:alt: A box of sea that holds heat. Through the surface, sunlight comes in and glow, evaporation and contact with the air go out. Through the floor, some sunlight passes and the water below mixes in. Through the sides, currents carry heat in and out.
:width: 560px
```

Our box of warm water and everything that can cross its walls. The floor is where the warm layer ends, at the depth $h$.
::::

### First try: only the surface

::::{figure}
:label: fig-course-physics-ch3-built-top

:::{anywidget} ../images/course_physics_ch3/figures.mjs
:css: ../images/course_physics_ch3/figures.css

{
  "figure": "top",
  "alt": "Daily heat fluxes through the surface: sunlight near 290 watts per square metre, longwave glow near minus 80, evaporation near minus 60 with spikes beyond minus 200, contact with the air near zero, and their sum."
}
:::

What crosses each square metre of the surface, positive into the sea. Tap a day to read it.
::::

Sunlight brings 291 W/m² on average, day and night together. The sea gives back 81 by glowing in the infrared (everything warm does) and 60 by evaporating. That leaves about 150, the number that we used in step 2.

::::{exercise} Predict the warming
:label: ex-course-physics-ch3-built-first
A 15 m box warms by 0.21 °C a day with 150 W/m². From 1 May to 31 July there are 91 days. How much should the sea have warmed? Compare it with the 9.4 °C that we saw.
::::

::::{solution} ex-course-physics-ch3-built-first
:class: dropdown
0.21 × 91 = 19 °C. That is twice what the sea did, and it would have ended July at 36 °C. Something is missing.
::::

### Which wall did we forget?

We have twice the heat that we need. Our sums are right, so the box must be wrong: heat is leaving through a wall that we did not open. Look at the drawing again before you read on.

It is the floor. Water is transparent, and we saw in step 4 that light is still going down at 5 m. Some of it goes right through our box and warms the water below.

::::{figure}
:label: fig-course-physics-ch3-built-floor

:::{anywidget} ../images/course_physics_ch3/figures.mjs
:css: ../images/course_physics_ch3/figures.css

{
  "figure": "floor",
  "alt": "Share of the sunlight still going down against depth: 44 percent after the first metre, 22 percent at 15 metres and 5 percent at 50."
}
:::

How much of the sunlight is still going down at each depth, in clear water.
::::

At 15 m, 22% of the sunlight is left. That is 64 W/m² out through the floor, so the box keeps 150 − 64 = 86 instead of 150. Then the warming is not 19 but 11 °C, and we are close.

### Now you find the depth

We have used 15 m all this time, and that was a guess. So here is your box and the real sea. Start with everything closed, move the depth until the two curves agree, and look at the distance between them. Then open the floor, and do it again.

::::{figure}
:label: fig-course-physics-ch3-built-depth

:::{anywidget} ../images/course_physics_ch3/tries.mjs

{
  "try": "depth",
  "alt": "A slider for the depth of the box and two switches, with the temperature of the box and of the real sea"
}
:::

Your box against the real sea, May to July 2022. It adds up the real heat of each day, as we did in step 2.
::::

::::{exercise} What did you find?
:label: ex-course-physics-ch3-built-depth
Which depth is best with the floor closed, and which one with the floor open? Could you tell from the curves which of the two is right?
::::

::::{solution} ex-course-physics-ch3-built-depth
:class: dropdown
About 27 m with the floor closed and 17 m with it open. When the currents are on as well it is 15 m. The typical distance is almost the same in all of them (0.8, 0.8 and 0.7 °C), so the curves alone do not tell you. A deeper box can hide a forgotten wall, because the same heat is shared by more water. We come back to this in step 7.
::::

### The last wall

The currents carry heat through the sides, $u \phi$ from step 5. In single cells of the map they matter a lot, up to 65 W/m². But our box contains the places that lose heat *and* the places that gain it, and what leaves one cell enters the next (step 3). For the whole box only 7 W/m² are left, and they cool it by 0.9 °C.

With the three walls open, the depth that fits best is 14.8 m, and this is where the heat went:

::::{figure}
:label: fig-course-physics-ch3-built-books

:::{anywidget} ../images/course_physics_ch3/figures.mjs
:css: ../images/course_physics_ch3/figures.css

{
  "figure": "books",
  "alt": "Above, what each wall has added since 1 May: the surface plus 19 degrees, the floor minus 8, the sides minus 1. Below, the temperature of the box and of the sea, which stay close until late July."
}
:::

Above, what each wall added since 1 May. Below, all of them together against the sea.
::::

| Wall | Effect |
|:--|--:|
| Surface | +19.5 °C |
| Floor | −8.3 °C |
| Sides | −0.9 °C |
| **Our box** | **+10.2 °C** |
| **The real sea** | **+9.4 °C** |

So the sun warmed the sea, and it could do that because the warm layer was only about 15 m thick. We explained the heat of three months to within 1 °C, with a law that we got from a bucket.

(course-physics-ch3-built-write)=
### Write it as one equation

You can write this yourself now. The stock is the heat of the box, and there is one term for each wall:

*The heat budget of the box, in W/m²*

$$
\begin{aligned} \rho_0 c_p h \frac{\mathrm{d} T}{\mathrm{d} t} &= Q_\text{net} && \text{surface} \\ &- Q_\text{sun} r(h) && \text{floor} \\ &- \rho_0 c_p h \overline{\vect{u} \cdot \nabla T} && \text{sides} \end{aligned}
$$ (eq-course-physics-ch3-built-box)

- $\rho_0 c_p h$ is the 61 million joules of step 2: density (1,025 kg/m³) × specific heat × depth. It is the heat that one square metre of box needs for 1 °C.
- $Q_\text{net}$ is what the surface lets in, the 150.
- $Q_\text{sun} r(h)$ is the sunlight times the share $r(h)$ that is left at the depth $h$, the 64.
- $\overline{\vect{u} \cdot \nabla T}$ is what the currents do: the current $\vect{u}$ times the slope of the temperature $\nabla T$, averaged over the box (the bar).

:::{dropdown} Why is the last term not $\nabla \cdot (\vect{u} \phi)$?
With $\phi = \rho_0 c_p T$, the divergence of $\vect{u} \phi$ has two parts: $\vect{u} \cdot \nabla \phi$, and $\phi \nabla \cdot \vect{u}$. The second one is about the water and not about the heat: it is there when more water comes in than goes out. Water does not pile up in our box, so we leave it out.
:::

:::{dropdown} The share of the light, and the code
The curve of the figure is the one for the clearest ocean water in {cite:t}`paulson1977`, $r(h) = 0.58 e^{-h / 0.35} + 0.42 e^{-h / 23}$. The first part is the infrared and the red, gone after a metre. The second part is the blue.

In the code, `carried` is $-\overline{\vect{u} \cdot \nabla T}$ in °C/s, `start` is the temperature on 1 May, and there is one number per day.

```python
import numpy as np

# Shapes: N_t = 92 days

# ρ₀ c_p h   [J m⁻² °C⁻¹]
# → ()
capacity = 1025.0 * 3990.0 * depth

# r(h) = 0.58 exp(-h / 0.35) + 0.42 exp(-h / 23)
# → ()
light_left = 0.58 * np.exp(-depth / 0.35) + 0.42 * np.exp(-depth / 23)

# dT/dt = (Q_net - Q_sun r(h)) / (ρ₀ c_p h) - mean(u·∇T)   [°C s⁻¹]
# → (N_t,)
rate = (q_net - q_sun * light_left) / capacity + carried

# the bucket: ΔT = mean rate of two days · 86,400 s   [°C]
# → (N_t - 1,)
steps = (rate[1:] + rate[:-1]) / 2 * 86400.0

# T(t) = T(t₀) + Σ ΔT   [°C]
# → (N_t,)
temperature = start + np.concatenate([[0.0], np.cumsum(steps)])
```
:::

(course-physics-ch3-built-wrong)=
## Step 7 · When the numbers do not add up

The law is never wrong. When a budget does not close, a wall is missing or one of the numbers is wrong. This is the most useful thing about it, so let's practise on our own box.

::::{figure}
:label: fig-course-physics-ch3-built-storm

:::{anywidget} ../images/course_physics_ch3/figures.mjs
:css: ../images/course_physics_ch3/figures.css

{
  "figure": "storm",
  "alt": "Temperature from 22 to 31 July: the sea falls by more than a degree after 25 July and the box stays level."
}
:::

The end of July. We started the box again on the 22nd, at the temperature of the sea.
::::

::::{exercise} The case of the missing heat
:label: ex-course-physics-ch3-built-storm
A strong, dry wind blew at the end of July. Between the 25th and the 29th the sea cooled by 1.3 °C, but our box hardly moved. All that evaporation *is* in our surface flux. Which wall did we never open?
::::

::::{solution} ex-course-physics-ch3-built-storm
:class: dropdown
The floor again, but for water this time. The drawing has an arrow that we did not use: *mixing with the water below*. A strong wind stirs the layer and brings up colder water. Suppose the water below was 5 °C colder. Then mixing about 5 m of it into our 15 m is enough to cool the layer by 1.3 °C. No heat was lost at all, it was shared with more water.
::::

This is also the limit of our box. We gave it a fixed depth, and the wind can change the depth in a day.

**Be careful with a number that you fitted.** With only the surface open you found a box of 27 m, and its curve looked almost as good as the one of 15 m. So a good fit does not show that you opened every wall. The way to know is to *measure* the depth, for example with an Argo float that takes a temperature profile. We have not done that here.

(course-physics-ch3-built-practice)=
## Practice

The first one is solved for you, the second one is half done, and the others are yours.

### 1. Solved: a sunny day in June

*The surface gains 200 W/m², and the sunlight is 330 W/m². How much does a 15 m box warm in a day?*

**Draw the box and name the walls.** Surface and floor. We leave the sides closed. **What crosses them?** In through the surface: 200. Out through the floor: 22% of 330, which is 73. **Subtract:** 200 − 73 = 127 W/m². **Over a day:** 127 × 86,400 = 11 million joules. **Back to a temperature:** 11 / 61 = 0.18 °C.

### 2. Half done: a windy day

*The same box, on a day when the surface only breaks even: 0 W/m². The sunlight is 300 W/m².*

::::{exercise} Finish it
:label: ex-course-physics-ch3-built-windy
The walls are the surface and the floor. In through the surface: 0. Out through the floor: 22% of 300, which is 66. Now finish: how many joules in a day, and how many degrees?
::::

::::{solution} ex-course-physics-ch3-built-windy
:class: dropdown
The box loses 66 W/m². Over a day that is 66 × 86,400 = 5.7 million joules, and 5.7 / 61 = 0.09 °C of cooling. The surface is in balance, but the light that warms the water *below* was paid for by the box.
::::

### 3. On your own

::::{exercise} A traffic jam
:label: ex-course-physics-ch3-built-traffic
On a road, 30 cars per minute pass camera A, and 20 cars per minute pass camera B, one kilometre further. There are no exits. What happens between the cameras, and what are $\phi$, $J$ and $s$ here?
::::

::::{solution} ex-course-physics-ch3-built-traffic
:class: dropdown
Ten more cars every minute, so a jam builds up. $\phi$ is the number of cars per kilometre, $J$ is the cars per minute that pass a point, and $s$ is zero. An exit would be a negative source.
::::

::::{exercise} Weigh a leak without seeing it
:label: ex-course-physics-ch3-built-methane
A gas well leaks methane at a steady rate and the wind blows it away. You can fly around it and measure the methane and the wind. How do you find the size of the leak?
::::

::::{solution} ex-course-physics-ch3-built-methane
:class: dropdown
Draw a box of air around the well and fly along its walls. The leak and the wind are steady, so the stock does not change: the left side of the law is zero. Then what is made inside equals what goes out minus what comes in. Measure $u \phi$ on the walls, subtract, and that is the leak. You never need to see the well.
::::

::::{exercise} Two people, one wall
:label: ex-course-physics-ch3-built-two
Two people split our box in two halves. Each one computes the heat that crosses the wall in the middle from the water on their own side. They disagree by 43 W/m² (this is what we get with the real currents). What goes wrong in their total?
::::

::::{solution} ex-course-physics-ch3-built-two
:class: dropdown
The heat that leaves one half is not the heat that enters the other. So 43 W/m² appear or disappear at the wall, day after day. For one half of the box that is worth 5.6 °C over the season, which is more than half of the real warming. They have to agree on *one* number for the wall and both use it. Numerical ocean models are built around this rule, and it is called the [finite-volume method](#course-numerical-methods-ch13).
::::

(course-physics-ch3-built-recap)=
## What you know now

::::{div}
:class: gs-cp-sentence

:::{div}
:class: gs-cp-say
<span class="gs-cp-n">What is in a box</span> <span class="gs-cp-v">changes only by</span> <span class="gs-cp-m">what crosses its walls</span> and <span class="gs-cp-m">what is made inside</span>.
:::
::::

| In the bucket | In the sea | In the equation |
|:--|:--|:--|
| litres | joules | $\phi$ |
| litres per minute | W/m² | $\vect{J}$ |
| in − out | surface − floor − sides | $-\nabla \cdot \vect{J}$ |
| water made inside | nothing (methane: the leak) | $s$ |

Three mistakes that almost everybody makes once:

- **Treating temperature as a stock.** Always go through heat, and back.
- **Losing the minus sign.** Ask if more leaves than enters. If so, the box empties.
- **Computing a shared wall twice.** What leaves one box has to be *the same number* that enters the next one, or your budget makes heat out of nothing.

**Where to go next.** Every wall that we opened has a chapter of its own: the sunlight and the infrared glow in [20 · Radiative transfer](#course-physics-ch20) and [19 · Blackbody radiation](#course-physics-ch19), evaporation in [13 · Moist thermodynamics](#course-physics-ch13), the currents in [7 · Rotation](#course-physics-ch7), and the mixing that the storm showed us in [11 · Turbulence and closures](#course-physics-ch11). Why there is a conservation law at all is in [2 · Symmetry → conservation](#course-physics-ch2).

:::{admonition} Sources and status
:class: dropdown
Second draft, 28 December 2026. The run is `notebooks/courses/physics_ch03_conservation.py`, and its numbers are in `docs/images/course_physics_ch3/runs.json`. ERA5 is read every third hour. The altimetry has no map for 20 May, so that day is interpolated, and its currents leave out the part that the wind drives. $K$ = 100 m²/s and the water 5 °C colder below the layer are assumed. Not checked: the depth against Argo profiles, and the curve of the light against the colour of this water.
:::
