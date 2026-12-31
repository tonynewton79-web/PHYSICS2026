import os,sys,pathlib,subprocess
os.chdir(pathlib.Path(__file__).resolve().parent)
os.environ['OPENBLAS_NUM_THREADS']='1'
for script in ('prepare','science','linked','tests'):
    subprocess.run([sys.executable,script+'.py'],check=True)
