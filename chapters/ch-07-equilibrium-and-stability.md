---
downloads:
  - file: ../exports/ch-07-equilibrium-and-stability.pdf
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
short_title: "7. Equilibrium and Stability"
label: ch-07
numbering:
  enumerator: "7.%s"
  heading_1: true
---

# Equilibrium and Stability

+++ { "tags": ["no-pdf"] }

[Chapter summary](#summary-07) · [Problem set 5](../problems/set-05.md) · [Testing stability by curvature](#worked-07) · [Before you move on](#check-07)

+++

```{note} Learning objectives
Locate equilibria from the slope of a potential and classify them using curvature or the nearby force.
```

```{tip} As you read
:class: qp-chapter

Sketch a potential well. Displace the particle slightly to either side and predict the force direction.
```

+++

## Will a displaced particle come back?

Move a bead a millimeter from the bottom of a smooth bowl and release it. Does it return to the bottom? Does it **stay** there? The two questions distinguish a restoring force from a mechanism that removes energy.

Consider a unit mass in the dimensionless potential

$$U(x)=\frac14(x^2-1)^2,\qquad F(x)=-U'(x)=x-x^3.$$

The force vanishes at $-1$, $0$ and $1$. Sketch the potential and mark the force direction on either side of each point. Compare the response to identical small displacements from the middle and right equilibria.

```{code-cell} ipython3
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

damping = 0.0
def motion(t, state):
    x, v = state
    return v, x - x**3 - damping * v

times = np.linspace(0, 15, 601)
fig, ax = plt.subplots(figsize=(6, 3.5))
for center in [0, 1]:
    result = solve_ivp(motion, (0, 15), [center + 0.05, 0],
                       t_eval=times, rtol=1e-9, atol=1e-11)
    ax.plot(times, result.y[0], label=f"Released at x = {center + 0.05}")
ax.set(xlabel="Time", ylabel="Position")
ax.legend()
plt.tight_layout()
plt.show()
```

**Repeat with damping.** Set the damping coefficient to $0.4$ and compare the late motion. Then release the particle at $-0.05$ instead of $0.05$. Which well does it enter?

Near $x=1$ the curvature is $U''(1)=2$. The local force is approximately $-2(x-1)$. Estimate the period of small undamped oscillations and compare it with the time between two peaks.

## The Simple Harmonic Oscillator Models Many Systems

You have used the simple harmonic oscillator frequently. 

There's a reason for that. 

It provides the simplest example of a system that exhibits periodic motion. It also is a system with one of the simplest energy landscapes -- a parabola; and it has a global stable equilibrium point at the bottom of the potential well.

```{code-cell} ipython3
import numpy as np
import matplotlib.pyplot as plt

plt.style.use('seaborn-v0_8-colorblind')

xi, omega = 1.0, 2.0
x = np.linspace(-2, 2, 400)
U = 0.5 * xi * omega**2 * x**2

fig, ax = plt.subplots(figsize=(7, 5))
ax.plot(x, U)
ax.plot(0, 0, 'C2*', markersize=20, label='Stable equilibrium')
ax.set_xlabel('$x$')
ax.set_ylabel('$U(x)$')
ax.set_title('The Parabolic Potential Well of the SHO')
ax.legend()
ax.grid(True)
plt.tight_layout()
plt.show()
```

There are many systems that we can transform into a simple harmonic oscillator. And it is not because the world is full of springs and masses. It is because the simple harmonic oscillator is a good model for many systems near their local equilibrium points. In fact, as you will see, it is the leading (non-constant) term in every Taylor expansion of a 1D potential energy function near a local minimum.

### Another SHO Example - A Pendulum

Consider a pendulum of mass $m$ and length $L$ that is displaced from the vertical by an angle $\theta$. We can show that the complete equation of motion (without drag) is:

$$mL\ddot{\theta} = - mg\sin \theta,$$

$$\ddot{\theta} = -\frac{g}{L}\sin \theta.$$

Typically we limit to small angles, so $\sin \theta \approx \theta$, and the equation becomes: 

$$\ddot{\theta} = -\frac{g}{L}\theta.$$

This is a second order differential equation that we have solved before. The general EOM for a simple harmonic oscillator is:

$$\ddot{x} = -\omega^2 x.$$

A general solution to this equation is:

$$x(t) = A\cos(\omega t + \phi),$$

where $A$ is the amplitude of the oscillation, $\omega$ is the angular frequency of the oscillation, and $\phi$ is the phase of the oscillation.

This model of an SHO works with many systems, not just pendulums. Here's some examples along with the equivalent natural oscillation frequency, $\omega^2$, for each system:

| System | Equation of motion | $\omega^2$ |
|--------|--------------------|------------|
| Mass-spring system | $m\ddot{x} = -kx$ | $k/m$ |
| Pendulum | $\ddot{\theta} = -\frac{g}{L}\theta$ | $g/L$ |
| LC circuit | $L\ddot{q} = -\frac{q}{C}$ | $1/LC$ |
| Water in a U-shaped tube | $\ddot{h} = -\frac{2g\rho A}{M} h$| $\frac{2g\rho A}{M}$ |

+++

### Stability of the SHO

Regardless of the choice of physical model, the SHO equation is the same second order differential equation, which we write in general as:

$$\frac{d^2 x}{dt^2} = -\omega^2 x$$

For a given system, this results in a potential energy that is proportional to the square of the variable $x$ (the "stretch") and to the square of the frequency $\omega$. The quadratic term is always non-negative, though the overall potential can be shifted by an additive constant so its minimum value need not be zero.

$$U(x) = \frac{1}{2} \xi \omega^2 x^2 + U_0$$

where $\xi$ is a positive constant (with units!) of proportionality. In the case of a mass on a spring, $\xi = m$. We can find the equilibrium points by setting taking the first derivative of the potential energy and setting it to zero.

$$\frac{dU}{dx} = \xi \omega^2 x = 0$$

This gives us the equilibrium point at $x = 0$. We might have expected this, as the potential energy is a parabola, and the minimum of a parabola is at the vertex. We can also determine the stability of this equilibrium point by looking at the second derivative of the potential energy, and evaluating it at the equilibrium point.

$$\frac{d^2U}{dx^2} = \xi \omega^2 > 0$$

This number is always positive, indicating that for an SHO, the equilibrium point is stable. This is a general result for the SHO, and it is true for all the systems listed above.

+++

## Stability and settling

The ideal spring has one equilibrium. Give it a small displacement and it stays nearby for all time. This is **stability**.

Add a force $-bv$ with $b>0$. Mechanical energy decreases at the rate $dE/dt=-bv^2$, and the oscillation dies away. Nearby states approach the equilibrium as time increases. This stronger property is **asymptotic stability**.

The double well adds a further question. How much energy does a particle starting at $x=1$ need to cross the barrier at $x=0$? Compare $U(0)-U(1)$ with its initial kinetic energy. With no damping, crossing the barrier requires energy strictly above its height.

+++

## Where are we going?

This work we are doing to understand equations of motion, stability, and equilibrium points is foundational. Some of the most exciting physics we see today is rooted in understanding how systems move away from equilibrium, and how they respond to external driving. [Chaos theory](https://en.wikipedia.org/wiki/Chaos_theory) is a field that has grown out of understanding how systems can be very sensitive to initial conditions, and how they can exhibit complex behavior. 

We will start to use these ideas in this chapter and the next as we build a set of additional tools like [phase space diagrams](https://en.wikipedia.org/wiki/Phase_space) and using asymptotic behavior to investigate and explain the behavior of physical systems. 

To introduce some of those initial ideas here are two videos from different physics perspectives on the topic of chaos.


### Veritasium - The Butterfly Effect and Chaotic Systems (13 minute video)

In this video, Derek Muller uses the typical example of the Butterfly Effect to introduce the idea of chaos theory. The philosophical aspects of the butterfly effect are interesting, but not real in any physical sense. Instead, it's a metaphor for the idea that small changes in initial conditions can lead to large changes in the system. Muller contrasts our understanding of determinism with uncertainty; he introduces the concepts of sensitivity to initial conditions and discusses the idea of an attractor. 

[![Chaos Theory](../images/notes/unit6/butterfly-effect-and-chaotic-systems.avif)](https://www.youtube.com/watch?v=fDek6cYijxI)

### University of Bristol - Chaos Theory and Randomness (8 minute video)

In this video, two researchers from the University of Bristol ([Jens Marklof](https://people.maths.bris.ac.uk/~majm/) and [Henna Koivusalo](https://people.maths.bris.ac.uk/~te20281/)) discuss the idea of chaos theory from a more mathematical perspective— reminding us of the differences between randomness and chaos. The overlap between physicists and mathematicians in the study of chaos is significant. One important contribution is [Dynamical systems](https://en.wikipedia.org/wiki/Dynamical_system), which is a mathematical framework that is used to study these behaviors. The researchers who do this work are mathematicians, physicists, engineers, and computer scientists. They do experiments, but they also do a lot of mathematical modeling.

[![Chaos Theory](../images/notes/unit6/chaos-theory-and-randomness.avif)](https://www.youtube.com/watch?v=5fRhasVmcUE)

+++

You have likely already heard of the concept of stability in other classes or contexts. The idea that something is "stable" is a well understood concept in everyday language, but here we mean to put some precision on the statement. 

* What do we mean by stable?
* And what forms of stability are there? 
* What are the implications of stability for the behavior of a system?

We will start this from the perspective of force and then relate it to the potential energy. Ultimately, we will develop a toolkit for understanding the stability of a system and how to analyze it.

Further, we will introduce the idea of [fixed points](https://en.wikipedia.org/wiki/Fixed_point_(mathematics)) and how they relate to stability. These fixed points, or equilibrium points, are the points where the system is at rest, or it would be if it were not disturbed. They are important to identify because they are the first concept in the larger narrative of stability. Later, we will see how systems can produce other structures like [limit cycles](https://en.wikipedia.org/wiki/Limit_cycle) and [chaotic attractors](https://en.wikipedia.org/wiki/Attractor). Indeed, in some cases, we can parameterize the system, by choosing a tuneable variable, to produce any of these structures.

+++

## What is an equilibrium point?

This might have an obvious answer to you if you think about a vertical pendulum. Obviously, the bottom of the swing has some special meaning, and it is the point that the pendulum will return to if it is not disturbed. As, surely, you can surmise, this is an equilibrium point for this system.

But what about the location at the top of the swing? The location directly opposite the bottom of the swing? It turns out that is also an equilibrium point. But there is something very different about these two points. 

The bottom of the swing is a stable equilibrium point, while the top of the swing is an unstable equilibrium point. This basic idea that we can identify points in the system where the system is at rest is a powerful concept. Moreover, we already have some intuition about the stability of these points; for example, the bottom of the swing is a lower potential energy state, while the top of the swing is a higher potential energy state.

+++

## How can we identify equilibrium points?

Starting from Newton's second law, we can write the equation of motion for a system. This equation will be a differential equation that describes how the system evolves in time. For the pendulum without a small angle approximation, we have the following equation of motion:

$$m L \ddot{\theta} = -m g \sin(\theta)$$

Where $m$ is the mass of the pendulum, $L$ is the length of the pendulum, $g$ is the acceleration due to gravity, and $\theta$ is the angle of the pendulum from the vertical; measured from the bottom of the swing.

To find the equilibrium points we search for the points where $\ddot{\theta} = 0$. This is the point where the system is at rest, or instantaneously at rest. In this case, we have:

$$0 = -g \sin(\theta),$$

$$\sin(\theta) = 0.$$

Now, we know that the angle theta here is measurable around the entire circles as we did not make the small angle approximation. Thus, we find that the equilibrium points are at:

$$\theta = 0\;\mathrm{and}\;\theta = \pi,$$

corresponding to the bottom and top of the swing, respectively. There are in fact an infinite number of equilibrium points for this system, but these are the only unique points. The others would correspond to multiple rotations around the circle.

### What is happening here? Where does energy come into play?

What we've done is use the equation of motion to find the points where the system is at rest. But we can also think of this in terms of the potential energy of the system. The strength of the potential energy view is that there's another representation of the system that can be used to understand the stability of the equilibrium points, namely the graph of the potential energy. We can use this energy landscape to help us see the stability of the equilibrium points.

The potential energy of the pendulum that we have been discussing is given by:

$$U(\theta) = -m g L \cos(\theta).$$

Let's graph this potential energy and see what it looks like.

```{code-cell} ipython3
import numpy as np
import matplotlib.pyplot as plt
%matplotlib inline

plt.style.use('seaborn-v0_8-colorblind')

theta = np.linspace(-np.pi, np.pi, 1000)
U = -9.8 * np.cos(theta)


fig = plt.figure(figsize=(8, 6))

plt.plot(theta, U)

plt.xlabel(r'$\theta$')
plt.ylabel(r'$U(\theta)$')

plt.xticks([-np.pi, -np.pi/2, 0, np.pi/2, np.pi],
           [r'$-\pi$', r'$-\pi/2$', r'$0$', r'$\pi/2$', r'$\pi$'])
plt.yticks([-10, -5, 0, 5, 10], ['-10', '-5',  '0', '5', '10'])

plt.title('Potential Energy of a Pendulum')

plt.grid()
plt.tight_layout()
plt.show()
```

We can see where the equilibrium points are by noticing they are the minima and maxima of the potential energy. In fact, these fixed points are the extrema of the potential energy. The bottom of the swing is a minimum, while the top of the swing is a maximum. This is a general property of fixed/equilibrium points that are derived from a potential energy function.

We also can see then how we might find these points by looking at the potential energy. Given a potential energy function, we can find the equilibrium points by finding the extrema of the potential energy. 

Let's return to the pendulum example. 

$$U(\theta) = -m g L \cos(\theta).$$

The first derivative of the potential energy is:

$$\frac{dU}{d\theta} = m g L \sin(\theta).$$

Setting this equal to zero, we find the equilibrium points:

$$\sin(\theta) = 0,$$

$$\theta = 0\;\mathrm{and}\;\theta = \pi.$$

This is the same result we found from the equation of motion. This approach is generally applicable to potential energy functions because the equation of motion is derived from the potential energy through it's gradient. In 1D,

$$m a = F = -\frac{dU}{dx}.$$

Or in 3D,

$$m \mathbf{a} = \mathbf{F} = -\nabla U.$$

In the case of the pendulum, we have:

$$m L^2 \ddot{\theta} = -\frac{dU}{d\theta},$$

$$m L^2 \ddot{\theta} = -m g L \sin(\theta),$$

$$m L \ddot{\theta} = -m g \sin(\theta).$$

+++

## How can we determine the stability of an equilibrium point?

Clearly from our intuition, the bottom of the swing is a stable equilibrium point, while the top of the swing is an unstable equilibrium point. But how can we determine this mathematically? We have found that the equilibrium points are at $\theta = 0$ and $\theta = \pi$. 

Let's plot the potential energy again and include the equilibrium points. We know which are stable and which are unstable, but let's see if we can determine this from the potential energy.

```{code-cell} ipython3
import numpy as np
import matplotlib.pyplot as plt
%matplotlib inline

plt.style.use('seaborn-v0_8-colorblind')

theta = np.linspace(-np.pi, np.pi, 1000)
U = -9.8 * np.cos(theta)


fig = plt.figure(figsize=(8, 6))

plt.plot(theta, U)
plt.plot(0, -9.8, 'C2*', label='stable', markersize=20)
plt.plot(-np.pi, 9.8, 'C3*', label='unstable', markersize=20)
plt.plot(+np.pi, 9.8, 'C3*', markersize=20)


plt.xlabel(r'$\theta$')
plt.ylabel(r'$U(\theta)$')

plt.xticks([-np.pi, -np.pi/2, 0, np.pi/2, np.pi],
           [r'$-\pi$', r'$-\pi/2$', r'$0$', r'$\pi/2$', r'$\pi$'])
plt.yticks([-10, -5, 0, 5, 10], ['-10', '-5',  '0', '5', '10'])

plt.title('Potential Energy of a Pendulum')
plt.legend()

plt.grid()
plt.tight_layout()
plt.show()
```

So it's clear that the equilibrium points are the extrema of the potential energy. We can determine their stability in the same way we identified them. We look at the local curvature of the potential energy at the equilibrium points. If we find that the second derivative of the potential energy is positive, then the equilibrium point is stable. If the second derivative is negative, then the equilibrium point is unstable.

Let's calculate the second derivative of the potential energy for the pendulum:

$$U(\theta) = -m g L \cos(\theta),$$

$$\frac{dU(\theta)}{d\theta} = m g L \sin(\theta),$$

$$\frac{d^2U(\theta)}{d\theta^2} = m g L \cos(\theta).$$

At the bottom of the swing, $\theta = 0$, we have:

$$\frac{d^2U(\theta = 0)}{d\theta^2} = m g L > 0.$$

At the top of the swing, $\theta = \pm\pi$, we have:

$$\frac{d^2U(\theta = \pm\pi)}{d\theta^2} = -m g L < 0.$$

Thus, we have confirmed that the bottom of the swing is a stable equilibrium point, while the top of the swing is an unstable equilibrium point.

We can see this same story in the pendulum's phase portrait, which plots $\dot\theta$ against $\theta$ for many trajectories at once. Trajectories that stay near $\theta=0$ form closed loops (libration) around the stable equilibrium, while trajectories with enough energy sweep past $\theta=\pm\pi$ and keep going (rotation) -- the unstable equilibrium never traps a nearby orbit.

```{code-cell} ipython3
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

plt.style.use('seaborn-v0_8-colorblind')

g_over_L = 9.8

def pendulum(t, state):
    theta, omega = state
    return [omega, -g_over_L * np.sin(theta)]

fig, ax = plt.subplots(figsize=(7, 6))

for theta0 in [0.5, 1.5, 2.5, 3.05]:
    sol = solve_ivp(pendulum, [0, 6], [theta0, 0], t_eval=np.linspace(0, 6, 600))
    ax.plot(sol.y[0], sol.y[1], color='C0')
    ax.plot(-sol.y[0], -sol.y[1], color='C0')

for omega0 in [5.5, 7.0]:
    sol = solve_ivp(pendulum, [0, 6], [-np.pi, omega0], t_eval=np.linspace(0, 6, 600))
    ax.plot(sol.y[0], sol.y[1], color='C1')
    ax.plot(sol.y[0], -sol.y[1], color='C1')

ax.plot(0, 0, 'C2*', markersize=18, label='Stable ($\\theta=0$)')
ax.plot([-np.pi, np.pi], [0, 0], 'C3*', markersize=18, label='Unstable ($\\theta=\\pm\\pi$)')

ax.set_xlabel(r'$\theta$')
ax.set_ylabel(r'$\dot{\theta}$')
ax.set_title('Pendulum Phase Portrait: Libration vs. Rotation')
ax.set_xlim(-2 * np.pi, 2 * np.pi)
ax.legend()
ax.grid(True)
plt.tight_layout()
plt.show()
```

+++

## Our new toolkit

We now have a set of tools to help us understand the stability of a system. We can find the equilibrium points by setting the acceleration to zero, or by setting the first derivative of the potential energy to zero. We can determine the stability of these points by looking at the curvature of the potential energy at these points. 

If we have a system that can be described fully by a potential energy function, we can use this toolkit to understand the stability of the system. We will develop a broader class of tools for when the system is not fully described by a potential energy function, or for multi-dimensional systems. But this is a good start.

1. Write out the potential energy function for the system, $U(x)$.
2. Find all the extrema, $x^*$, of the potential energy by setting the first derivative to zero, $\frac{dU}{dx} = 0$. These are the equilibrium points.
3. Evaluate the second derivative of the potential energy at each of these points, $\frac{d^2U(x=x^*)}{dx^2}$. If this is positive, the equilibrium point is stable. If it is negative, the equilibrium point is unstable. If it is zero, the second-derivative test is inconclusive; higher-order terms must be examined.

+++

(summary-07)=
## Summary

```{important} Key takeaways
At equilibrium $U'=0$. Positive curvature gives a restoring force and negative curvature drives the particle away. Zero curvature requires another test.
```

```{exercise} Check your understanding
:label: ex:06:curvature

For $U(x)=ax^4$ with $a>0$, is the origin stable even though $U''(0)=0$?
```

```{solution} ex:06:curvature
:label: sol:06:curvature
:class: dropdown

Yes. The force $-4ax^3$ points toward the origin on either side. The potential has a strict minimum there.
```

(worked-07)=
## Testing stability by curvature

**Quick reference** — At a stationary point of a smooth one-dimensional potential, positive curvature gives a local minimum and negative curvature a local maximum.

```{admonition} Worked example
**Problem** — In scaled units, where is $U(x)=x^4-2x^2$ stable?

**Strategy** — Find the zeros of the slope and test the sign of the curvature.

**Solution** — The slope $4x(x^2-1)$ vanishes at zero and at $\pm1$. The curvature $12x^2-4$ is negative at zero and positive at both outer points.

**Check** — A small displacement from zero lowers the potential, consistent with instability.
```

```{warning} Common mistake
A vanishing force identifies equilibrium. You still need to test how the force responds to displacement.
```

**Explore further** — See [linear restoring forces](https://quadriviumpress.com/variationalPrinciples/ch-03-linear-oscillators/) in *Variational Principles in Classical Mechanics*.

(check-07)=
## Before you move on

Perturb an equilibrium in both directions. What indicates stability?

Next · [Nonlinear Dynamics and Phase Space](ch-08-nonlinear-dynamics.md)
