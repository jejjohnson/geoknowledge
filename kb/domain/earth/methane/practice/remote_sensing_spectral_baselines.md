---
id: remote_sensing_spectral_baselines
title: Remote Sensing (Spectral Baselines)
courses:
  - {name: maths, chapter: 2, place: 6}
difficulty: practice
kind: problem
subfield: Methane & Remote Sensing
rules: [rule.computation]
practises: [chebyshev_baseline_fit]
---

Before any gas can be measured, a retrieval must fit the smooth background of the spectrum. Ordinary powers $x, x^2, x^3$ wobble wildly at the ends of the range and fake gas signals there. Fit the same spectrum with Chebyshev polynomials instead and see the wobble disappear.
