# Welcome to Modern Classical Mechanics

Modern Classical Mechanics is an open, computational, project-based course in classical mechanics. Rather than starting from lectures and closed-form solutions, each unit pairs an activity notebook with formal notes so that students build equations of motion, simulate them numerically, and interpret the results themselves.

+++ { "tags": ["no-pdf"] }

## Start reading

Begin with [What is Classical Physics?](notebooks/01_start.md), then compare your ideas with the [Unit 1 notes](notebooks/01_notes.md). Use the [homework sets](#course-homework) to apply the methods to new systems.

## Quick review

Try each question before opening it. Follow the link inside to review the topic.

```{admonition} A model takes 100 equal steps. How many steps cover the same time if you halve the step size?
:class: dropdown qp-review

Take 200 steps. Compare the two trajectories at matching times to see how sensitive the result is to the step size.

[Review Euler steps](notebooks/03_notes.md)
```

```{admonition} Can two trajectories of the same autonomous system cross at a point and then diverge?
:class: dropdown qp-review

If the equations give a unique evolution from each state, the two paths must share the same future. A crossing in a projection can hide differences in other coordinates.

[Review phase space](notebooks/07_notes.md)
```

```{admonition} Why can small periodic pushes build up a large oscillation?
:class: dropdown qp-review

A push in the direction of motion adds energy. Near resonance, successive pushes can keep adding energy until losses balance the input.

[Review driven oscillations](notebooks/09_notes.md)
```

+++

## What's in the book

The course runs 13 units, moving from foundations to the Lagrangian formulation:

- **Units 1–4** — what classical mechanics is, computing as a modeling tool, the Euler method, and building equations of motion (including fluid drag).
- **Units 5–6** — conservation of energy and momentum, stability, and equilibria.
- **Units 7–10** — phase space and critical points, oscillators, driven oscillations and resonance, and chaotic dynamics.
- **Units 11–13** — the calculus of variations, the principle of least action, and Lagrangian mechanics.

Each unit's **start** notebook is a hands-on activity — usually simulating a system in Python with `numpy`, `matplotlib`, and `scipy.integrate` before working out the theory — and each **notes** notebook develops the formalism, worked examples, and derivations, with Taylor's *Classical Mechanics* and Strogatz's *Nonlinear Dynamics and Chaos* as running references. Eight homework sets apply these tools to new problems. See the [Activities](activities.md) page for the full unit-by-unit list and [Resources](resources.md) for the texts and software behind it.

## How to Use This Site

* **Students:** Download the notebooks to run the code locally. Predict how a plot will change before you adjust a parameter.
* **Educators:** Reuse or remix any unit's notebooks for your own course; the source Markdown cells are the thing to edit, and `myst.yml` controls the table of contents.
* **Developers:** Help with the MyST build or site tooling — see [How to Contribute](#how-to-contribute) below.

(how-to-contribute)=
## How to Contribute

We welcome contributions from anyone including students who want to help improve the site and its resources. The best way is to [create an issue](https://github.com/QuadriviumPress/modernClassicalMechanics/issues) or [issue a pull request](https://github.com/QuadriviumPress/modernClassicalMechanics/pulls) on the [GitHub repository](https://github.com/QuadriviumPress/modernClassicalMechanics).

Questions and suggestions are welcome through the project's issue tracker or pull-request workflow.
