---
downloads:
  - file: ../exports/ch-09-oscillations.pdf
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
short_title: "9. Oscillations"
label: ch-09
numbering:
  enumerator: "9.%s"
  heading_1: true
---

# Oscillations

+++ { "tags": ["no-pdf"] }

[Chapter summary](#summary-09) · [Problem set 6](../problems/set-06.md) · [Before you move on](#check-09)

+++

```{note} Learning objectives
Connect the initial conditions of a harmonic oscillator to its amplitude, frequency, and peak speed.
```

```{tip} As you read
:class: qp-chapter

Double the initial displacement of a linear oscillator. Compare the two periods and peak speeds.
```

+++

## How accurately can we predict the next peak?

Near the right minimum of the double well, the displacement $q=x-1$ obeys $\ddot q\approx-2q$ in dimensionless units. For a release from rest at $q=A$, this approximation predicts $q(t)=A\cos(\sqrt{2}\,t)$ and a period $T=2\pi/\sqrt{2}$ independent of amplitude.

A numerical calculation can disagree with this prediction for two reasons. The solver makes small errors, and the actual force contains terms we dropped. Run the solver on both the approximate and the full equation to separate the two effects.

```{code-cell} ipython3
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

A = 0.05
period = 2 * np.pi / np.sqrt(2)
times = np.linspace(0, 5 * period, 1001)
reference = A * np.cos(np.sqrt(2) * times)
fig, ax = plt.subplots(figsize=(6, 3.5))
for name, force in [("Linear", lambda q: -2*q),
                    ("Full", lambda q: -2*q - 3*q**2 - q**3)]:
    result = solve_ivp(lambda t, y: [y[1], force(y[0])],
                       (0, times[-1]), [A, 0], t_eval=times,
                       rtol=1e-9, atol=1e-11)
    difference = result.y[0] - reference
    ax.plot(times / period, difference, label=name)
    print(name, "largest absolute difference:", np.max(abs(difference)))
ax.set(xlabel="Time in linear periods", ylabel="Displacement minus prediction")
ax.legend()
plt.tight_layout()
plt.show()
```

**Test the approximation.** Increase $A$ to $0.25$. Which curve changes most? Tighten both solver tolerances by a factor of ten and repeat. A persistent timing difference can tell us about the force law even when both numerical solutions are accurate.

To check the full equation, substitute $x=1+q$ into $x-x^3$ and expand. Identify the term that first breaks the symmetry between positive and negative displacements.

## Reminder of the SHO

The simple harmonic oscillator (SHO) is a system that experiences a restoring force proportional to its displacement from equilibrium. The equation of motion for a simple harmonic oscillator is given by:

$$m\ddot{x} = -k x.$$

The associated potential energy is given by:

$$U(x) = \frac{1}{2} k x^2 + U_0.$$

It is this potential energy that leads to not only periodic motion, but also the sinusoidal nature of the motion. And because the approximation near a local minimum often yields a quadratic potential to leading order, 

$$U(x) \propto x^2,$$

we can use the SHO to approximate many systems. The solution to the SHO is well-established, and we can write the position of the oscillator as a function of time. We know there are several forms of the solution that are all valid, but they must have two free parameters to match the initial conditions. 

$$x(t) = A \cos(\omega t) + B \sin(\omega t),$$
$$x(t) = C \cos(\omega t + \phi),$$
$$x(t) = C_1 e^{i \omega t} + C_2 e^{-i \omega t}.$$

+++

## Nonlinear oscillators

While the SHO is a well known and well-studied system, many systems are not simple harmonic oscillators. In fact, most systems are not simple harmonic oscillators. The potential energy of a system can be more complicated than a simple quadratic function. For example, the potential energy of a pendulum is given by:

$$U(\theta) = mgL(1 - \cos(\theta)).$$

The general motion of a pendulum is thus not simple harmonic motion, but it can be approximated as simple harmonic motion for small angles.

```{code-cell} ipython3
import numpy as np
import matplotlib.pyplot as plt
plt.style.use('seaborn-v0_8-colorblind')

theta = np.linspace(-3, 3, 400)
U_exact = 1 - np.cos(theta)
U_approx = 0.5*theta**2

fig, ax = plt.subplots(figsize=(7, 5))
ax.plot(theta, U_exact, label=r'$U(\theta) = mgL(1-\cos\theta)$')
ax.plot(theta, U_approx, '--', label=r'Harmonic approximation $\frac{1}{2}mgL\,\theta^2$')
ax.set_xlabel(r'$\theta$ (rad)')
ax.set_ylabel(r'$U/mgL$')
ax.set_title('Pendulum Potential vs. Harmonic Approximation')
ax.legend()
ax.grid()
plt.tight_layout()
plt.show()
```

The two curves agree closely near $\theta=0$ but diverge noticeably once the amplitude grows beyond about a radian -- this is exactly the regime where the SHO approximation breaks down and the pendulum's motion becomes genuinely nonlinear.

There are other examples:

* The [Duffing Oscillator](https://en.wikipedia.org/wiki/Duffing_oscillator) is a nonlinear oscillator that can exhibit chaotic behavior. Typically it is driven by an external force, which can be periodic or random. The driven Duffing oscillator is given by:

$$\ddot{x} + \delta \dot{x} + \alpha x + \beta x^3 = F_0 \cos(\omega t)$$

* The [Van der Pol Oscillator](https://en.wikipedia.org/wiki/Van_der_Pol_oscillator) is a nonlinear oscillator that can exhibit [limit cycle behavior](https://en.wikipedia.org/wiki/Limit_cycle). 

$$\ddot{x} - \mu(1-x^2)\dot{x} + x = 0$$

* It can also be driven by an external force:

$$\ddot{x} - \mu(1-x^2)\dot{x} + x = A \sin(\omega t)$$

Regardless of where a Van der Pol oscillator starts, its trajectory is drawn onto the same closed loop in phase space -- a [limit cycle](https://en.wikipedia.org/wiki/Limit_cycle). This is qualitatively different from the SHO's nested ellipses, where the size of the orbit depends on the initial energy.

```{code-cell} ipython3
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp
plt.style.use('seaborn-v0_8-colorblind')

mu = 2.0

def van_der_pol(t, state):
    x, v = state
    return [v, mu*(1 - x**2)*v - x]

fig, ax = plt.subplots(figsize=(7, 6))
for x0, v0 in [(0.1, 0.0), (3.0, 0.0), (-2.5, 2.0)]:
    sol = solve_ivp(van_der_pol, [0, 40], [x0, v0], max_step=0.02)
    ax.plot(sol.y[0], sol.y[1], lw=1.2)
    ax.plot(x0, v0, 'ko', markersize=5)

ax.set_xlabel(r'$x$')
ax.set_ylabel(r'$\dot{x}$', rotation=0)
ax.set_title(r'Van der Pol Oscillator: Trajectories Approach a Limit Cycle ($\mu=2$)')
ax.grid()
plt.tight_layout()
plt.show()
```

All of the tools we develop to investigate the SHO can be ported to these systems.

+++

## Synchronization (21 minute video)

One of the most interesting aspects of an oscillator is that they can couple to each other. This leads to things like [beats](https://en.wikipedia.org/wiki/Beat_(acoustics)), where two oscillators with slightly different frequencies can create a new frequency that is the difference of the two. This is a common phenomenon in music, where two instruments playing slightly out of tune can create a new frequency that is the difference of the two.

But even more interesting is the phenomenon of [synchronization](https://en.wikipedia.org/wiki/Synchronization). 

How do fireflies end up blinking together? How do walking people end up moving in step? How does your heart physically push blood through your body? 

Each of these questions has to do with the physics of [synchronization](https://en.wikipedia.org/wiki/Synchronization). There's a lot of interesting physics in this space. The phenomenon of synchronization is rooted in the physics of [oscillations](https://en.wikipedia.org/wiki/Oscillation) and [waves](https://en.wikipedia.org/wiki/Wave). 

When oscillators couple (or influence each other), we begin to see behavior that is more complex than the sole oscillator. These "coupled oscillators" can demonstrate a wide variety of behaviors, including synchronization. They also form the basis for important technologies like [lasers](https://en.wikipedia.org/wiki/Laser) and [radio transmitters](https://en.wikipedia.org/wiki/Radio_transmitter).

 We will begin our study of oscillations with the [simple harmonic oscillator](https://en.wikipedia.org/wiki/Simple_harmonic_motion), then we add a little [damping](https://en.wikipedia.org/wiki/Damping) to the system, and then move to more complex systems (e.g., [the Duffing oscillator](https://en.wikipedia.org/wiki/Duffing_equation)).

 The video below is a good introduction to the topic of synchronization and worth a watch. 

[![The Surprising Secret of Synchronization](../images/notes/unit8/surprising-secret-of-synchronization.avif)](https://www.youtube.com/watch?v=t-_VPRCtiUg)

+++

We continue our study of physics phenomena that exhibits recurrent or periodic behavior. Some systems repeat their motion in a regular pattern, and we call them oscillators. 

We have met this behavior many times. This is because we often look at the behavior of stems just a little bit away from equilibrium. Systems with local stable equilibria will have oscillatory behavior in a region around that equilibrium point. Note below the made up example of a potential energy function that has local minima and maxima.

Near the local minima, the system will oscillate back and forth. The potential energy function will look like a parabola.

```{code-cell} ipython3
## Make a plot of a potential energy function with 3 local minima

import numpy as np
import matplotlib.pyplot as plt
plt.style.use('seaborn-v0_8-colorblind')

x = np.linspace(-2, 2, 100)
U = x**6 - 2*x**3 - 10*x**2 + x

plt.plot(x, U)
plt.xlabel('x')
plt.ylabel('Potential Energy')
plt.title('Potential Energy Function')
plt.grid(True)
plt.tight_layout()
plt.show()

```

## Why do we often see oscillations in physics?

Oscillatory behavior is common in physics because many systems have a stable equilibrium point. When we disturb the system from equilibrium, it will oscillate back and forth around that equilibrium point. Let's assume there's a given stable equilibrium point at $x=a$, we can write the potential energy function as a Taylor series expansion around that point:

$$U(x) \approx U(a) + \dfrac{dU}{dx}\bigg|_{x=a}(x-a) + \dfrac{1}{2}\dfrac{d^2U}{dx^2}\bigg|_{x=a}(x-a)^2 + \cdots$$

The linear term is zero because the equilibrium point is a minimum, $\dfrac{dU}{dx}\bigg|_{x=a}=0$. The quadratic term is remains as does the constant term. So up to the quadratic term, the potential energy function is a parabola.

$$U(x) \approx U(a) + \dfrac{1}{2}\dfrac{d^2U}{dx^2}\bigg|_{x=a}(x-a)^2$$

We can write the value of the second derivative as a constant $k$. It will just be the measure of the concavity of the potential energy function at the equilibrium point. So near $x=a$, the potential energy function will look like a parabola of the form:

$$U(x) \approx U(a) + \dfrac{1}{2}k(x-a)^2$$

Because only changes in potential energy are important, we can ignore the constant term $U(a)$. The change in potential energy is then:

$$\Delta U = \dfrac{1}{2}k(x_f-a)^2 - \dfrac{1}{2}k(x_i-a)^2$$
$$\Delta U = U_f - U_i$$

This is just the change in potential energy for any spring-mass system (any SHO) if $k>0$.

+++

## The Exact Solution for the Simple Harmonic Oscillator

This potential $U=\frac{1}{2}kx^2$ is the potential for the simple harmonic oscillator when $k>0$ and we are modeling around a stable critical point. We know that this potential energy will produce a restoring force.

$$F = -\dfrac{dU}{dx} = -kx$$

Thus our equation of motion is:

$$m\ddot{x} = -kx,$$

Or

$$\ddot{x} = -\dfrac{k}{m}x.$$

The natural oscillation frequency of the SHO is:

$$\omega = \sqrt{\dfrac{k}{m}}.$$

And thus we obtain several forms of their general solution:

$$x(t) = A\cos(\omega t) + B\sin(\omega t)$$
$$x(t) = C\cos(\omega t + \phi)$$
$$x(t) = D\sin(\omega t + \phi)$$

Where $A$, $B$, $C$, $D$, and $\phi$ are constants that depend on the initial conditions of the system. The phase $\phi$ is the phase angle of the oscillation. Each solution is equivalent to the others and can be written as the other form. And each solution has two arbitrary constants that depend on the initial conditions of the system.

### Complex forms of the SHO solution

These forms are useful, but often lead to more complex algebra. We can write the solution in terms of complex exponentials, which have the advantage of simplifying the algebra. Let's try a complex form of the solution:

$$x(t) = e^{i\omega t}\;\textrm{where}\;i^2=-1$$

Take its derivatives:

$$\dot{x}(t) = i\omega e^{i\omega t}$$
$$\ddot{x}(t) = (i\omega)(i\omega) e^{i\omega t} = -\omega^2 e^{i\omega t} = -\omega^2 x(t)$$

Note that $e^{-i\omega t}$ is also a solution to the differential equation that will produce this same result. So the general solution is the linear combination of these two solutions:

$$x(t) = C_1 e^{i\omega t} + C_2 e^{-i\omega t}$$

where $C_1$ and $C_2$ are constants that depend on the initial conditions of the system and **can be complex**. We still have two arbitrary constants that depend on the initial conditions of the system, which is needed for a second-order differential equation.

### But the solution to the motion of the SHO is real!

Yes, that is true. The solution must be a real function of time. This puts conditions on the constants $C_1$ and $C_2$. Using the Euler formula:

$$e^{i\theta} = \cos(\theta) + i\sin(\theta)$$

we can apply this to the functional form of the solution, such that,

$$e^{\pm i\omega t} = \cos(\omega t) \pm i\sin(\omega t).$$

Applying this to the general solution:

$$x(t) = C_1(\cos(\omega t) + i\sin(\omega t)) + C_2(\cos(\omega t) - i\sin(\omega t))$$
$$x(t) = (C_1 + C_2)\cos(\omega t) + i(C_1 - C_2)\sin(\omega t).$$

We grouped the terms in the last line to define some constants $B_1$ and $B_2$:

$$B_1 = C_1 + C_2$$
$$B_2 = i(C_1 - C_2)$$

So that,

$$x(t) = B_1\cos(\omega t) + B_2\sin(\omega t).$$

But $B_1$ and $B_2$ must be real because the rest of the solution is real.  What does that mean? Let's write $C_1$ and $C_2$ in terms of $B_1$ and $B_2$:

$$C_1 = \dfrac{1}{2}\left(B_1-iB_2\right)$$
$$C_2 = \dfrac{1}{2}\left(B_1+iB_2\right)$$

+++


## Complex Conjugates

These values of $C_1$ and $C_2$ are the complex conjugates of each other. The complex conjugate of a complex number $z=a+ib$ is $z^*=a-ib$. The complex conjugate of a complex number is the same as the original number, but with the sign of the imaginary part reversed.

We can draw these in the complex plane where the $x$-axis is the real part and the $y$-axis is the imaginary part.

![Complex Conjugates](../images/notes/unit8/conjugates_graph.png)

In the graph we can see that the complex conjugates are a reflection of each other. This is because the imaginary part of the complex conjugate is the negative of the original imaginary part.

The mathematics is quite useful for us. Consider the produce of two complex conjugates:

$$z = a + ib$$
$$z^* = a - ib$$

So that,

$$zz^* = (a+ib)(a-ib) = a^2 + b^2$$

The product of a complex number and its complex conjugate is always a real number. Moreover, we can define the magnitude of a complex number as:

$$|z| = \sqrt{zz^*} = \sqrt{a^2 + b^2}$$

which is also real! Given that $C_1$ and $C_2$ are complex conjugates ($C_2 = C_1^*$), we can write the general solution to the SHO as:

$$x(t) = C_1 e^{i\omega t} + C_1^* e^{-i\omega t}$$

### What does that mean for the SHO?

There's a few more mathematical properties for complex conjugates that are useful for the SHO. The general solution to the SHO is. Let:

$$z = a + ib$$
$$z^* = a - ib$$

So that,

$$z+z^* = 2a,$$
$$z-z^* = 2ib.$$

We denote the Real Part of a complex number as $Re(z)$ and the Imaginary Part as $Im(z)$. So that,

$$Re(z) = Re(z^*) = a,$$
$$Im(z) = -Im(z^*) = b.$$

The real and imaginary parts of a complex number are real numbers. We can apply these properties to the general solution of the SHO:

$$x(t) = C_1 e^{i\omega t} + C_1^* e^{-i\omega t}$$
$$x(t) = C_1 e^{i\omega t} + \left(C_1 e^{i\omega t}\right)^*$$
$$x(t) = 2Re\left(C_1 e^{i\omega t}\right)$$

let $C = 2C_1$ so that,

$$x(t) = Re\left(C e^{i\omega t}\right).$$

This must be equal to a real function of time. For example,

$$x(t)= A\cos(\omega t-\delta),$$

which we can write as,

$$x(t) = Re\left(Ae^{i(\omega t - \delta)}\right) = Re\left(Ae^{-i\delta}e^{i\omega t}\right).$$

Thus, 

$$C = Ae^{-i\delta}.$$

+++

This is a bit abstract, but let's try to graph this and make it a bit concrete. Below, we've plotted the solution to an oscillator that starts with a $\delta = \pi/4$ phase shift. The solution is plotted in the complex plane with rainbow colors to demonstrate time (from violet to red). The starting point is marked with a black square, and because the $omega$ is positive, the solution moves counter-clockwise in the plane.

Below that we trace the real part of the solution in the $t$-$x$ plane. This is not the same as a readout on something like an oscilloscope, or a time trace of the solution. But we can rotate the graph to be in the $x$-$t$ plane - and thus a real temporal solution. In all cases, the black square marks the starting point of the solution, and the rainbow of points marks the solution as it moves in time. 

```{code-cell} ipython3
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import cm

plt.style.use('seaborn-v0_8-colorblind')

C1 = 1
delta = np.pi/4
omega = 1
t = np.linspace(0, 2*np.pi, 100)

x = C1*np.exp(1j*(omega*t - delta))

## Plot the trajectory in the complex plane

fig, ax = plt.subplots(1,1, figsize=(6, 6))
plt.scatter(x.real, x.imag, c=t, cmap=cm.rainbow, s=15)
plt.plot(x.real[0], x.imag[0], 'ks', markersize=15, label='Start')
plt.axhline(0, color='k', lw=2)
plt.axvline(0, color='k', lw=2)
plt.grid()
plt.xlabel('Real Part')
plt.ylabel('Imaginary Part')
plt.tight_layout()

## Plot the trajectory in the t-x plane
fig, ax = plt.subplots(1,1, figsize=(6, 6))
plt.scatter(x.real, t, c=t, cmap=cm.rainbow, s=15, label='Real Part')
plt.plot(x.real[0], t[0], 'ks', markersize=15, label='Start')
plt.axvline(0, color='k', lw=2)
plt.grid()
plt.xlabel('x')
plt.ylabel('t', rotation=0)
plt.tight_layout()

# Plot the trajectory in the x-t plane
fig, ax = plt.subplots(1,1, figsize=(6, 6))
plt.scatter(t, x.real, c=t, cmap=cm.rainbow, s=15, label='Real Part')
plt.plot(t[0], x.real[0], 'ks', markersize=15, label='Start')
plt.axhline(0, color='k', lw=2)
plt.grid()
plt.xlabel('t')
plt.ylabel('x', rotation=0)
plt.tight_layout()
```

## Damped Oscillations

The firs complication we can add to an oscillator is a bit of damping, or friction. It's common to see this in real systems. Here, we add a force that removes energy from the system. This is often modeled as a force that is proportional to the velocity of the system:
$$F_{damping} = -b\dot{x}$$

where $b$ is a constant that depends on the system. The equation of motion is then:

$$m\ddot{x} = -kx - b\dot{x}$$
or, rearranging terms,

$$m\ddot{x} + b\dot{x} + kx = 0$$

### Common simplifications

We often rewrite the equation in terms of $\ddot{x}$:

$$\ddot{x} + \dfrac{b}{m}\dot{x} + \dfrac{k}{m}x = 0$$

And then we define a few constants:

$$\omega_0 = \sqrt{\dfrac{k}{m}} \text{ (natural frequency)}$$
$$2\beta = \dfrac{b}{m} \text{ (damping constant)}$$

Thus we obtain:

$$\ddot{x} + 2\beta\dot{x} + \omega_0^2 x = 0$$

This is a second order, linear ODE, so if we find a solution, and it first our initial conditions, we can be sure it is the solution to the problem.

:::{admonition} Uniqueness of the solution
:class: tip

Linear ODEs have a very nice property: if you find a solution to the ODE, and it satisfies the initial conditions, then it is the unique solution to the problem. This stems from the [Picard-Lindelöf theorem](https://en.wikipedia.org/wiki/Picard%E2%80%93Lindel%C3%B6f_theorem).

That is you are guaranteed that if you find a solution, you can be sure it is the only solution.

There's a caveat to this, if you find multiple solutions and they are different, then your solution is the linear combination of those solutions.

We will exploit this property frequently.
:::

### Finding the solution

Let's assume a solution of the form and see where that gets us:

$$x(t) = e^{r t}$$

So that the derivatives are:

$$\dot{x}(t) = r e^{r t} \qquad \ddot{x}(t) = r^2 e^{r t}$$

Substituting these into the ODE gives us:

$$r^2 e^{r t} + 2\beta r e^{r t} + \omega_0^2 e^{r t} = 0$$

We can factor out the $e^{r t}$ term:

$$e^{r t} \left(r^2 + 2\beta r + \omega_0^2\right) = 0$$

Except for the trivial case of $e^{r t} = 0$, we can divide both sides by $e^{r t}$:

$$r^2 + 2\beta r + \omega_0^2 = 0$$

This is the so-called [auxiliary Equation](https://en.wikipedia.org/wiki/Auxiliary_equation). This is a quadratic equation in $r$ and we can solve it using the quadratic formula:

$$r = \dfrac{-2\beta \pm \sqrt{(2\beta)^2 - 4\omega_0^2}}{2}$$

So that we obtain two roots:

$$r_1 = -\beta + \sqrt{\beta^2 - \omega_0^2}$$
$$r_2 = -\beta - \sqrt{\beta^2 - \omega_0^2}$$

As uniqueness guides us, we can write the general solution as a linear combination of the two solutions:

$$x(t) = A e^{r_1 t} + B e^{r_2 t}$$

Where $A$ and $B$ are constants that depend on the initial conditions of the system.

In full detail that solution is:

$$x(t) = e^{-\beta t}\left(A e^{\sqrt{\beta^2 - \omega_0^2} t} + B e^{-\sqrt{\beta^2 - \omega_0^2} t}\right).$$

+++

## Case Studies of Damped Oscillations

Let's look a the three cases of damping. We can classify the system based on the value of $\beta$ and $\omega_0$.

### No Damping $\beta=0$

This is just the case of the SHO. The solution is:

$$x(t) = e^{-\beta t}\left(A e^{\sqrt{\beta^2 - \omega_0^2} t} + B e^{-\sqrt{\beta^2 - \omega_0^2} t}\right).$$

$x(t)=A\cos(\omega_0 t)+B\sin(\omega_0 t)$

$$x(t) = C_1 e^{i\omega t} + C_2 e^{-i\omega t}$$

This is the same solution we had before. The system oscillates with a frequency $\omega_0$ and the amplitude is constant.

### Weak Damping $\beta^2 < \omega_0^2$

Technically, weak means $\beta^2 \ll \omega_0^2$, but whatever. Let's just work this out:

$$\beta^2 - \omega_0^2 < 0$$

So that

$$\sqrt{\beta^2 - \omega_0^2} = i\sqrt{\omega_0^2 - \beta^2} = i\omega_1.$$

We introduce a new frequency $\omega_1 = \sqrt{\omega_0^2 - \beta^2}$, which is different from the natural frequency $\omega_0$. The solution is:

$$x(t) = e^{-\beta t}\left(C_1 e^{\sqrt{\beta^2 - \omega_0^2} t} + C_2 e^{-\sqrt{\beta^2 - \omega_0^2} t}\right)$$

So that with a change to $\omega_1$ we have:

$$x(t) = e^{-\beta t}\left(C_1 e^{i\omega_1 t} + C_2 e^{-i\omega_1 t}\right)$$

Or an equivalent form:

$$x(t) = Ae^{-\beta t}\cos(\omega_1 t + \delta)$$

This is an oscillator with a decay envelope that is decaying according to the factor $e^{-\beta t}$. We can graph it.

This is what we call an underdamped oscillator. The system oscillates with a frequency $\omega_1$ and the amplitude decays exponentially with time.

```{code-cell} ipython3
import numpy as np
import matplotlib.pyplot as plt
plt.style.use('seaborn-v0_8-colorblind')

A = 1
beta = 0.5
omega = 10
omega1 = np.sqrt(omega**2 - beta**2)
t = np.linspace(0, 2*np.pi, 1000)
x = A*np.exp(-beta*t)*np.cos(omega1*t)
upper_envelope = A*np.exp(-beta*t)
lower_envelope = -A*np.exp(-beta*t)

plt.plot(t, x, 'C0', label='Underdamped Oscillation')
plt.plot(t, upper_envelope, 'C1--', label='Upper Envelope')
plt.plot(t, lower_envelope, 'C1--', label='Lower Envelope')
plt.axhline(0, color='k', lw=2)
plt.xlabel('Time')
plt.ylabel('Displacement')
plt.title('Damped Oscillation with Decay Envelope shown')
#plt.legend()
plt.grid()
plt.tight_layout()
plt.show()
```

### Strong Damping $\beta^2 > \omega_0^2$

Again, the assumption is really $\beta^2 \gg \omega_0^2$, but let's just work this out. In the case of strong damping, we have:

$$\beta^2 - \omega_0^2 > 0$$

So that $\sqrt{\beta^2 - \omega_0^2}$ is a real number. We can write the solution as:

$$x(t) = C_1 e^{(-\beta - \sqrt{\beta^2 - \omega_0^2})t} + C_2 e^{(-\beta + \sqrt{\beta^2 - \omega_0^2})t}$$

Let's consider $t \rightarrow \infty$. Both terms will decay to zero. This is overdamped motion. And typically there's a transient motion that quickly decays to zero. The system does not oscillate, but rather returns to equilibrium without oscillating. Let's graph it.

```{code-cell} ipython3
import numpy as np
import matplotlib.pyplot as plt
plt.style.use('seaborn-v0_8-colorblind')

C1 = 1
C2 = -1
omega = 10
beta = 100

t = np.linspace(0, 2*np.pi, 1000)

x = C1*np.exp(-1*(beta-np.sqrt(beta**2 - omega**2))*t) + C2*np.exp(-1*(beta+np.sqrt(beta**2 - omega**2))*t)

plt.plot(t, x, 'C0', label='Overdamped Oscillation')
plt.grid()
plt.axhline(0, color='k', lw=2)
plt.xlabel('Time')
plt.ylabel('Displacement')
plt.title('Overdamped Oscillation')

plt.tight_layout()
plt.show()
```

### Critical Damping $\beta^2 = \omega_0^2$

This is the case where we naively would find:

$$\sqrt{\beta^2 - \omega_0^2} = 0$$

so that,

$$x(t) \propto e^{-\beta t}$$

So the solution just decays to zero??

No! Our guess of $x(t) = e^{r t}$ is only a good guess unless $\beta = \omega_0$. In this case, we have a double root. We need to find a new solution. We can do this by multiplying our guess by $t$:
$$x(t) = t e^{-\beta t}$$

So the general solution is for critical damping is:

$$x(t) = e^{-\beta t}\left(C_1 + C_2 t\right)$$

And we plot that below.

```{code-cell} ipython3
import numpy as np
import matplotlib.pyplot as plt
plt.style.use('seaborn-v0_8-colorblind')

C1 = 1
C2 = -1
omega = 1
beta = 1

t = np.linspace(0, 2*np.pi, 1000)
x = np.exp(-beta*t)*(C1 + C2*t)

plt.plot(t, x, 'C0', label='Critically Damped Oscillation')
plt.axhline(0, color='k', lw=2)
plt.xlabel('Time')
plt.ylabel('Displacement')
plt.title('Critically Damped Oscillation')
plt.grid()
plt.tight_layout()
plt.show()
```

### Comparing the Three Regimes

It's helpful to see all three regimes side by side, starting from the same initial conditions ($x_0=1$, $v_0=0$) with the same natural frequency $\omega_0$. Critical damping returns to equilibrium the fastest without oscillating; overdamping returns to equilibrium more slowly (without oscillating), and underdamping oscillates while decaying.

```{code-cell} ipython3
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp
plt.style.use('seaborn-v0_8-colorblind')

omega0 = 2.0

def oscillator(t, state, beta):
    x, v = state
    return [v, -2*beta*v - omega0**2*x]

t_eval = np.linspace(0, 8, 800)
labels = {0.2: 'Underdamped', omega0: 'Critically damped', 4.0: 'Overdamped'}

fig, ax = plt.subplots(figsize=(9, 5))
for beta, label in labels.items():
    sol = solve_ivp(oscillator, [0, 8], [1.0, 0.0], args=(beta,), t_eval=t_eval)
    ax.plot(sol.t, sol.y[0], label=f'{label} (' + r'$\beta=$' + f'{beta})')

ax.axhline(0, color='k', lw=1)
ax.set_xlabel('Time')
ax.set_ylabel('Displacement')
ax.set_title(r'Comparing the Three Damping Regimes ($\omega_0=2$)')
ax.legend()
ax.grid()
plt.tight_layout()
plt.show()
```

+++

(summary-09)=
## Summary

```{important} Key takeaways
For undamped linear motion, mass and stiffness set the period. The initial state sets the amplitude and phase.
```

```{exercise} Check your understanding
:label: ex:08:amplitude

Two identical springs carry equal masses. Release one mass from rest at $A$ and the other at $3A$. How do their first arrival times at equilibrium and their speeds there compare?
```

```{solution} ex:08:amplitude
:label: sol:08:amplitude
:class: dropdown

Both take a quarter period. Since $v_{\max}=\omega A$, the second mass crosses equilibrium three times as fast.
```

(check-09)=
## Before you move on

How would you extract a period from a simulated time series?

Next · [Driven Oscillations and Resonance](ch-10-driven-oscillations.md)
