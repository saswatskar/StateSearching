Absolutely. The best way to study this list is **distribution-by-distribution**, and for each one I'll make you practice:

1. **PMF/PDF**
2. **CDF**
3. **Mean**
4. **Variance**
5. **Parameters and what they mean**
6. **Important properties / when to use it**
7. **A few questions specifically testing those things**

I’ll **not give the answers immediately** so you can use this as a practice set. If you want, you can send your answers afterward and I’ll check them.

---

# 0. Quick map of the distributions

| Distribution           | Type       | Main idea                                       |
| ---------------------- | ---------- | ----------------------------------------------- |
| **Discrete Uniform**   | Discrete   | Every integer in a finite set equally likely    |
| **Binomial**           | Discrete   | Number of successes in \(n\) independent trials |
| **Geometric**          | Discrete   | Number of trials until first success            |
| **Negative Binomial**  | Discrete   | Number of trials until \(r\)-th success         |
| **Hypergeometric**     | Discrete   | Sampling **without replacement**                |
| **Poisson**            | Discrete   | Number of events in a fixed interval            |
| **Continuous Uniform** | Continuous | Every point in an interval has equal density    |
| **Exponential**        | Continuous | Waiting time until next Poisson event           |
| **Gamma**              | Continuous | Waiting time until \(r\)-th Poisson event       |
| **Weibull**            | Continuous | Flexible lifetime/reliability distribution      |
| **Pareto**             | Continuous | Heavy-tailed quantities                         |
| **Beta**               | Continuous | Distribution on \([0,1]\)                       |
| **Normal**             | Continuous | Bell-shaped distribution                        |
| **Cauchy**             | Continuous | Heavy-tailed distribution with no mean/variance |

---

# 1. DISCRETE UNIFORM

Suppose

$$
X\in\{a,a+1,\ldots,b\}
$$

and every value is equally likely.

There are

$$
n=b-a+1
$$

possible values.

### PMF

$$
P(X=x)=\frac1n
$$

for \(x=a,\ldots,b\).

### CDF

$$
F(x)=P(X\le x)
$$

Since it's discrete, you essentially count how many integers are \(\le x\).

### Mean

$$
E[X]=\frac{a+b}{2}
$$

### Variance

$$
\operatorname{Var}(X)=\frac{n^2-1}{12}
$$

or

$$
\boxed{\frac{(b-a+1)^2-1}{12}}
$$

### Important property

All possible values have equal probability.

### Questions

**Q1.** \(X\) is uniformly distributed over

$$
\{2,3,4,5,6,7,8\}.
$$

Find:

a. \(P(X=5)\)
b. \(E[X]\)
c. \(\operatorname{Var}(X)\)

---

**Q2.** Write the CDF \(F(x)\) of the above random variable piecewise.

---

**Q3.** A fair six-sided die is rolled. What distribution does the result follow? Give its mean and variance.

---

# 2. BINOMIAL

This is one of the **most important distributions**.

Use it when:

* fixed number of trials \(n\)
* each trial has success/failure
* probability of success \(p\) stays constant
* trials are independent

Let

$$
X=\text{number of successes in }n\text{ trials}.
$$

Then

$$
X\sim\operatorname{Bin}(n,p)
$$

### PMF

$$
\boxed{
P(X=x)=
\binom nx p^x(1-p)^{n-x}
}
$$

### CDF

$$
\boxed{
F(x)=P(X\le x)
=\sum_{k=0}^{\lfloor x\rfloor}
\binom nkp^k(1-p)^{n-k}
}
$$

### Mean

$$
\boxed{E[X]=np}
$$

### Variance

$$
\boxed{\operatorname{Var}(X)=np(1-p)}
$$

### Important properties

$$
\boxed{E[X]=np}
$$

and

$$
\boxed{\text{Binomial}(n,p)
=
\text{sum of }n\text{ Bernoulli}(p)}
$$

Also,

$$
\operatorname{Bin}(n,p)
$$

approaches a Poisson distribution when \(n\) is large and \(p\) is small, with

$$
\lambda=np.
$$

### Questions

**Q1.** A fair coin is tossed 10 times. Let \(X\) be the number of heads.

a. What distribution does \(X\) follow?
b. Find \(E[X]\).
c. Find \(\operatorname{Var}(X)\).
d. Find \(P(X=6)\).

---

