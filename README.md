# Uniqueness in Law for Calibrated Local-Stochastic Volatility Models

**Adrien Portier** · Master's student in Actuarial Science, UCLouvain, Belgium

[![Paper PDF](https://img.shields.io/badge/Paper-PDF-b31b1b.svg)](paper/lsv-uniqueness-in-law.pdf)
[![Hexagon](https://img.shields.io/badge/Hexagon-2701.00240v1-0d7a72.svg)](https://hexagonmath.org/2701.00240v1)
[![Zenodo](https://zenodo.org/badge/DOI/10.5281/zenodo.25858559.svg)](https://doi.org/10.5281/zenodo.25858559)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0008--5975--0419-A6CE39.svg)](https://orcid.org/0009-0008-5975-0419)
[![Code license: Apache-2.0](https://img.shields.io/badge/Code-Apache--2.0-blue.svg)](LICENSE)
[![Paper license: CC BY 4.0](https://img.shields.io/badge/Paper_license-CC_BY_4.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)

The law of a calibrated local-stochastic volatility model enters its own equation through a conditional expectation. Vanilla prices determine the prices of path-dependent options only if this equation has one solution. The [paper](paper/lsv-uniqueness-in-law.pdf) proves uniqueness in law in two cases, for a volatility that need not be Markovian and for every ratio between its bounds.

## Two companion papers

| Paper | Question | Result | Preprint |
| :--- | :--- | :--- | :--- |
| [Convergence of the Particle Method](https://github.com/AdrienPortier/lsv-particle-convergence) | Does a solution exist, and does the particle method find it? | Solutions exist, and the method converges to the set of all solutions. | [Hexagon](https://hexagonmath.org/2701.00245v1)<br>[Zenodo](https://doi.org/10.5281/zenodo.25858454) |
| **This paper:** Uniqueness in Law | Is there only one solution? | Yes, for a volatility updated at fixed dates, and in continuous time after a first period with deterministic volatility, under the conditions of the paper. | [Hexagon](https://hexagonmath.org/2701.00240v1)<br>[Zenodo](https://doi.org/10.5281/zenodo.25858559) |

In the cases of the uniqueness paper, the calibrated model therefore exists, is unique, depends continuously on the market local volatility, and is the limit of the particle method. Both papers assume a known initial price and a market local volatility that is Hölder continuous, bounded and bounded away from zero, and both allow a volatility that is not Markovian.

## Scope of the results

| Case | Hypotheses on the volatility | Correlation |
| :--- | :--- | :--- |
| Volatility updated at fixed dates (Theorem 1.4) | Two positive bounds with an arbitrary ratio. For $\vert\rho\vert=1$, the volatility is a function of its Brownian motion and of independent noise, and its value at a date is predictable with an error that decreases like a power of the remaining time. | every $\rho\in[-1,1]$ |
| Continuous time (Theorem 1.3) | Two positive bounds with an arbitrary ratio. Diffusions, jump processes and rough volatilities. Deterministic during a first period, which may be arbitrarily short. | $\vert\rho\vert<1$ |
| Regularity (Theorem 1.2) | As in continuous time, without the first period. At positive times, the conditional law of the volatility given the price is Hölder continuous in every solution. | every $\rho\in[-1,1]$ |

Uniqueness remains open in general for a volatility without bounds and, in continuous time, for $\vert\rho\vert=1$ and for a volatility that moves from the initial time on.

## Numerical illustration

A fixed-point iteration is started from two opposite guesses for the conditional variance. The table gives the largest difference between the two results at the final time, over the central 99% of the prices.

| Correlation | After 1 iteration | After 3 iterations | After 6 iterations | After 9 iterations |
| :--- | ---: | ---: | ---: | ---: |
| −1 | 8.91 | 2.25 | 0.0224 | 0.00009 |
| −0.7 | 8.39 | 1.63 | 0.0094 | 0.00009 |
| 1 | 8.22 | 1.23 | 0.0089 | 0.00002 |

The two sequences meet. This is an observation for one discretized model, and the paper does not prove that the iteration converges. See [Figure 2](paper/lsv-uniqueness-in-law.pdf#page=33).

## Reproduce the results

From the repository root, use Python 3.12. One value of the correlation takes about one minute. The result is written to `rebuilt-picard_-0.7.json` and can be compared with the file in [data/](data/).

~~~bash
python -m pip install -r code/requirements.txt
python code/picard.py -0.7 200000
~~~

- [paper/](paper/) contains the compiled PDF and the standalone LaTeX source. Run pdfLaTeX three times to resolve the cross-references.
- [code/](code/) contains the script of the illustration.
- [data/](data/) contains its results for $\rho=-1$, $-0.7$ and $1$.

## Related papers

- [Constructive Existence of Calibrated Local-Stochastic Volatility Models](https://github.com/AdrienPortier/constructive-existence-of-calibrated-local-stochastic-volatility-models)
- [Exact Calibration of Local-Stochastic Volatility Models for Every Correlation](https://github.com/AdrienPortier/exponential-clock-lsv-calibration)

## Use of AI

This paper was written with extensive help from Claude Opus (Anthropic), an AI tool. It assisted with the proofs, the programs and the text. The author directed the work and is responsible for its content. The author has checked and understood some parts of the paper, but not all of them. The paper has not been peer reviewed, and corrections are welcome as issues in this repository.

## Citation

```bibtex
@misc{portier2027uniqueness,
  title  = {Uniqueness in Law for Calibrated Local-Stochastic Volatility Models},
  author = {Portier, Adrien},
  year   = {2027},
  note   = {Preprint, Hexagon 2701.00240v1},
  doi    = {10.5281/zenodo.25858559},
  url    = {https://hexagonmath.org/2701.00240v1}
}
```

## License

The paper is available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) and the code under the [Apache License 2.0](LICENSE).
