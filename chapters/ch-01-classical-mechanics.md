---
downloads:
  - file: ../exports/ch-01-classical-mechanics.pdf
    title: Download chapter PDF
    static: true
jupytext:
  text_representation:
    extension: .md
    format_name: myst
    format_version: 0.13
    jupytext_version: 1.19.5
kernelspec:
  display_name: Python 3
  language: python
  name: python3
short_title: "1. Introduction to Classical Mechanics"
label: ch-01
numbering:
  enumerator: "1.%s"
  heading_1: true
---

# Introduction to Classical Mechanics

+++ { "tags": ["no-pdf"] }

[Chapter summary](#summary-01) · [Problem set 1](../problems/set-01.md) · [Before you move on](#check-01)

+++

```{note} Learning objectives
Choose a system, draw its free-body diagram, and use the net force to predict how its velocity changes.
```

```{tip} As you read
:class: qp-chapter

Choose a moving object. List the quantities needed to specify its state and one detail your model ignores.
```

+++

## What can a single dot tell you?

Imagine filming a ball as it leaves a player's hand. At the top of its flight, freeze the video and mark the center of the ball. Can you predict where the ball will be one frame later?

A single frame gives you a position. A second frame helps you estimate velocity. Even at the highest point, where the vertical velocity is zero, the ball can be moving sideways. To predict the next frame you also need a model of how the velocity changes.

```{admonition} Worked example: Two frames of a throw

A camera takes 50 frames each second. In two consecutive frames the center moves 12 cm to the right. How far will it move horizontally over the next five frame intervals?

The mean horizontal speed is $0.12/0.020=6$ m/s. Assume that gravity is the only force after release. It acts vertically, so the horizontal speed stays constant. Five intervals take $0.10$ s, giving a displacement of $0.60$ m.

Check the result directly in the image. Five equal gaps of 12 cm also give 60 cm. If the measured gaps shrink systematically, investigate air resistance or a change in camera perspective.
```

**Try it with a sketch.** Draw six successive positions after the ball passes its highest point. Mark the horizontal and vertical gaps separately. Now imagine that the ball carries a painted stripe. Which features of the next frame can you predict from the path of the center alone? What additional measurement would let you predict the stripe's orientation?

## Choosing a physical model

For the flight of the center, the ball can be a point mass. To follow the stripe we need rotation. To predict the shape of the ball during a bounce we also need deformation. The question determines which details matter.

The diagram below uses size and speed as a first guide to choosing a theory. Compare speeds with the speed of light and ask whether quantum effects matter at the precision you need. Gravity introduces another consideration. Even a slowly moving clock can show a measurable relativistic effect when compared with a clock at a different height.

![Physics by size and speed](../images/notes/unit1/modern-physics-fields.png)

*Source: [Wikipedia](https://commons.wikimedia.org/wiki/File:Modernphysicsfields.svg)*

Classical Physics is the physics that we developed before discovering relativity and quantum mechanics. It typically covers both mechanical systems and electromagnetic systems. It is also [the physics that we read about historically](https://en.wikipedia.org/wiki/History_of_physics), which has its [roots in ancient astronomy](https://en.wikipedia.org/wiki/History_of_astronomy) and has existed across many different cultures. 

```{admonition} Wherever there were people, there was Classical Physics.
:class: note

You might have heard of the development of physics in the [Hellenistic age](https://en.wikipedia.org/wiki/Science_in_classical_antiquity#Hellenistic_age), when the Greeks used mathematics to study astronomical objects, or how [Newton's Laws of motion](https://en.wikipedia.org/wiki/Newton's_laws_of_motion) came to be. These are both examples of classical physics. 

But there are many more including [astronomical analyses in Sub-Saharan Africa](https://www.science.org/doi/10.1126/science.200.4343.766) in 300 BCE, massive [scientific expansion in China](https://en.wikipedia.org/wiki/Science_and_technology_of_the_Song_dynasty) during the Song dynasty, and studies that pushed the fields of optics, mechanics, and astronomy in the [Islamic Golden Age](https://en.wikipedia.org/wiki/Islamic_Golden_Age). 

While we do not often present it, much to the detriment of our own field, [physics and astronomy were a large part of indigenous cultures](https://en.wikipedia.org/wiki/Indigenous_astronomy) across the world including in what become the United States. 
```

+++

## Classical Mechanics

In this course we use Newtonian mechanics for motion at speeds much smaller than the speed of light, in weak gravitational fields, and on scales where quantum effects are negligible. The forces can have many origins. A charged bead moving between electrodes is a mechanics problem even when the dominant force is electric.

A model specifies a **state** and a **rule for updating it**. For a point mass, the state usually consists of position and velocity. Newton's second law supplies the acceleration once we know the forces. In the next chapter we will use this rule to generate the successive frames ourselves.

+++

## Applications of Classical Mechanics

While it might appear there's little room for using Classical Mechanics in research or in industry now, it turns out there's tons of room. It is still the physics that enables us to understand fluid systems, nonlinear mechanical effects, continuum mechanics, animal locomotion, and many other systems. Below are several examples of how Classical Mechanics is used in research and industry. We encourage to watch these videos as they demonstrate how the physics we will learn in class is really central to continuing to understand nature.

+++


### Fluid Mechanics at LANL (6 minute video)

[Researchers at Los Alamos National Lab](https://www.lanl.gov/org/ddste/aldsc/theoretical/fluid-dynamics-solid-mechanics/index.php) do a variety of research using fluid mechanics models.


[![Thumbnail for a video about fluid mechanics at Los Alamos](../images/notes/unit1/fluid-mechanics-at-los-alamos.avif)](https://youtube.com/watch?v=myuD81326_o)

Source: <https://www.youtube.com/watch?v=myuD81326_o>

+++

### Biologically-Inspired Robotics (2 minute video)

A [research lab at Georgia Tech](https://crablab.gatech.edu/) uses Classical Mechanics to model the motion of animals and then uses that information to build robots that can move like animals.

[![Thumbnail for a video about snake-inspired robotics](../images/notes/unit1/snake-inspired-robotics.avif)](https://youtube.com/watch?v=Qme07fA3Fj4)

Source: <https://www.youtube.com/watch?v=Qme07fA3Fj4>

+++

## Classical Mechanics in this Class

Classical mechanics is a topic which has been taught intensively over
several centuries. It is, with its many variants and ways of
presenting the educational material, normally the first physics
course many of us meet and it lays the foundation for further physics
studies. Many of the equations and ways of reasoning about the
underlying laws of motion and pertinent forces, shape our approaches and understanding
of the scientific method and discourse, as well as the way we develop our insights
and deeper understanding about physical systems.


There are a wealth of
well-tested (from both a physics point of view and a pedagogical
standpoint) exercises and problems which can be solved
analytically. However, many of these problems represent idealized and
less realistic situations. The large majority of these problems are
solved by paper and pencil and are traditionally aimed
at what we normally refer to as continuous models from which we may find an analytical solution. As a consequence,
when teaching mechanics, it implies that we can rarely venture beyond an idealized case
in order to develop our understandings and insights about the
underlying forces and laws of motion.

On the other hand, numerical algorithms call for approximate discrete
models and much of the development of methods for continuous models
are nowadays being replaced by methods for discrete models in science and
industry, simply because **much larger classes of problems can be addressed** with discrete models, often by simpler and more
generic methodologies. For example, [numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) is an enormously important tool in physics, and it is a method that is based on discrete models.

### Analytical and Numerical Models Complement Each Other

As we will this semester, when properly scaling the equations at hand,
discrete models open up for more advanced abstractions and the possibility to
study real life systems, with the added bonus that we can explore and
deepen our basic understanding of various physical systems

Analytical solutions are as important as before. In addition, such
solutions provide us with invaluable benchmarks and tests for our
discrete models. Such benchmarks, as we will see, allow us
to discuss possible sources of errors and their behaviors. And
finally, since most of our models are based on various algorithms from
numerical mathematics, we have a unique opportunity to gain a deeper
understanding of the mathematical approaches we are using.

### Computing is an Essential Tool for Physics

With computing and data science as important elements in essentially
all aspects of a modern society, we could then try to define Computing as
**solving scientific problems using all possible tools, including
symbolic computing, computers and numerical algorithms, and analytical
paper and pencil solutions**.
Computing provides us with the tools to develop our own understanding of the scientific method by enhancing algorithmic thinking.

The way we will teach this course reflects
this definition of computing. The course contains both classical paper
and pencil exercises as well as computational projects and exercises. The
hope is that this will allow you to explore the physics of systems
governed by the degrees of freedom of classical mechanics at a deeper
level, and that these insights about the scientific method will help
you to develop a better understanding of how the underlying forces and
equations of motion and how they impact a given system. Furthermore, by introducing various numerical methods
via computational projects and exercises, we aim at developing your competences and skills about these topics.

These competences will enable you to

- understand how algorithms are used to solve mathematical problems,

- derive, verify, and implement algorithms,

- understand what can go wrong with algorithms,

- use these algorithms to construct reproducible scientific outcomes and to engage in science in ethical ways, and

- think algorithmically for the purposes of gaining deeper insights about scientific problems.

All these elements are central for maturing and gaining a better understanding of the modern scientific process _per se_.

### What to record in your notebook

Return to the ball in the opening sketch. Write one sentence for each of the following questions.

1. **What did you measure?** Give the frame interval and the distance scale.
2. **What did you assume?** Name one influence you chose to neglect.
3. **What do you predict?** Give the position of the ball five frames later, with units.
4. **What could change your mind?** Describe a pattern in the next five frames that would make you revise the model.

Keep these four questions beside your first simulation. When a prediction misses the observation, you will have a record of the choices that led to it.

+++

## How do we formulate Classical Mechanics?

In the past, you have learned about [Newton's Laws of Motion](https://en.wikipedia.org/wiki/Newton%27s_laws_of_motion). These laws are the foundation of classical mechanics. They are used to describe the motion of objects in the universe. In this course, we will use these laws to describe the motion of particles and rigid bodies. As we progress, we will learn other formulations of classical mechanics, such as the [Lagrangian](https://en.wikipedia.org/wiki/Lagrangian_mechanics) and [Hamiltonian](https://en.wikipedia.org/wiki/Hamiltonian_mechanics) reformulations.

Newton's Laws of Motion are a vector formulation of classical mechanics. The laws are as follows:
1. **First Law**: An object at rest will remain at rest, and an object in motion will remain in motion at a constant velocity unless acted upon by an external force.
2. **Second Law**: The acceleration of an object is directly proportional to the net force acting on it and inversely proportional to its mass. The direction of the acceleration is in the direction of the net force.
3. **Third Law**: For every action, there is an equal and opposite reaction.

These are the classic laws of motion that you have learned in other courses. How we formulate these laws mathematically is the subject of this course.

## Newton's Second Law

[Newton's Second Law](https://en.wikipedia.org/wiki/Newton%27s_laws_of_motion#Newton's_second_law) provides the mathematical foundation for classical mechanics. It provides a vector relationship between the net force acting on an object and its acceleration. The law is given by the equation:

$$\vec{F}_{net} = m\vec{a}$$

where $\vec{F}_{net}$ is the net force acting on the object, $m$ is the mass of the object, and $\vec{a}$ is the acceleration of the object. This equation is a vector equation, meaning that it must be satisfied in each direction. 

$$\begin{aligned}
F_{net,x} &= m a_x \\
F_{net,y} &= m a_y \\
F_{net,z} &= m a_z
\end{aligned}$$

Each push in a Cartesian direction results in a proportional response -- an acceleration in the same direction of the net push. Let's go through a common example to illustrate this relationship.

+++

### Example: A Block on an Inclined Ramp

Consider the box (mass, $m$) above on an inclined ramp (angle, $\theta$). The box is at rest subject to static friction, $\mu_s$. _What angle of inclination will cause the box to start sliding down the ramp?_

We start by drawing the [Free Body Diagram](https://en.wikipedia.org/wiki/Free_body_diagram) (FBD) of the box. 

![Free Body Diagram of Box on a Inclined Ramp; the arrows label the direction of forces acting on the box](../images/notes/unit1/box_fbd.png)

The FBD is a diagram that shows all the forces acting on the object. In this case, the forces acting on the box are:
- The force of gravity, $mg$, acting downwards.
- The force due to the ramp, which is both perpendicular to the ramp surface (normal) and parallel to it (friction).

We tilt our coordinate system to align with the ramp. This makes the normal force, $N$, act in the $y$-direction and the frictional force, $f$, act in the $x$-direction. The force of gravity is split into two components: $mg\sin(\theta)$ and $mg\cos(\theta)$.

The net force acting on the box is the sum of the forces acting on it, and is zero up to the point where the box starts sliding. At this point, the frictional force is at its maximum value, $\mu_s N$. Taking the sum of the forces acting on the box in each direction we have:

$$\vec{F}_{net} = \vec{f} + \vec{N} + \vec{F}_{gravity} = 0$$

$$\sum F_{x,i} = f - mg\sin(\theta) = 0$$
$$\sum F_{y,i} = N - mg\cos(\theta) = 0$$

Thus, 

$$f = mg\sin(\theta)$$
$$N = mg\cos(\theta)$$

At the point where the box starts sliding, the frictional force is at its maximum value, $\mu_s N$. Thus, the box starts sliding when:

$$f = \mu_s N$$

Substituting the expressions for $f$ and $N$ into the equation above, we have:

$$mg\sin(\theta) = \mu_s mg\cos(\theta)$$

Solving for $\theta$:

$$\tan(\theta) = \mu_s$$
$$\theta = \tan^{-1}(\mu_s)$$

Thus, the box starts sliding when the angle of inclination is equal to the arctangent of the coefficient of static friction. 

```{admonition} Check
We can check this with some numbers. Steel as a static friction coefficient of about 0.16, and rubber is closer to 0.8. Thus, the angle of inclinations for steel and rubber are:

$$\theta_{steel} = \tan^{-1}(0.16) \approx 9^\circ$$
$$\theta_{rubber} = \tan^{-1}(0.8) \approx 39^\circ$$

It seems quite reasonable that rubber would have a higher angle of inclination before sliding than steel.
```

The relationship $\theta = \tan^{-1}(\mu_s)$ holds for any coefficient of static friction. The plot below shows how the critical sliding angle grows with $\mu_s$, with the steel and rubber examples marked.

```{code-cell} ipython3
import numpy as np
import matplotlib.pyplot as plt
plt.style.use('seaborn-v0_8-colorblind')

mu_s = np.linspace(0, 1.2, 200)
theta_deg = np.degrees(np.arctan(mu_s))

fig, ax = plt.subplots(figsize=(6, 4))
ax.plot(mu_s, theta_deg, 'C0-', lw=2)
ax.plot(0.16, np.degrees(np.arctan(0.16)), 'ko', label='Steel ($\\mu_s=0.16$)')
ax.plot(0.8, np.degrees(np.arctan(0.8)), 'ks', label='Rubber ($\\mu_s=0.8$)')
ax.set_xlabel(r'Coefficient of static friction, $\mu_s$')
ax.set_ylabel(r'Critical angle, $\theta$ (degrees)')
ax.set_title('Ramp Angle at Which Sliding Begins')
ax.legend()
ax.grid(True)
plt.tight_layout()
plt.show()
```

```{tip}
A few things to note about this problem:
1. This was a static problem, such that $\vec{F}_{net} = 0$.
2. We rotated our coordinate system to align with the ramp. This is a common technique in classical mechanics to simplify the problem.
3. We still used Cartesian coordinates to solve the problem. This is because the forces could be easily decomposed in the titled coordinate system.
```

Let's work an example that is dynamic, where the net force is not zero.

+++

### Example: Falling Object in One Dimension

Consider an object of mass $m$ falling, but it is subject to air resistance. The free body diagram of the object shows that the forces acting on the object are:
- The force of gravity/weight, $W=mg$, acting downwards.
- The force due to air resistance, $F_{air}$, acting upwards.

![Free Body Diagram of Falling Object; the arrows label the direction of forces acting on the object](../images/notes/unit1/falling_object.png)

Here we have chosen positive $y$ to be the downward direction. We want to predict the motion ($a$, $v$, $y$) of the object as a function of time. This is a very common problem for classical mechanics.

#### Air Drag?

First, we notice that we do not know the force due to [air resistance](https://en.wikipedia.org/wiki/Drag_(physics)). We do know that the force is related to the velocity of the object. So let's start by writing the air resistance force as a function of velocity:

$$F_{air} = F(v)$$

where $F(v)$ is some function of velocity. 

#### Taylor Series Expansion

Because we are modeling low-speed motion, we can approximate the drag law near $v=0$ using a [Taylor Series](https://en.wikipedia.org/wiki/Taylor_series). Classical mechanics itself does not require objects to move slowly. In general, the Taylor Series of a function $f(x)$ about a point $a$ is given by:

$$f(x) = \sum_{n=0}^{\infty} \frac{f^{(n)}(a)}{n!}(x-a)^n$$

where $f^{(n)}(a)$ is the $n$-th derivative of $f(x)$ evaluated at $x=a$. We can write the first few terms out,

$$f(x) = f(a) + f'(a)(x-a) + \frac{f''(a)}{2!}(x-a)^2 + \frac{f'''(a)}{3!}(x-a)^3 + \ldots$$

Because we know that the object is moving slowly, we can expand the function $F(v)$ about $v=0$:

$$F(v) = F(0) + F'(0)v + \frac{F''(0)}{2!}v^2 + \ldots$$

We can assume that the first term is zero, $F(0)=0$, because there is no air resistance when the object is at rest. Thus, the force due to air resistance is approximately:

$$F(v) \approx F'(0)v + \frac{F''(0)}{2!}v^2$$

We call the first term the **linear drag** term and the second term the **quadratic drag** term. The linear drag term is proportional to the velocity of the object, and the quadratic drag term is proportional to the square of the velocity of the object. We also typically replace the evaluated derivatives with constants, $b$ and $c$ -- because they are constants that depend on the object and the fluid it is moving through. And thus,

For a signed one-dimensional velocity, the resistive force must oppose the motion. A common model is $F_{air}=b v+c|v|v$ when positive $y$ is downward; if $F_{air}$ denotes only the upward resistance magnitude, the simpler $bv+cv^2$ applies for $v\ge 0$.

The plot below shows a representative nonlinear drag force alongside its Taylor approximations. Keeping only the linear term matches well near $v=0$, but adding the quadratic term extends the range over which the approximation stays accurate.

```{code-cell} ipython3
import numpy as np
import matplotlib.pyplot as plt
plt.style.use('seaborn-v0_8-colorblind')

v = np.linspace(0, 15, 200)
F_true = 0.4 * v + 0.15 * v**2 + 0.02 * v**3
F_linear = 0.4 * v
F_quadratic = 0.4 * v + 0.15 * v**2

fig, ax = plt.subplots(figsize=(6, 4))
ax.plot(v, F_true, 'k-', lw=2, label='"True" drag force $F(v)$')
ax.plot(v, F_linear, '--', label='Linear term only')
ax.plot(v, F_quadratic, '-.', label='Linear + quadratic terms')
ax.set_xlabel('Speed, $v$ (m/s)')
ax.set_ylabel('Drag force, $F_{air}$ (N)')
ax.set_title('Taylor Approximation of a Nonlinear Drag Force')
ax.legend()
ax.grid(True)
plt.tight_layout()
plt.show()
```

+++


#### Back to Newton's Second Law

In the $y$-direction, the net force acting on the object is:

$$F_y = W - F_{air} = mg - bv - cv^2$$

And thus, the acceleration of the object is:

$$a = g - \frac{b}{m}v - \frac{c}{m}v^2$$

This [differential equation](https://en.wikipedia.org/wiki/Differential_equation) can be written in a variety of ways. One common way is to write the equation as a [second-order differential equation](https://math.libretexts.org/Bookshelves/Differential_Equations/Introduction_to_Partial_Differential_Equations_(Herman)/12:_B_-_Ordinary_Differential_Equations_Review/12.02:_Second_Order_Linear_Differential_Equations). 

$$\frac{d^2y}{dt^2} = g - \frac{b}{m}\frac{dy}{dt} - \frac{c}{m}\left(\frac{dy}{dt}\right)^2$$

Note that this is a nonlinear differential equation (i.e., there's a $(d^ny/dt^n)^m$ term where $m > 1$), which are notoriously difficult to solve in general. We can write it using the dot notation for derivatives (i.e., $\dot{y} = dy/dt$, $\ddot{y} = d^2y/dt^2$):

$$\ddot{y} = g - \frac{b}{m}\dot{y} - \frac{c}{m}\dot{y}^2$$

We can also use the velocity as the independent variable, $v = \dot{y}$. Both equations below are equivalent:

$$\frac{dv}{dt} = g - \frac{b}{m}v - \frac{c}{m}v^2$$
$$\dot{v} = g - \frac{b}{m}v - \frac{c}{m}v^2$$

```{tip}
A few things to note:
1. This is a dynamic one-dimensional problem, such that $\vec{F}_{net} \neq 0$.
2. This is a nonlinear problem, such that the acceleration is a function of the velocity of the object.
3. We are stuck with a differential equation that we need to solve, and don't have a simple algebraic solution (e.g., a simple antiderivative).
```

**How do we solve this equation to find the motion of the object as a function of time?**  We will come back to this, but solving differential equations is the primary tool of classical mechanics. We will learn how to solve these equations analytically and numerically in this course.

+++

(summary-01)=
## Summary

```{important} Key takeaways
Only forces exerted by objects outside the chosen system enter its net external force. For a particle of constant mass, $\vec a=\vec F_{\rm net}/m$.
```

```{exercise} Check your understanding
:label: ex:01:forces

A crate slides east while a rope pulls it west. Friction is negligible. Which way does the crate accelerate?
```

```{solution} ex:01:forces
:label: sol:01:forces
:class: dropdown

West. The floor balances the weight, leaving the rope as the only horizontal force. The crate slows while it still moves east.
```

(check-01)=
## Before you move on

Draw the force diagram behind one update of your model.

Next · [Computing and Mathematical Tools](ch-02-computing-and-mathematics.md)