**Q2.** For \(X\sim\operatorname{Bin}(20,0.3)\), find

$$
P(X\le5).
$$

Write the expression using the CDF/PMF.

---

**Q3.** A machine produces defective items with probability \(0.02\). 100 items are independently produced.

What is the probability that exactly 3 are defective?

---

**Q4. Conceptual**

Which of these is **not** binomial?

A. Number of heads in 20 coin tosses
B. Number of defective bulbs in 50 independently tested bulbs
C. Number of aces when 5 cards are drawn from a deck **without replacement**
D. Number of successful shots in 10 independent attempts

---

# 3. GEOMETRIC

Geometric distribution asks:

> **How many trials until the first success?**

Let

$$
X=\text{trial number on which first success occurs}.
$$

Then

$$
X=1,2,3,\ldots
$$

and

$$
X\sim\operatorname{Geom}(p).
$$

### PMF

$$
\boxed{
P(X=x)=(1-p)^{x-1}p
}
$$

### CDF

$$
\boxed{
P(X\le x)=1-(1-p)^x
}
$$

### Mean

$$
\boxed{E[X]=\frac1p}
$$

### Variance

$$
\boxed{
\operatorname{Var}(X)=\frac{1-p}{p^2}
}
$$

### Extremely important property

**Memorylessness:**

$$
\boxed{
P(X>s+t\mid X>s)=P(X>t)
}
$$

In other words, if you've already failed 10 times, the probability that you need more than another 5 trials is the same as it was initially.

### Questions

**Q1.**

A biased coin has

$$
P(H)=0.4.
$$

Let \(X\) be the number of tosses until the first head.

Find:

a. \(P(X=4)\)
b. \(P(X\le4)\)
c. \(E[X]\)
d. \(\operatorname{Var}(X)\)

---

**Q2.**

A machine successfully starts with probability \(0.8\) each time.

What is the probability that the first successful start occurs on the 3rd attempt?

---

**Q3.**

If

$$
X\sim\operatorname{Geom}(0.25),
$$

find

$$
P(X>10).
$$

---

**Q4. Conceptual**

Why is geometric distribution called **memoryless**?

---

# 4. NEGATIVE BINOMIAL

This is essentially the generalization of geometric.

Geometric:

> Wait until **1st** success.

Negative binomial:

> Wait until **\(r\)-th** success.

Let \(X\) = number of trials needed to obtain \(r\) successes.

### PMF

$$
\boxed{
P(X=x)
=
\binom{x-1}{r-1}
p^r(1-p)^{x-r}
}
$$

where

$$
x=r,r+1,\ldots
$$

### Mean

$$
\boxed{E[X]=\frac rp}
$$

### Variance

$$
\boxed{
\operatorname{Var}(X)=\frac{r(1-p)}{p^2}
}
$$

### Important relationship

When

$$
r=1
$$

negative binomial becomes geometric.

### Questions

**Q1.**

A basketball player makes a shot with probability \(0.6\).

Let \(X\) be the number of shots required to make 3 successful shots.

Find:

a. \(P(X=5)\)
b. \(E[X]\)
c. \(\operatorname{Var}(X)\)

---

**Q2.**

For

$$
X\sim NB(r=4,p=0.2),
$$

what is the probability that the 4th success occurs on trial 10?

---

**Q3.**

Explain why

$$
NB(r=1,p)
$$

is the geometric distribution.

---

# 5. HYPERGEOMETRIC

This one is extremely important to distinguish from binomial.

### Key idea

**Sampling without replacement.**

Suppose:

* population size \(N\)
* \(K\) successes in population
* sample size \(n\)
* \(X\) successes in sample

Then

$$
X\sim Hypergeometric(N,K,n)
$$

### PMF

$$
\boxed{
P(X=x)
=
\frac{
\binom Kx
\binom{N-K}{n-x}
}{
\binom Nn
}
}
$$

### Mean

$$
\boxed{
E[X]=n\frac KN
}
$$

### Variance

$$
\boxed{
\operatorname{Var}(X)
=
n\frac KN
\left(1-\frac KN\right)
\frac{N-n}{N-1}
}
$$

The final factor

$$
\frac{N-n}{N-1}
$$

is called the **finite population correction**.

### Key difference

| Binomial                              | Hypergeometric      |
| ------------------------------------- | ------------------- |
| With replacement / independent trials | Without replacement |
| \(p\) remains constant                | Probability changes |
| Trials independent                    | Trials dependent    |

