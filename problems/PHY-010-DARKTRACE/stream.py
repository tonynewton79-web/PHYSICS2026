from galaxy import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def arrayforce(p,time,bar=1.):
 x,y,z=p;r=np.linalg.norm(p,axis=0)
 B=np.hypot(z,.28);D=np.sqrt(x*x+y*y+(3+B)**2)
 H=G*6e11;M=G*6.8e10;A=G*5e9
 pot=-A/(r+.5)-M/D-H*np.log1p(r/16)/r
 acc=-p*(A/(r+.5)**2+H*(np.log1p(r/16)-r/(16+r))/r**2)/r-M*np.array([x,y,z*(3+B)/B])/D**3
 angle=2*(omega*time+.45);c=np.cos(angle);s=np.sin(angle)
 q=c*(x*x-y*y)+2*s*x*y
 grad=2*np.array([c*x+s*y,s*x-c*y,0*x])
 w=r*r+9;scale=bar*G*1e10*9/w**2.5
 return pot-scale*q,acc+scale*(grad-5*q*p/w)
def evolve(N,bar):
 P=(gal.T@(sun+8.5*n))[:,None];V=(gal.T@(-43*n-268*t))[:,None]
 p0=P.copy();dt=.6/N
 rng=np.random.default_rng(350)
 for k in range(2*N):
  h=-dt if k<N else dt
  time=-k*dt if k<N else (k-2*N)*dt
  if k>=N and k%(N//60)==0:
   dr=np.repeat([-.05,.05],4)*P[:,0:1]/np.linalg.norm(P[:,0])
   P=np.hstack((P,P[:,0:1]+dr));V=np.hstack((V,V[:,0:1]+rng.normal(size=(3,8))*.6))
  V+=h/2*arrayforce(P,time,bar)[1];P+=h*V;V+=h/2*arrayforce(P,time+h,bar)[1]
 assert np.linalg.norm(P[:,0:1]-p0)<1e-6
 return P[:,1:].T
if __name__=='__main__':
 a=evolve(2400,1);b1=evolve(4800,1);b0=evolve(4800,0)
 print('rms kpc',*[np.sqrt(np.mean(np.sum((b1-x)**2,axis=1))) for x in (a,b0)])
 fig,ax=plt.subplots(figsize=(7.4,2.65),layout='constrained')
 for data,color,label in [(b0,'#bd5d33','Axisymmetric'),(b1,'#125774','With rotating bar')]:
  d=data@gal.T-sun
  ax.scatter(np.degrees(np.arctan2(d[:,1],d[:,0])),np.degrees(np.arcsin(d[:,2]/np.linalg.norm(d,axis=1))),s=6,c=color,alpha=.65,label=label)
 ax.set(xlabel='Stream longitude (deg)',ylabel='Latitude (deg)');ax.legend(frameon=False,ncol=2,fontsize=8)
 fig.savefig('stream.pdf')
