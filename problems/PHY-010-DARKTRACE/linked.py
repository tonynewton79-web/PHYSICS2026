import numpy as np
c=np.array([[0,0],[1,0],[0,2]],float)
z=np.array([3,4]);a=8
q=a*a+np.sum((c-z)**2,axis=1)
h=(np.sum(c[1:]**2,axis=1)-q[1:]+q[0])/2
zz=np.linalg.solve(c[1:],h)
assert np.allclose(z,zz) and np.isclose(q[0]-zz@zz,a*a)
for t in np.linspace(0,np.sqrt(80),21):
 z0=np.array([3,np.sqrt(max(0.,80-t*t))])
 assert np.allclose(t*t+np.sum((c[:2]-z0)**2,axis=1),q[:2])
print('PASS: full-rank linked geometry and 21 equivalent radii')