### Questions

**Q1.**

A box contains 20 balls, 7 of which are red. 5 balls are selected without replacement.

Find the probability of exactly 2 red balls.

---

**Q2.**

For the above experiment, find

$$
E[X]
$$

and

$$
\operatorname{Var}(X).
$$

---

**Q3.**

A deck contains 52 cards, 13 of which are hearts. 5 cards are drawn without replacement.

What distribution describes the number of hearts?

---

**Q4.**

Explain why this problem is **not binomial**.

---

# 6. POISSON

Poisson describes:

> Number of occurrences of an event in a fixed interval.

Examples:

* calls per minute
* accidents per day
* radioactive particles detected per second
* defects per meter

Let

$$
X\sim Pois(\lambda).
$$

### PMF

$$
\boxed{
P(X=x)=e^{-\lambda}\frac{\lambda^x}{x!}
}
$$

### CDF

$$
\boxed{
P(X\le x)
=
\sum_{k=0}^{\lfloor x\rfloor}
e^{-\lambda}\frac{\lambda^k}{k!}
}
$$

### Mean

$$
\boxed{E[X]=\lambda}
$$

### Variance

$$
\boxed{\operatorname{Var}(X)=\lambda}
$$

### Extremely important

For Poisson:

$$
\boxed{\text{Mean}=\text{Variance}=\lambda}
$$

### Connection to Binomial

If

$$
n\to\infty,\qquad p\to0,\qquad np=\lambda
$$

then

$$
Bin(n,p)\approx Pois(\lambda).
$$

### Questions

**Q1.**

A call center receives an average of 4 calls per minute.

Let \(X\) be the number of calls received in one minute.

Find:

a. Distribution
b. Mean
c. Variance
d. \(P(X=2)\)

---

**Q2.**

Find the probability that there are **at most 3 calls** in one minute.

---

**Q3.**

If the average number of defects per meter is 2, find the probability of finding zero defects in a 1-meter section.

---

**Q4.**

If the number of accidents per day is Poisson with mean 3, what is the probability of at least one accident?

---

# 7. CONTINUOUS UNIFORM

If

$$
X\sim U(a,b)
$$

then every point in \([a,b]\) has the same density.

### PDF

$$
\boxed{
f(x)=\frac1{b-a}
}
$$

for

$$
a\le x\le b.
$$

### CDF

$$
\boxed{
F(x)=
\begin{cases}
0 & x<a\\
\dfrac{x-a}{b-a} & a\le x\le b\\
1 & x>b
\end{cases}
}
$$

### Mean

$$
\boxed{
E[X]=\frac{a+b}{2}
}
$$

### Variance

$$
\boxed{
\operatorname{Var}(X)=\frac{(b-a)^2}{12}
}
$$

### Important property

For continuous variables:

$$
P(X=x)=0
$$

for any individual \(x\).

### Questions

**Q1.**

$$
X\sim U(2,10).
$$

Find:

a. \(E[X]\)
b. \(\operatorname{Var}(X)\)
c. \(P(X<5)\)
d. \(P(4<X<8)\)

---

**Q2.**

Write the CDF of \(X\).

---

**Q3.**

Why is

$$
P(X=5)=0
$$

even though 5 lies inside the interval?

---

# 8. EXPONENTIAL

Exponential describes:

> **Waiting time until the next event** in a Poisson process.

Let

$$
X\sim Exp(\lambda).
$$

### PDF

$$
\boxed{
f(x)=\lambda e^{-\lambda x}
}
$$

for \(x\ge0\).

### CDF

$$
\boxed{
F(x)=1-e^{-\lambda x}
}
$$

### Survival function

Very important:

$$
\boxed{
P(X>x)=e^{-\lambda x}
}
$$

### Mean

$$
\boxed{
E[X]=\frac1\lambda
}
$$

### Variance

$$
\boxed{
\operatorname{Var}(X)=\frac1{\lambda^2}
}
$$

### Memorylessness

$$
\boxed{
P(X>s+t\mid X>s)=P(X>t)
}
$$

This is shared with geometric distribution.

### Connection

If events occur according to a Poisson process with rate \(\lambda\):

* Number of events → **Poisson**
* Waiting time to next event → **Exponential**

### Questions

**Q1.**

