import numpy as np
L,B,Y,E,F,D,pred,take=np.loadtxt('external.csv',delimiter=',',skiprows=1).T
rng=np.random.default_rng(435)
for limit in [1.5,.5]:
 sel=take.astype(bool)&(abs(B)<limit)
 l=L[sel];z=np.clip(((Y-pred)/np.hypot(E,4))[sel],-2,2)
 q=l[:,None]-np.arange(-65,-9,2)
 T=np.column_stack([f/(1+(q/h)**2) for h in (1,2,4) for f in (q/h,np.ones_like(q))])
 for k in [0,1,3]:
  X=np.vander(l,k+1)
  Q=np.linalg.qr(X)[0]
  A=T-Q@(Q.T@T)
  r=z-Q@(Q.T@z)
  A/=np.linalg.norm(A*r[:,None],axis=0)
  i=abs(r@A).argmax();obs=abs(r@A)[i]
  count=sum(sum(np.max(abs((rng.choice([-1,1],(1000,len(z)))*r)@A),axis=1)>=obs) for _ in range(20))
  print(limit,len(z),k,obs,(count+1)/20001,-65+2*(i%28))
