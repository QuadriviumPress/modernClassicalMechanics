# Modern Classical Mechanics

A camera catches a ball at the top of its flight. Where will it be five frames later? To answer, you need a measurement, a model of the forces, and a way to turn the model into a prediction. This book follows that process from a first sketch to a working simulation.

+++ { "tags": ["no-pdf"] }

## Who this book is for

Students who know introductory mechanics and calculus can use the notebooks to compare mathematical models with simulated motion. Familiarity with vectors and basic Python helps when you change a model and test its predictions.

## Start reading

Begin with [Chapter 1, Introduction to Classical Mechanics](chapters/ch-01-classical-mechanics.md), or use the [preface](front/preface.md) to find a chapter and its [problem set](#course-homework).

**Worked examples** · [One Euler step](chapters/ch-02-computing-and-mathematics.md#worked-02) · [Testing stability by curvature](chapters/ch-07-equilibrium-and-stability.md#worked-07) · [Resolving a resonance peak](chapters/ch-10-driven-oscillations.md#worked-10)

## Quick review

Try each question before opening it. Follow the link inside to review the topic.

```{admonition} A model takes 100 equal steps. How many steps cover the same time if you halve the step size?
:class: dropdown qp-review

Take 200 steps. Compare the two trajectories at matching times to see how sensitive the result is to the step size.

[Review Euler time steps](chapters/ch-02-computing-and-mathematics.md#quick-review-1)
```

```{admonition} Can two trajectories of the same autonomous system cross at a point and then diverge?
:class: dropdown qp-review

If the equations give a unique evolution from each state, the two paths must share the same future. A crossing in a projection can hide differences in other coordinates.

[Review phase portraits](chapters/ch-08-nonlinear-dynamics.md#quick-review-2)
```

```{admonition} Why can small periodic pushes build up a large oscillation?
:class: dropdown qp-review

A push in the direction of motion adds energy. Near resonance, successive pushes can keep adding energy until losses balance the input.

[Review resonance in a driven oscillator](chapters/ch-10-driven-oscillations.md#quick-review-3)
```

## Downloadable editions

The worked solutions cover the practice questions in the notes. Graded homework remains unsolved.

<!-- export-downloads:start -->
The published site lists the available PDF and Word editions here.
<!-- export-downloads:end -->

+++

## Three ways to investigate motion

### From a photograph to a force law · Chapters 1–4

Estimate a velocity from two frames, [step a falling ball forward in time](chapters/ch-02-computing-and-mathematics.md), and [design a measurement that distinguishes two drag laws](chapters/ch-03-mathematical-modeling.md). Then launch two balls at the same horizontal speed and test whether they stay side by side.

### From a single trajectory to a family of motions · Chapters 5–11

Find out [why a simulated spring gains energy](chapters/ch-05-work-and-energy.md). Examine [a collision](chapters/ch-06-momentum.md), then follow a particle through [two potential wells](chapters/ch-07-equilibrium-and-stability.md), trace its motion in [phase space](chapters/ch-08-nonlinear-dynamics.md), and see how long [two pendulum forecasts agree](chapters/ch-11-chaos.md).

### From a choice of paths to equations of motion · Chapters 12–14

Choose [where to enter the water](chapters/ch-12-calculus-of-variations.md) to reach a buoy quickest. Compare the action of [several possible flights of a ball](chapters/ch-13-stationary-action.md). Finally, predict [the force on a bead sliding around a hoop](chapters/ch-14-lagrangian-mechanics.md).

## Working with the notebooks

Each [chapter](front/preface.md) asks you to make a prediction. Sketch or calculate it before reading the output. Use the [software guide](back/resources.md#running-notebooks) to change a parameter and run the experiment yourself. Each chapter develops the mathematics and closes with a practice question and a worked solution. Eight problem sets ask you to apply the methods independently.

To suggest a correction, [open an issue](https://github.com/QuadriviumPress/modernClassicalMechanics/issues/new?labels=correction) with the chapter, a link to the page, and the change you recommend.