The average time between customer arrivals is 5 minutes.

Find:

a. \(\lambda\)
b. \(E[X]\)
c. \(\operatorname{Var}(X)\)

---

**Q2.**

Find the probability that the next customer arrives within 3 minutes.

---

**Q3.**

Find the probability that the next customer takes more than 10 minutes to arrive.

---

**Q4.**

Explain the relationship between exponential and Poisson distributions.

---

# 9. GAMMA

Gamma is essentially:

> **Waiting time until the \(r\)-th event** in a Poisson process.

If

$$
X\sim Gamma(\alpha,\lambda)
$$

where \(\alpha\) is the shape and \(\lambda\) is the rate:

### PDF

$$
\boxed{
f(x)=
\frac{\lambda^\alpha}{\Gamma(\alpha)}
x^{\alpha-1}e^{-\lambda x}
}
$$

for \(x>0\).

### Mean

$$
\boxed{
E[X]=\frac{\alpha}{\lambda}
}
$$

### Variance

$$
\boxed{
\operatorname{Var}(X)=\frac{\alpha}{\lambda^2}
}
$$

### Important relationship

If

$$
\alpha=1
$$

then Gamma becomes Exponential.

If \(\alpha=r\) is an integer, it is the waiting time until the \(r\)-th Poisson event.

### Questions

**Q1.**

A machine experiences failures according to a Poisson process at rate

$$
\lambda=0.5
$$

failures/year.

What distribution describes the time until the **third failure**?

---

**Q2.**

For

$$
X\sim Gamma(4,2)
$$

where 2 is the rate, find:

a. Mean
b. Variance

---

**Q3.**

What happens to the Gamma distribution when

$$
\alpha=1?
$$

---

**Q4.**

A Poisson process has rate \(3\) events/hour. What is the distribution of the waiting time until the 5th event?

---

# 10. WEIBULL

Very important for **reliability/lifetime problems**.

Parameters:

* shape \(\beta\)
* scale \(\eta\)

### PDF

$$
\boxed{
f(x)=
\frac{\beta}{\eta}
\left(\frac{x}{\eta}\right)^{\beta-1}
e^{-(x/\eta)^\beta}
}
$$

### CDF

$$
\boxed{
F(x)=1-e^{-(x/\eta)^\beta}
}
$$

### Survival function

$$
\boxed{
S(x)=e^{-(x/\eta)^\beta}
}
$$

### Mean

$$
\boxed{
E[X]=
\eta\Gamma\left(1+\frac1\beta\right)
}
$$

### Variance

$$
\boxed{
\operatorname{Var}(X)
=
\eta^2
\left[
\Gamma\left(1+\frac2\beta\right)
-
\Gamma^2\left(1+\frac1\beta\right)
\right]
}
$$

### Very important property

The shape parameter determines the failure behavior:

* \(\beta<1\): decreasing failure rate
* \(\beta=1\): constant failure rate → **Exponential**
* \(\beta>1\): increasing failure rate

### Questions

**Q1.**

A component has Weibull lifetime with

$$
\beta=2,\qquad \eta=1000\text{ hours}.
$$

Find the probability that it fails before 500 hours.

---

**Q2.**

Find the probability that it survives beyond 2000 hours.

---

**Q3.**

What happens when

$$
\beta=1?
$$

---

**Q4.**

What does \(\beta>1\) tell you about the failure rate?

---

# 11. PARETO

Pareto is a **heavy-tailed** distribution.

Usually

$$
X\sim Pareto(x_m,\alpha)
$$

where \(x_m\) is minimum possible value.

### PDF

$$
\boxed{
f(x)=
\frac{\alpha x_m^\alpha}{x^{\alpha+1}}
}
$$

for

$$
x\ge x_m.
$$

### CDF

$$
\boxed{
F(x)=1-\left(\frac{x_m}{x}\right)^\alpha
}
$$

### Survival function

$$
\boxed{
P(X>x)=
\left(\frac{x_m}{x}\right)^\alpha
}
$$

### Mean

Exists only if

$$
\alpha>1.
$$

Then

$$
\boxed{
E[X]=\frac{\alpha x_m}{\alpha-1}
}
$$

### Variance

Exists only if

$$
\alpha>2.
$$

Then

$$
\boxed{
\operatorname{Var}(X)
=
\frac{\alpha x_m^2}
{(\alpha-1)^2(\alpha-2)}
}
$$

