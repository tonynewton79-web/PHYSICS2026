# DARKTRACE | two working papers, 31 December 2026
Tony Newton. Research drafts for independent review. No dark matter detection or unconditional exclusion. See AUDIT.md.
Run bash run.sh in this directory with Python 3.12, dependencies in requirements.txt and a working TeX Live installation. The journal input tables are retrieved by prepare.py if absent. Archived offline inputs are in the private email package. No API keys. Outputs include theory.pdf, observation.pdf, components.csv, pairs.csv and conditional.csv. Use python tests.py after running science.py. All scripts use the current directory.

## PHY-010 | Identifiability of GD-1 encounters
* [Paper I](theory.pdf) | [source](theory.tex) | CONDITIONAL. A linked-offset linear system identifies the squared radius under full rank. Rank deficiency yields a feasible interval. Combining projection with Gaussian testing gives a worst-case precision limit. The two-point principle is established statistics. Originality of the linked application is unverified.
* [Paper II](observation.pdf) | [source](observation.tex) | NUMERICAL. The observed regional velocity shift is calibration-sensitive. Both Gaussian baselines fail the 5 percent global residual check. No physical exclusion or proof of a perturber.
* Expected run: 155 regional objects, 9 pairs, 2 passing test summaries, 224 conditional intervals containing zero. Numerical data in tests.log.
* Next requirement: verify corrected DR2 rows and survey zero points before fitting a dynamical perturber.
