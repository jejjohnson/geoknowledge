---
id: seismology_travel_time_tomography
title: Seismology (Travel-Time Tomography)
courses:
  - {name: maths, chapter: 11, place: 4}
difficulty: practice
kind: problem
subfield: Solid Earth
rules: [rule.computation]
within: solid_earth
practises: [tikhonov_regularisation]
---

Seismic waves slow down in hot rock, so travel times from thousands of earthquakes can map the hot plume under Yellowstone. Each ray's time is a sum of path length × slowness over grid cells, $G\mathbf{s} = \mathbf{t}$. Most cells are crossed by few rays, so regularise the system and see what the image can and cannot show.