### Important property

Heavy tail.

Large values are much more likely than under distributions such as exponential or normal.

### Questions

**Q1.**

For

$$
X\sim Pareto(100,3),
$$

find:

a. \(P(X>200)\)
b. \(E[X]\)
c. \(\operatorname{Var}(X)\)

---

**Q2.**

For what values of \(\alpha\) does the mean exist?

---

**Q3.**

For what values of \(\alpha\) does the variance exist?

---

**Q4.**

Why is Pareto called a heavy-tailed distribution?

---

# 12. BETA

Beta is defined on

$$
0\le X\le1.
$$

It is particularly useful for probabilities/proportions.

Let

$$
X\sim Beta(\alpha,\beta).
$$

### PDF

$$
\boxed{
f(x)=
\frac{x^{\alpha-1}(1-x)^{\beta-1}}
{B(\alpha,\beta)}
}
$$

for \(0<x<1\).

### Mean

$$
\boxed{
E[X]=\frac{\alpha}{\alpha+\beta}
}
$$

### Variance

$$
\boxed{
\operatorname{Var}(X)
=
\frac{\alpha\beta}
{(\alpha+\beta)^2(\alpha+\beta+1)}
}
$$

### CDF

There isn't usually a simple elementary expression.

It's written using the **regularized incomplete beta function**:

$$
F(x)=I_x(\alpha,\beta).
$$

For your course, make sure you know that the CDF is obtained by integrating the PDF.

### Important properties

Beta can take many shapes:

* \(\alpha=\beta=1\) → Uniform(0,1)
* \(\alpha>\beta\) → tends toward larger values
* \(\alpha<\beta\) → tends toward smaller values
* \(\alpha=\beta\) → symmetric

### Questions

**Q1.**

For

$$
X\sim Beta(2,3),
$$

find:

a. \(E[X]\)
b. \(\operatorname{Var}(X)\)

---

**Q2.**

What is the support of a Beta random variable?

---

**Q3.**

What distribution do you get when

$$
\alpha=\beta=1?
$$

---

**Q4.**

For \(X\sim Beta(5,2)\), would you expect \(X\) to be generally closer to 0 or 1?

---

# 13. NORMAL

The most important continuous distribution.

$$
X\sim N(\mu,\sigma^2)
$$

### PDF

$$
\boxed{
f(x)=
\frac{1}{\sigma\sqrt{2\pi}}
e^{-\frac{(x-\mu)^2}{2\sigma^2}}
}
$$

### Mean

$$
\boxed{E[X]=\mu}
$$

### Variance

$$
\boxed{\operatorname{Var}(X)=\sigma^2}
$$

### CDF

No elementary closed-form formula.

We use the standard normal CDF:

$$
\Phi(z)=P(Z\le z)
$$

where

$$
\boxed{
Z=\frac{X-\mu}{\sigma}
}
$$

### Important properties

68–95–99.7 rule:

$$
P(\mu-\sigma<X<\mu+\sigma)\approx68\%
$$

$$
P(\mu-2\sigma<X<\mu+2\sigma)\approx95\%
$$

$$
P(\mu-3\sigma<X<\mu+3\sigma)\approx99.7\%
$$

Also:

$$
\boxed{\text{Mean = Median = Mode}}
$$

### Questions

**Q1.**

Exam scores are normally distributed:

$$
X\sim N(70,10^2).
$$

Find:

a. Mean
b. Variance
c. Standard deviation

---

**Q2.**

Find

$$
P(X<80).
$$

First convert to a \(Z\)-score.

---

**Q3.**

Find

$$
P(60<X<80).
$$

---

**Q4.**

If

$$
X\sim N(100,20^2),
$$

what is the \(z\)-score corresponding to \(140\)?

---

**Q5.**

What percentage of observations are approximately within \(2\sigma\) of the mean?

---

# 14. CAUCHY

This is the weird one.

Standard Cauchy:

$$
X\sim Cauchy(0,1)
$$

### PDF

$$
\boxed{
f(x)=\frac1{\pi(1+x^2)}
}
$$

### CDF

$$
\boxed{
F(x)=
\frac12+\frac1\pi\tan^{-1}(x)
}
$$

### Mean

$$
\boxed{\text{Does not exist}}
$$

### Variance

$$
\boxed{\text{Does not exist}}
$$

