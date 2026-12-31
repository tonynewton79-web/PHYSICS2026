import numpy as np
from scipy.stats import norm
from stream import arrayforce,force
from model import *
from scipy.integrate import quad
p=np.array([[1.,3.,-5.],[3.,-2.,1.]]).T
for bar in (0,1):
 assert np.allclose(arrayforce(p,.13,bar)[1].T,[force(i,.13,bar)[1] for i in p.T])
a=np.loadtxt('components.csv',delimiter=',',skiprows=1)
assert a.shape==(155,8) and np.allclose(a[:,-3:].sum(1),1)
assert np.isclose(a[:,-1].sum(),44.50396536)
d=np.loadtxt('pairs.csv',delimiter=',',skiprows=1)
assert len(set(d[:,0]))==9 and np.isclose(np.average(d[:,2],weights=1/d[:,3]**2),-5.7168081965)
out=np.loadtxt('conditional.csv',delimiter=',',skiprows=1)
assert len(out)==112
for sigma,idx in [(0,4),(5,6)]:
 C=np.diag(e**2+3.09**2)+sigma**2*np.exp(-np.abs(l[:,None]-l)/5)
 I=np.linalg.inv(C)
 for row in out:
  centre,radius=row[:2];s=np.deg2rad(l-centre)*8500
  f=-2*.00430091*s/200/(s*s+3600+radius**2)
  design=np.c_[X,f*1e7]
  cov=np.linalg.inv(design.T@I@design)
  m=(cov@design.T@I@y)[-1]*1e7
  assert np.allclose(row[idx:idx+2],m+np.array([-1,1])*norm.ppf(1-.05/224)*1e7*np.sqrt(cov[-1,-1]),rtol=1e-8)
  assert row[idx]<0<row[idx+1]
for D in (0.,.3,1.,3.):
 overlap=quad(lambda x:min(norm.pdf(x),norm.pdf(x-D)),-12,12,points=[D/2])[0]
 assert np.isclose(overlap,2*norm.sf(D/2))
for rho in (-.4,0,.8):
 C=np.array([[1,rho],[rho,1]])
 assert np.isclose(np.ones(2)@np.linalg.inv(C)@np.ones(2),2/(1+rho))
assert 60**2+80**2==100**2
print('PASS: independent GLS, both covariances, all 224 intervals, overlap, correlation, geometry, paired velocities, mixture, forces')
