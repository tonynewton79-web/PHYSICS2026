set -ex
export OPENBLAS_NUM_THREADS=1
(cd 001; python impulse.py; python verify.py small.csv field.csv)
(cd 002; python audit.py; python blind.py; python window.py)
(cd 008; python inverse.py; python test.py)
(cd 014; python matchH.py; python experiment.py; python speed.py; python verify.py)
(cd 020; python orbit.py; python scan.py; python design.py; python adaptive.py)
(cd 026; for x in model external verify sensitivity galaxy bound; do python $x.py; done)