This is **very important**.

The tails are so heavy that the expected value doesn't converge.

### General Cauchy

$$
f(x)=
\frac1\pi
\frac{\gamma}
{(x-x_0)^2+\gamma^2}
$$

where

* \(x_0\) = location
* \(\gamma\) = scale

### Important property

The Cauchy distribution is symmetric, but **symmetry does NOT imply that the mean exists**.

It has:

$$
\text{median}=x_0
$$

and

$$
\text{mode}=x_0.
$$

### Questions

**Q1.**

For a standard Cauchy random variable, find

$$
P(X\le1).
$$

---

**Q2.**

Does the mean exist?

---

**Q3.**

Does the variance exist?

---

**Q4.**

Is the Cauchy distribution symmetric?

---

# 15. RELIABILITY — SERIES SYSTEM

Now the distribution section connects to reliability.

Suppose components have reliabilities

$$
R_1,R_2,\ldots,R_n.
$$

A **series system** works only if **every component works**.

Assuming independent components:

$$
\boxed{
R_{\text{series}}
=
R_1R_2\cdots R_n
}
$$

For two:

$$
R_s=R_1R_2.
$$

### Example

Two components have reliability:

$$
R_1=0.9,\qquad R_2=0.8.
$$

Then

$$
R_s=0.72.
$$

### Questions

**Q1.**

Three independent components have reliabilities:

$$
0.9,\quad0.95,\quad0.8.
$$

Find system reliability if connected in series.

---

**Q2.**

Why does adding another component to a series system generally decrease reliability?

---

**Q3.**

If all \(n\) components have reliability \(R\), show that

$$
R_s=R^n.
$$

---

# 16. RELIABILITY — PARALLEL SYSTEM

A parallel system works if **at least one component works**.

It is easier to calculate the complement:

$$
P(\text{system fails})
=
P(\text{all components fail}).
$$

Therefore:

$$
\boxed{
R_{\text{parallel}}
=
1-\prod_{i=1}^n(1-R_i)
}
$$

For two:

$$
\boxed{
R_p=1-(1-R_1)(1-R_2)
}
$$

### Example

Two components:

$$
R_1=0.8,\qquad R_2=0.7.
$$

Then

$$
R_p
=
1-(0.2)(0.3)
=
0.94.
$$

### Questions

**Q1.**

Three components have reliabilities

$$
0.8,\quad0.9,\quad0.7.
$$

Find their parallel-system reliability.

---

**Q2.**

Two identical components each have reliability \(R=0.8\).

Find the reliability when:

a. connected in series
b. connected in parallel

---

**Q3.**

Why is it easier to calculate parallel reliability using the probability of system failure?

---

# 🔥 Mixed Exam-Style Identification Questions

These are probably the **most useful questions** for you because your exam can give you a situation and expect you to recognize the distribution.

### Q1.

A coin is tossed 20 times. Find the number of heads.

**Which distribution?**

---

### Q2.

A coin is tossed until the first head appears.

**Which distribution?**

---

### Q3.

A coin is tossed until the 5th head appears.

**Which distribution?**

---

### Q4.

10 cards are drawn from a deck without replacement. Find the number of aces.

**Which distribution?**

---

### Q5.

A radioactive source emits an average of 3 particles per second. Find the number emitted in 5 seconds.

**Which distribution?**

---

### Q6.

A radioactive source emits particles according to a Poisson process. Find the time until the next particle.

**Which distribution?**

---

### Q7.

Find the time until the 4th particle is emitted.

**Which distribution?**

---

### Q8.

The lifetime of a mechanical component is modeled using a flexible lifetime distribution whose failure rate can increase or decrease depending on a shape parameter.

**Which distribution?**

---

### Q9.

A company's wealth distribution has a very long right tail.

**Which distribution might be appropriate?**

---

### Q10.

A random variable represents a probability and must lie between 0 and 1.

**Which distribution is particularly suitable?**

---

### Q11.

A measurement has a symmetric bell-shaped distribution.

**Which distribution?**

---

### Q12.

A distribution is symmetric and bell-shaped but has extremely heavy tails, and neither its mean nor variance exists.

**Which distribution?**

---

# 🔥 Formula Recognition Round

For each one, **without looking above**, give the distribution corresponding to each formula.

### 1.

$$
P(X=x)=\binom nxp^x(1-p)^{n-x}
$$

