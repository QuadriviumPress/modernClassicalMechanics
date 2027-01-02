---
downloads:
  - file: ../exports/ch-05-work-and-energy.pdf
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
short_title: "5. Work and Energy"
label: ch-05
numbering:
  enumerator: "5.%s"
  heading_1: true
---

# Work and Energy

+++ { "tags": ["no-pdf"] }

[Chapter summary](#summary-05) · [Problem set 4](../problems/set-04.md) · [Before you move on](#check-05)

+++

```{note} Learning objectives
Relate net work to kinetic energy and use potential energy to calculate work along a conservative path.
```

```{tip} As you read
:class: qp-chapter

Plot kinetic and potential energy together. Check whether their sum drifts as you reduce the time step.
```

+++

## Where did the extra energy come from?

A 1 kg cart on a frictionless track is attached to a spring with $k=1$ N/m. Pull the cart 1 m from equilibrium and release it. Its initial energy is $\tfrac12 kx^2=0.5$ J. When the cart first crosses equilibrium all that energy should be kinetic.

Try one forward Euler step of $0.1$ s. With $\dot x=v$ and $\dot v=-x$ in these units, the new state is $x=1$ m and $v=-0.1$ m/s. Compute the new energy. Predict what will happen over several cycles.

```{code-cell} ipython3
import numpy as np
import matplotlib.pyplot as plt

dt = 0.05
times = np.arange(0, 20, dt)
fig, ax = plt.subplots(figsize=(6, 3.5))
for method in ["Forward Euler", "Euler-Cromer"]:
    x, v = 1.0, 0.0
    energy = []
    for t in times:
        energy.append(0.5 * (x**2 + v**2))
        new_v = v - x * dt
        x += dt * (v if method == "Forward Euler" else new_v)
        v = new_v
    ax.plot(times, energy, label=method)
ax.axhline(0.5, color="black", linestyle=":", label="Exact energy")
ax.set(xlabel="Time (s)", ylabel="Mechanical energy (J)")
ax.legend()
plt.tight_layout()
plt.show()
```

**Explain the drift.** Expand $(x+v\Delta t)^2+(v-x\Delta t)^2$. The cross terms cancel, leaving a factor of $1+(\Delta t)^2$ multiplying the old sum of squares in these units. Every forward Euler step adds energy. Euler–Cromer uses the updated velocity for position and gives a bounded oscillation in energy at this step size.

Halve the step while keeping the duration fixed. Record the largest deviation from 0.5 J for each method. What evidence would you want before concluding that something was pushing the cart?

## Draw the system boundary

For the cart alone, the spring does work. For the cart and spring together, the same interaction transfers energy between kinetic and elastic forms. If the track exerts friction, include the thermal energy of the contacting surfaces when accounting for the lost mechanical energy.

## Conservation of Energy

[Energy](https://en.wikipedia.org/wiki/Energy) is a central concept of science. It is also a very challenging conceptual idea. Physicists are known to say things like, 

> *"I can't tell you what energy is, but I can tell you how to calculate it."*

Richard Feynman is known to have had a disdain for the wildly different units of energy that we use in physics.

### Feynman on the units of energy (2 minute video)

[![Feynman on the units of energy](../images/notes/unit5/feynman-on-units-of-energy.avif)](https://youtube.com/watch?v=roX2NXDUTsM)

Feynman is quoted as saying: 
> *"It is important to realize that in physics today, we have no knowledge of what energy is."*

Energy is a number, a quantity, that when we compute it, we find it stays the same before and after a process - so long as we account for all the interactions and uses in that case. 

The total energy of an isolated system is constant. This is a very powerful idea, but it is not always easy to apply.

$$\dfrac{dE}{dt} = 0$$

If this equation holds between any two states of a system, we say that energy is conserved. A simpler statement is thus,

$$E_{before} = E_{after}$$

## Energy is a challenging concept

To frame how interesting and complex energy can be, consider this video from Veritasium:

### How do we get light from a circuit when we close a switch? (14 minute video)

[![The Big Misconception About Electricity](../images/notes/unit5/misconception-about-electricity.avif)](https://youtube.com/watch?v=bHIhgxav9LY)

There a many potential forms of energy and lots of processes that convert energy from one form to another. Below is a table of some common forms in physics. In addition, we have listed subsets of these forms that are often useful to distinguish. We will do analyses that include most of these forms.

| **Main Form of Energy** | **Narrower Distinction** | **Description**                                     |
|---------------------|----------------------|-------------------------------------------------|
|   Kinetic Energy    |                      | Energy of macroscopic motion                    |
|                     | Translational        | Energy due to point particle translation        |
|                     | Rotational           | Energy due to rotation                          |
|                     | Vibrational          | Energy due to vibration                         |
|   Potential Energy  |                      | Energy due to position                          |
|                     | Gravitational        | Energy due to position in a gravitational field |
|                     | Elastic              | Energy due to deformation of an elastic object  |
|                     | Electric             | Energy due to position in an electric field     |
|   Internal Energy   |                      | Energy due to microscopic motion                |

+++




## The Point Particle

Critical to the understanding of energy is that it is a property of a system. A system can consist of a single object or be made of many different objects. In the case of modeling the motion of a single object, we often introduce the concept of a [point mass](https://en.wikipedia.org/wiki/Point_mass) or [point particle](https://en.wikipedia.org/wiki/Point_particle). A point mass is an idealized object that has mass but no size or shape. It has no internal structure and thus no internal energy. It is a useful abstraction for modeling the motion of objects in classical mechanics.

### Point Particle and Real Models (6 minute video)

The video below is from an introductory physics course at Georgia Tech. It covers the important aspects of a point particle and how we miss some of the details when we focus exclusively on the point particle model.

[![Point Particle and Real Models](../images/notes/unit5/point-particle-and-real-models.avif)](https://www.youtube.com/watch?v=fbiNKrqVajM)

### Kinetic Energy of a Point Mass

In that case of a point particle, we often focus on the kinetic energy of the object. The classical kinetic energy of a point mass is given by the equation:

$$K = \frac{1}{2}mv^2$$

where $m$ is the mass of the object and $v$ is its velocity. The kinetic energy of a point mass is a scalar quantity, which as we will learn is much easier to work with than a vector quantity. 

However, we can loose some information by moving to an energy-only framework; we typically focus on the behavior before and after a process and not the details of the process itself when using energy conservation. 

### Work 

Work is a concept closely related to energy, it describes the transfer of energy from one system to another. Our definition of work is macroscopic and thus will not be related to temperature. Increases in temperature are related to internal energy, and thus the microscopic motion of the particles in a system. As we consider a point particle moving from one location to another under a given force, we can define the work done by that force as:

$$W = \int_{x_i}^{x_f} F(x) dx$$

where $F(x)$ is the one-dimensional force acting on the particle between locations $x_i$ and $x_f$. More generally, if there is a position dependent force, we can write the work done by that force as:

$$W = \int_{C} \vec{F} \cdot d\vec{l}$$

where $C$ is the path taken by the particle and $d\vec{l}$ is a differential displacement vector along that path. 

### Work-Energy Theorem

The work-energy theorem show the relationship between work and the change in kinetic energy of a point mass. The work done on a point mass is equal to the change in its kinetic energy:

$$W = \Delta K = K_f - K_i$$

+++

## Conservation of Momentum and Angular Momentum

[Linear Momentum](https://en.wikipedia.org/wiki/Momentum) is a vector quantity that describes the motion of an object. It is defined as the product of an object's mass and its velocity:

$$\vec{p} = m\vec{v}$$

[Angular Momentum](https://en.wikipedia.org/wiki/Angular_momentum) is a vector quantity that describes the rotational motion of an object. It is defined as the cross product of the position vector and the momentum vector:

$$\vec{L} = \vec{r} \times \vec{p}$$

These two other conservation laws are vector conservation laws. That is, they hold in each direction. Much like the definition of conservation of energy, we can start with the time derivatives of both momentum and angular momentum.

$$\dfrac{d\vec{p}}{dt} = 0$$

$$\dfrac{d\vec{L}}{dt} = 0$$

As before, we can take small steps in time and write the change in momentum and angular momentum as:

$$\Delta \vec{p} = 0 $$

$$\Delta \vec{L} = 0$$

And thus, we see that each component is conserved. For momentum,

$$\langle \Delta p_x, \Delta p_y, \Delta p_z \rangle = 0$$

$$\Delta p_x = 0 \qquad \Delta p_y = 0 \qquad \Delta p_z = 0$$

$$p_{x,i} = p_{x,f} \qquad p_{y,i} = p_{y,f} \qquad p_{z,i} = p_{z,f}$$

If the linear momentum is conserved in each direction, then the total linear momentum is conserved. The linear momentum will be the same before and after a process. For angular momentum, we find,

$$\langle \Delta L_x, \Delta L_y, \Delta L_z \rangle = 0$$

$$\Delta L_x = 0 \qquad \Delta L_y = 0 \qquad \Delta L_z = 0$$

$$L_{x,i} = L_{x,f} \qquad L_{y,i} = L_{y,f} \qquad L_{z,i} = L_{z,f}$$

If the angular momentum is conserved in each direction, then the total angular momentum is conserved. The angular momentum will be the same before and after a process.

After we get a handle on energy, we will return to momentum and angular momentum.

+++

One expression of a conservation law is the [conservation of energy](https://en.wikipedia.org/wiki/Conservation_of_energy). For an isolated and closed system, the total energy is conserved. That is, before and after any process, we can account for all the energy in the system and it is the same. More generally, conservation of energy accounts for the energy "lost" to the surroundings. All of the changes to the system must be accounted for in changes the surroundings. 

For a given choice of system that interacts with its surroundings, the change in energy of the system is equal to the work done on the system and any heat exchanged with the surroundings. This is a statement of the [first law of thermodynamics](https://en.wikipedia.org/wiki/First_law_of_thermodynamics). We can write that statement mathematically as:

$$\Delta E_{\text{system}} = W + Q$$


where $\Delta E_{\text{system}}$ is the change in energy of the system, $W$ is the work done on the system, and $Q$ is the heat exchanged with the surroundings.

:::{admonition} Sign conventions
:class: warning

Note that the signs of the work done and heat exchanged are important. But we can remember them by asking if the system is going to increase its energy. 

If we add energy into the system by heating it, then $Q$ is positive because $\Delta E_{\text{system}}$ is positive. If the remove energy from the system through an exchange of heat, then $Q$ is negative.

If the system does work on the surroundings, for example, by exerting a force on an external object over some displacement, then $W$ is negative because $\Delta E_{\text{system}}$ is negative. If instead the surroundings do work on the system, then $W$ is positive.

:::

We can rewrite this energy equation as an update equation for the energy of the system:

$$E_{\text{system,f}} = E_{\text{system,i}} + W + Q$$

From this equation, we can see that the final state of the system's energy is determined by the sum of its initial energy, the work done on the system, and the heat exchanged with the surroundings.

+++

## The Work-Energy Theorem

We often model a system as a single object that interacts with its surroundings. In this case, it's often beneficial to select the object alone to be the system of interest. Then all of our work is to explain and predict the dynamics of the object.

This simplification allows us to employ a more specialized case of the general energy equation. We can write the work-energy theorem as:

$$\Delta E_{\text{object}} = W_{\text{net}}$$
where $\Delta E_{\text{object}}$ is the change in energy of the object and $W_{\text{net}}$ is the net work done on the object.

More specifically, we often focus only on the changes to the object's motion. This is because we use often use the model of a [point particle](https://en.wikipedia.org/wiki/Point_particle) to describe the object. In this case, the object has no internal structure and thus no internal energy. The only energy we need to consider is the object's kinetic energy, $K$. 

:::{admonition} Limitation of this model

The point particle model where we focus on the kinetic energy of an object is an obvious simplification. But it might not be so obvious how quickly it is to break down.

Consider pushing a block across the floor. The block is a point particle and we model it as such. It comes to a stop and we argue the block's kinetic energy was converted to heat in the floor. 

But what about the block itself? Would it's surface temperature increase? It does, but we don't account for it.

A useful account of these situations is [*Pseudowork and real work*, American Journal of Physics](https://pubs.aip.org/aapt/ajp/article-abstract/51/7/597/1052185/Pseudowork-and-real-work?redirectedFrom=fulltext), which discusses limitations of the point-particle model.
:::

+++

### Kinetic Energy

Our model of [kinetic energy](https://en.wikipedia.org/wiki/Kinetic_energy) stems from a [series of experiments dropping stones into clay](https://en.wikipedia.org/wiki/Willem_%27s_Gravesande). The depth of the hole made was proportional to the square of the impact speed.

Through many additional experiments we have quantified the kinetic energy of a point particle as:

$$K = \frac{1}{2}m\vec{v}\cdot\vec{v}.$$

We also use $T$ to represent kinetic energy, so you might see it written as:

$$T = \frac{1}{2}mv^2.$$

Note that this description of the kinetic energy is fully classical. It is the energy of motion in the limit that object moves much slower than the speed of light. We learned from [Einstein's special theory of relativity](https://en.wikipedia.org/wiki/Special_theory_of_relativity) that the total energy of an point particle is:

$$E_{tot} = \gamma mc^2,$$

where $\gamma$ is the [Lorentz factor](https://en.wikipedia.org/wiki/Lorentz_factor) and $c$ is the speed of light. The Lorentz factor is defined as:

$$\gamma = \frac{1}{\sqrt{1 - \frac{v^2}{c^2}}}.$$

Notice that if $v/c =0$ then,

$$\gamma = 1 \longrightarrow E_{tot} = mc^2.$$

We call this the "rest energy" of the object. It is the energy of the object when it is not moving, and it demonstrates the [mass-energy equivalence](https://en.wikipedia.org/wiki/Mass%E2%80%93energy_equivalence).

$$E_{rest} = mc^2.$$

The remaining energy of the object is the kinetic energy, $T$. We can write that as:

$$T = E_{tot} - E_{rest} = (\gamma - 1)mc^2.$$

We can take the limit that $v/c \ll 1$ and expand the Lorentz factor in a Taylor series to find that:

$$\gamma = 1 + \frac{1}{2}\frac{v^2}{c^2} + \ldots.$$

Then we find that the kinetic energy is:

$$T = \left(1 + \frac{1}{2}\frac{v^2}{c^2} + \ldots - 1\right)mc^2 = \frac{1}{2}mv^2 + \ldots.$$

We have recovered the classical expression for kinetic energy. The higher order terms in the expansion are negligible when $v/c \ll 1$.

+++

## Developing the Work-Energy Theorem

Let's start with our definition of the classical kinetic energy of a point particle:

$$T = \frac{1}{2}m\vec{v}\cdot\vec{v}.$$

We ask how does $T$ change with time? We take the time derivative of $T$:

$$\dfrac{dT}{dt} = \frac{1}{2}m\frac{d}{dt}\left(\vec{v}\cdot\vec{v}\right) = \frac{1}{2}m\left(\frac{d\vec{v}}{dt}\cdot\vec{v} + \vec{v}\cdot\frac{d\vec{v}}{dt}\right).$$

The last term can be combined because the dot product is commutative. We can factor out the $m/2$ and write:

$$\dfrac{dT}{dt} = \dfrac{m}{2}\left(2 \dfrac{d\vec{v}}{dt}\cdot\vec{v}\right) = m\left(\dfrac{d\vec{v}}{dt}\cdot\vec{v}\right).$$

Ok, in that expression is the net force on the object,

$$\vec{F}_{net} = m\dfrac{d\vec{v}}{dt}.$$

So that,

$$\dfrac{dT}{dt} = \vec{F}_{net}\cdot\vec{v}.$$

Now let's discretize the time derivative to make sense of this.

$$\dfrac{\Delta T}{\Delta t} = \vec{F}_{net}\cdot\vec{v}.$$

$$\Delta T = \vec{F}_{net}\cdot\vec{v}\Delta t.$$

That last term is the displacement of the object, $\Delta \vec{x} = \vec{v}\Delta t$. So we can write:

$$\Delta T = \vec{F}_{net}\cdot\Delta \vec{x}.$$

This is the work done on the object by the net force. We can write that as:

$$\Delta T = W_{\text{net}}.$$

+++

### Overall Effect of the Forces

Consider that we are looking at the changes in the object's motion over a longer period of space and time. This discrete model above helps us understand the relationship between the work done on the object and the change in its kinetic energy in a small interval, but what about the overall effect of the forces on the object?

Consider a discrete set of $n$ spatial intervals, $\Delta x_i$, where $i$ is the index of the interval. 

$$x = {x_0, x_1, x_2, \ldots, x_n}$$

At each of these spatial intervals, we experience a different net force, like in the figure below.

![Work done by a net force](../images/notes/unit5/discrete-force-intervals.png)

$$F_{net} = {F_{net,0}, F_{net,1}, F_{net,2}, \ldots, F_{net,n}}$$

The work done by this force is the change in kinetic energy of the object:

$$W_{\text{net}} = \sum_{i=0}^{n-1} F_{net,i}\Delta x_i = \Delta T.$$

$$W_{\text{net}} = K_f - K_i.$$

$$W_{\text{net}} = \dfrac{1}{2}m\vec{v}_f\cdot\vec{v}_f - \dfrac{1}{2}m\vec{v}_i\cdot\vec{v}_i.$$

Notice that in the limit that $n \rightarrow \infty$ and $\Delta x_i \rightarrow 0$, we have a continuous function of the net force. We can write that as:

$$\lim_{n \rightarrow \infty} \sum_{i=0}^{n-1} F_{net,i}\Delta x_i = \int_{x_0}^{x_n} F_{net}(x)dx.$$

Thus, in our continuous limit, we can write the work done by the net force as:

$$\Delta T = W_{\text{net}} = \int_{x_i}^{x_f} F_{net}(x)dx.$$

What about in more than one dimension?

+++

### Work done in more than one dimension

Consider a path $C$ that we have discretized into $n$ intervals. The object starts at $\vec{r}_0$ and ends at $\vec{r}_n$. Each interval is $\Delta \vec{r}_i$ and the net force is $\vec{F}_{net,i}$. The figure below shows the work done by the net force in each interval.

![Work done by a net force](../images/notes/unit5/path-integral-work.png)


The work done by the net force is:

$$W_{\text{net}} = \sum_{i=0}^{n-1} \vec{F}_{net,i}\cdot\Delta \vec{r}_i.$$

as $\Delta \vec{r}_i \rightarrow 0$ and $n \rightarrow \infty$, we have a continuous function of the net force. We can write that as:

$$W_{\text{net}} = \int_{C} \vec{F}_{net}\cdot d\vec{r}.$$

The work can be positive, if the force and displacement are in the same direction, or negative, if they are in opposite directions. It can also be zero, if the force is perpendicular to the displacement.

If the force is **always** perpendicular to the displacement, then the work done by the force is zero. This is because the dot product of two perpendicular vectors is zero. But what kind of motion is possible?

+++

## Example: The Simple Harmonic Oscillator

Consider, again, the humble [SHO](https://en.wikipedia.org/wiki/Harmonic_oscillator). If we have a horizontal spring mass system, we know we can write the force on the mass as:

$$F_s = -kx.$$

Let's allow the spring to move from $x_i$ to $x_f$, while the speed changes from $v_i$ to $v_f$. 

The change in kinetic energy is:

$$\Delta T = \dfrac{1}{2}mv_f^2 - \dfrac{1}{2}mv_i^2.$$

The work done by the spring is:

$$W_s = \int_{x_i}^{x_f} F_s dx = -\int_{x_i}^{x_f} kx dx = -\left[\dfrac{1}{2}kx^2\right]_{x_i}^{x_f} = -\left(\dfrac{1}{2}kx_f^2 - \dfrac{1}{2}kx_i^2\right).$$

Or more simply,

$$W_s = \dfrac{1}{2}k(x_i^2 - x_f^2).$$

The Work-Energy Theorem tells us that:

$$\Delta T = W_s.$$

$$\dfrac{1}{2}mv_f^2 - \dfrac{1}{2}mv_i^2 = \dfrac{1}{2}k(x_i^2 - x_f^2).$$

We can rearrange this to find the relationship between the states before and after the motion:

$$\dfrac{1}{2}mv_f^2 + \dfrac{1}{2}k x_f^2 = \dfrac{1}{2}mv_i^2 + \dfrac{1}{2}k x_i^2.$$

The first term on the left and right side are the energy due to motion. The second terms are some other energy, but taken together before and after the motion, they are the same. They are a constant. **This is a [conserved quantity](https://en.wikipedia.org/wiki/Mass%E2%80%93energy_equivalence#Conservation_of_mass_and_energy).** 

We call the second quantity the **potential energy** of the spring-mass system. It is the energy of the system due to its position, or it's "configuration". We define the potential energy of the spring as:

$$U_s = \dfrac{1}{2}kx^2.$$

We often use $V$ to represent potential energy, so you might see it written as:

$$V_s = \dfrac{1}{2}kx^2.$$

What we have discovered is that the total energy of the spring-mass system is:

$$E_{tot} = T + U_s = \dfrac{1}{2}mv^2 + \dfrac{1}{2}kx^2 = \text{constant}.$$

The plot below tracks $T$, $U_s$, and their sum over a couple of oscillation periods. Notice that kinetic and potential energy trade off with each other, but the total (dashed) stays flat.

```{code-cell} ipython3
import numpy as np
import matplotlib.pyplot as plt

plt.style.use('seaborn-v0_8-colorblind')

m, k = 1.0, 4.0
omega = np.sqrt(k / m)
x0, v0 = 1.0, 0.0

t = np.linspace(0, 2 * 2 * np.pi / omega, 400)
x = x0 * np.cos(omega * t)
v = -x0 * omega * np.sin(omega * t)

T = 0.5 * m * v**2
U = 0.5 * k * x**2
E = T + U

fig, ax = plt.subplots(figsize=(7, 5))
ax.plot(t, T, label='Kinetic energy, $T$')
ax.plot(t, U, label='Potential energy, $U_s$')
ax.plot(t, E, 'k--', label='Total energy, $E$')
ax.set_xlabel('Time, $t$')
ax.set_ylabel('Energy')
ax.set_title('Energy Exchange in the Spring-Mass SHO')
ax.legend()
ax.grid(True)
plt.tight_layout()
plt.show()
```

You have likely seen this previously in your study of the SHO. It is a very important result. But it is also the case that we don't always have a potential energy function.

We need to have a [conservative force](https://en.wikipedia.org/wiki/Conservative_force) to have a potential energy function. A conservative force is one where the work done by the force is independent of the path taken. Above, we assumed that in our calculations because the force was only dependent on the position of the object. That is a key feature of a conservative force.


+++

## Example: A Lattice Chain

A less obvious example that produces a potential energy function is a [lattice chain](https://en.wikipedia.org/wiki/Lattice_chain). Here we model an electron moving in 1D near but not too near a long chain of atoms. The picture below shows the model.

![Lattice chain model](../images/notes/unit5/lattice-chain.png)

Here the location of the particle and its initial velocity are zero. The force model for a chain of atoms in this arrangement is:

$$F(x) = -F_0 \sin \left(\dfrac{2\pi x}{b}\right)$$

where $b$ is the spacing between the atoms and $F_0$ is a constant.

We can again find the kinetic energy change and work done by the force:

$$\Delta T = \dfrac{1}{2}mv_f^2 - \dfrac{1}{2}mv_i^2 = \dfrac{1}{2}mv_f^2.$$

$$W = \int_{0}^{x_f} F(x) dx = -F_0 \int_{0}^{x_f} \sin \left(\dfrac{2\pi x}{b}\right) dx = -\left[-\dfrac{b}{2\pi}F_0 \cos \left(\dfrac{2\pi x}{b}\right)\right]_{0}^{x_f}$$

$$ = \dfrac{b}{2\pi}F_0 \left(\cos \left(\dfrac{2\pi x_f}{b}\right) - \cos \left(0\right)\right).$$

Using the Work-Energy Theorem, we can write:

$$\dfrac{1}{2}mv_f^2 = \dfrac{b}{2\pi}F_0 \left(\cos \left(\dfrac{2\pi x_f}{b}\right) - 1\right).$$

Thus, we can find the speed of the object at a given position:

The expression under the square root must be nonnegative for an allowed trajectory. In particular, the stated initial condition $x=0$, $v=0$ is an equilibrium, so the particle remains at rest unless it is perturbed. For a physically accessible displacement, use the energy relation above with an appropriate initial condition.

But more importantly, we can derive a potential energy function for the lattice chain. We can write:

$$U(x) = -\int F(x) dx = -\dfrac{b}{2\pi}F_0 \cos \left(\dfrac{2\pi x}{b}\right) + C.$$
where $C$ is a constant. We can choose $C$ so that $U(0) = 0$; only the difference in potential energy matter. Then we have:

$$U(x) = \dfrac{b}{2\pi}F_0 \left[1-\cos \left(\dfrac{2\pi x}{b}\right)\right].$$

The figure below shows the periodic force and the corresponding potential energy side by side; notice that the potential is minimized exactly where the force crosses zero going from positive to negative, consistent with $F=-dU/dx$.

```{code-cell} ipython3
import numpy as np
import matplotlib.pyplot as plt

plt.style.use('seaborn-v0_8-colorblind')

F0, b = 1.0, 1.0
x = np.linspace(0, 3 * b, 400)

F = -F0 * np.sin(2 * np.pi * x / b)
U = (b / (2 * np.pi)) * F0 * (1 - np.cos(2 * np.pi * x / b))

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(7, 7), sharex=True)
ax1.plot(x / b, F)
ax1.axhline(0, color='k', lw=1)
ax1.set_ylabel('Force, $F(x)$')
ax1.set_title('Lattice Chain Force and Potential Energy')
ax1.grid(True)

ax2.plot(x / b, U, color='C1')
ax2.set_xlabel('Position, $x/b$')
ax2.set_ylabel('Potential energy, $U(x)$')
ax2.grid(True)

plt.tight_layout()
plt.show()
```

This is just **another** conservative force.

+++

## Conservative Forces

These forces occur frequently enough in physics and their properties are so important that they deserve their own attention. There are a few key properties of conservative forces that we should note:

1. if the work is independent of the path taken, then the force is conservative.
2. if the work done by the force is zero for a closed path, then the force is conservative.
3. if the curl of the force is zero throughout a simply connected domain, then the force is conservative.

With the usual smoothness assumptions and a simply connected domain, these statements are equivalent. Without the domain assumption, zero curl alone need not imply a globally defined potential.

### Why do these imply each other?

Let's start with the curl of the force. The [curl](https://en.wikipedia.org/wiki/Curl) of a vector field is a measure of the rotation of the field. It is a [vector differential operator](https://en.wikipedia.org/wiki/Vector_calculus_operator). Operationally, taking the curl amounts to a cross product of the del operator with the vector field. The curl of a vector field $\vec{F}$ is defined as:

$$\nabla \times \vec{F} = \begin{vmatrix}\hat{i} & \hat{j} & \hat{k} \\ \partial_x & \partial_y & \partial_z \\ F_x & F_y & F_z \end{vmatrix} = \left(\dfrac{\partial F_z}{\partial y} - \dfrac{\partial F_y}{\partial z}\right)\hat{i} + \left(\dfrac{\partial F_x}{\partial z} - \dfrac{\partial F_z}{\partial x}\right)\hat{j} + \left(\dfrac{\partial F_y}{\partial x} - \dfrac{\partial F_x}{\partial y}\right)\hat{k}.$$

In the event that the curl vanishes, we know that each term in the curl is zero. In this case, we can investigate what this implies about other aspects of the force. We write [Stokes' theorem](https://en.wikipedia.org/wiki/Stokes%27_theorem) for the force as:

$$\iint_S (\nabla \times \vec{F})\cdot d\vec{S} = \oint_C \vec{F}\cdot d\vec{r}.$$

The left hand side is the integral of the curl of the force over some surface $S$ with boundary $C$. The right hand side is the line integral of the force around the boundary of the surface.  This theorem holds for any vector field with continuous first derivatives, so most of what we do.

Stokes's theorem tells us that for any choice of surface $S$ with boundary $C$, the line integral of the force around the boundary is equal to the integral of the curl of the force over the surface. If the curl vanishes, then the integral of the curl is zero. Thus, the line integral of the force around the boundary is zero.

$$\oint_C \vec{F}\cdot d\vec{r} = 0.$$

This is true for any closed path $C$. This is the second statement above.

We can equivalent write the integral of the force around a closed path as the work around a different path. The figure below shows these paths $C_1$ and $C_2$ that make up the first loop, and the paths $C_3$ and $C_4$ that make up the second loop. The work done by the force along each path is shown in the figure.

![Work done by a net force](../images/notes/unit5/closed-path-work.png)

We can take the integral of both paths and write:

$$\oint_C \vec{F}\cdot d\vec{r} = \int_{C_1} \vec{F}\cdot d\vec{r} + \int_{C_2} \vec{F}\cdot d\vec{r} = \int_{C_3} \vec{F}\cdot d\vec{r} + \int_{C_4} \vec{F}\cdot d\vec{r} = 0.$$

Because both paths are closed and start and return to the same point, we can know that each contribution on each part of the path is equal and opposite. Thus, we can write:

$$\int_{C_n} \vec{F}\cdot d\vec{r} = -\int_{C_m} \vec{F}\cdot d\vec{r}.$$

This holds for any $n$ and $m$ where they make a closed path $C$. This is the first statement above.

+++

## Summary of Results

We covered a lot fo ground. Let's remind ourselves of the key results.

The total energy of a system is the sum of the kinetic and potential energies:

$$E = T + V = K +U.$$

We use both $T$ and $K$ to represent kinetic energy, and both $U$ and $V$ to represent potential energy.

The conservation of energy is:

$$\dfrac{dE}{dt} = 0.$$

When all the forces are conservative, energy is conserved. Of course, we are limiting here to mechanical energy.

Conservative forces are those where the work done by the force is independent of the path taken. They have several key properties:

1. The forces are functions of position only $\vec{F}(\vec{r})$.
2. Their curl is zero: $\nabla \times \vec{F} = 0$.

We calculate the curl as:
$$\nabla \times \vec{F} = \begin{vmatrix}\hat{i} & \hat{j} & \hat{k} \\ \partial_x & \partial_y & \partial_z \\ F_x & F_y & F_z \end{vmatrix} = \left(\dfrac{\partial F_z}{\partial y} - \dfrac{\partial F_y}{\partial z}\right)\hat{i} + \left(\dfrac{\partial F_x}{\partial z} - \dfrac{\partial F_z}{\partial x}\right)\hat{j} + \left(\dfrac{\partial F_y}{\partial x} - \dfrac{\partial F_x}{\partial y}\right)\hat{k}.$$

3. The force is given by the negative gradient of the potential energy: $\vec{F} = -\nabla U$. This stems from the definition of the potential energy as the work done by the force.

We can calculate the gradient as:

$$\vec{F} = \langle F_x, F_y, F_z \rangle = -\nabla U = -\left(\dfrac{\partial U}{\partial x}\hat{i} + \dfrac{\partial U}{\partial y}\hat{j} + \dfrac{\partial U}{\partial z}\hat{k}\right).$$

4. The work done by a conservative force is path independent. We can write the work done by a conservative force as:

$$W = \int_{C} \vec{F}\cdot d\vec{r} = -\int_{C} \nabla U\cdot d\vec{r} = -\Delta U.$$

+++

(summary-05)=
## Summary

```{important} Key takeaways
Net work equals the change in kinetic energy. A conservative force does work $-\Delta U$, so only the endpoints matter for its contribution.
```

```{exercise} Check your understanding
:label: ex:05:work

A spring pulls a mass from $x=A$ through the origin to $x=-A$. How much work does the spring do over the whole trip?
```

```{solution} ex:05:work
:label: sol:05:work
:class: dropdown

Zero. The spring energy $kx^2/2$ is the same at both ends. Positive work on the way to the origin cancels negative work on the way out.
```

(check-05)=
## Before you move on

Plot kinetic and potential energy together. Which changes should cancel in a conservative model?

Next · [Linear and Angular Momentum](ch-06-momentum.md)
