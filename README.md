# Uniqueness in Law for Calibrated Local-Stochastic Volatility Models

**Adrien Portier** · Master's student in Actuarial Science, UCLouvain, Belgium

[![Paper PDF](https://img.shields.io/badge/Paper-PDF-b31b1b.svg)](paper/calibrated-lsv-uniqueness.pdf) [![ORCID](https://img.shields.io/badge/ORCID-0009--0008--5975--0419-A6CE39.svg)](https://orcid.org/0009-0008-5975-0419)

The law of a calibrated local-stochastic volatility model enters its own equation through a conditional expectation. Vanilla prices determine the prices of path-dependent options only if this equation has one solution. The [paper](paper/calibrated-lsv-uniqueness.pdf) proves uniqueness in law in two cases, for a volatility that need not be Markovian and for every ratio between its bounds.

## Two companion papers

| Paper | Question | Result |
| :--- | :--- | :--- |
| [Convergence of the particle method](https://github.com/AdrienPortier/lsv-particle-convergence) | Does a solution exist, and does the particle method find it? | Solutions exist, and the method converges to the set of all solutions. |
| This paper | Is there only one solution? | Yes, in the two cases below. The model then exists, is unique, depends continuously on the market local volatility, and is the limit of the particle method (Theorem 1.7). |

## Scope of the results

| Case | Hypotheses on the volatility | Correlation |
| :--- | :--- | :--- |
| Volatility updated at fixed dates (Theorem 1.4) | Two positive bounds with an arbitrary ratio. For $\vert\rho\vert=1$, the value at a date is predictable with an error that decreases like a power of the remaining time. | every $\rho\in[-1,1]$ |
| Continuous time (Theorem 1.3) | Two positive bounds with an arbitrary ratio. Diffusions, jump processes and rough volatilities. Deterministic during a first period, which may be arbitrarily short. | $\vert\rho\vert<1$ |
| Regularity (Theorem 1.2) | As in continuous time, without the first period. At positive times, the conditional law of the volatility given the price is Hölder continuous in every solution. | every $\rho\in[-1,1]$ |

The initial price is known, and the market local volatility is Hölder continuous, bounded and bounded away from zero. Uniqueness remains open in general for a volatility without bounds and, in continuous time, for $\vert\rho\vert=1$ and for a volatility that moves from the initial time on.

## Illustration

Figure 2 of the paper starts a fixed-point iteration from two opposite guesses. The data of the figure are in [data/](data/). With Python 3.12, one value of the correlation takes about one minute:

~~~bash
python -m pip install -r code/requirements.txt
python code/picard.py -0.7 200000
~~~

- [paper/](paper/) contains the compiled PDF and the standalone LaTeX source. Run pdfLaTeX three times to resolve the cross-references.
- [code/](code/) contains the script of the illustration.
- [data/](data/) contains its results for $\rho=-1$, $-0.7$ and $1$.

## Related LSV papers

- [Constructive Existence of Calibrated Local-Stochastic Volatility Models](https://github.com/AdrienPortier/constructive-existence-of-calibrated-local-stochastic-volatility-models)
- [Exact Calibration of Local-Stochastic Volatility Models for Every Correlation](https://github.com/AdrienPortier/exponential-clock-lsv-calibration)