---

### 2.

$$
f(x)=\lambda e^{-\lambda x}
$$

---

### 3.

$$
P(X=x)=e^{-\lambda}\frac{\lambda^x}{x!}
$$

---

### 4.

$$
P(X=x)=
\binom{x-1}{r-1}
p^r(1-p)^{x-r}
$$

---

### 5.

$$
f(x)=\frac1{b-a}
$$

---

### 6.

$$
f(x)=
\frac{\lambda^\alpha}{\Gamma(\alpha)}
x^{\alpha-1}e^{-\lambda x}
$$

---

### 7.

$$
f(x)=
\frac{\beta}{\eta}
\left(\frac{x}{\eta}\right)^{\beta-1}
e^{-(x/\eta)^\beta}
$$

---

### 8.

$$
f(x)=
\frac{\alpha x_m^\alpha}{x^{\alpha+1}}
$$

---

### 9.

$$
f(x)=
\frac{x^{\alpha-1}(1-x)^{\beta-1}}
{B(\alpha,\beta)}
$$

---

### 10.

$$
f(x)=
\frac{1}{\sigma\sqrt{2\pi}}
e^{-(x-\mu)^2/(2\sigma^2)}
$$

---

### 11.

$$
f(x)=\frac1{\pi(1+x^2)}
$$

---

# 🧠 The really important distinctions to memorize

If you're studying for an exam, I'd make these distinctions **automatic**:

### Binomial vs Geometric vs Negative Binomial

**Binomial**

> Fixed number of trials → count successes.

**Geometric**

> Wait for 1st success.

**Negative Binomial**

> Wait for \(r\)-th success.

---

### Binomial vs Hypergeometric

**Binomial**

> Independent trials / effectively with replacement.

**Hypergeometric**

> Sampling without replacement.

---

### Poisson vs Exponential vs Gamma

Think of a Poisson process:

$$
\boxed{
\text{Number of events}
\longrightarrow
\text{Poisson}
}
$$

$$
\boxed{
\text{Time until 1st event}
\longrightarrow
\text{Exponential}
}
$$

$$
\boxed{
\text{Time until }r\text{-th event}
\longrightarrow
\text{Gamma}
}
$$

---

### Exponential vs Weibull

Both can model lifetimes.

But:

$$
\boxed{\text{Exponential = constant failure rate}}
$$

while Weibull can model:

$$
\boxed{
\begin{cases}
\beta<1 &: \text{decreasing failure rate}\\
\beta=1 &: \text{constant failure rate}\\
\beta>1 &: \text{increasing failure rate}
\end{cases}}
$$

---

### Normal vs Cauchy

Both are symmetric.

But:

|          | Normal       | Cauchy          |
| -------- | ------------ | --------------- |
| Mean     | \(\mu\)      | Doesn't exist   |
| Variance | \(\sigma^2\) | Doesn't exist   |
| Tails    | Light        | Extremely heavy |
| Shape    | Bell         | Bell-like       |

---

### Pareto vs Cauchy

Both are heavy-tailed.

But Pareto is typically defined on

$$
[x_m,\infty)
$$

while Cauchy is defined on

$$
(-\infty,\infty).
$$

---

# ⭐ What I'd prioritize for your exam

Given the syllabus you posted, I'd make sure you can do these **without looking at a formula sheet**:

1. **PMF/PDF**
2. **CDF**
3. **Mean**
4. **Variance**
5. **Identify distribution from a word problem**
6. **Know the support**
7. **Know what each parameter means**
8. **Know the important special relationships:**

   * Binomial → Poisson approximation
   * Geometric → Negative Binomial when \(r=1\)
   * Exponential → Gamma when \(\alpha=1\)
   * Poisson ↔ Exponential/Gamma through the Poisson process
   * Weibull → Exponential when \(\beta=1\)
   * Beta(1,1) → Uniform(0,1)
9. **Memorylessness:** Geometric + Exponential
10. **Mean = variance:** Poisson
11. **Mean/variance don't exist:** Cauchy
12. **Mean/variance existence conditions:** Pareto
13. **Series vs parallel reliability**

If you want to practice properly, **don't try all 70+ questions at once**. Start with the **14 distributions' formula/identification questions**, and then do the numerical problems. I can also give you a **30-question mixed test with no indication of which distribution to use**, which would be much closer to an actual exam.
