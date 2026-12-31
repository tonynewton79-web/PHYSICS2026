set -eu
export OPENBLAS_NUM_THREADS=1
python prepare.py
sha256sum -c inputs.sha256
for x in model external sensitivity science galaxy stream figures linked tests; do python "$x.py"; done
for x in theory observation; do
 for i in 1 2; do pdflatex -halt-on-error -interaction=nonstopmode "$x.tex" > "$x.build"; done
done
