from orbit import *
G=4.30091e-6
omega=40.
def force(p,time,bar=1.):
 x,y,z=p;r=np.linalg.norm(p)
 B=np.hypot(z,.28);D=np.sqrt(x*x+y*y+(3+B)**2)
 H=G*6e11;M=G*6.8e10;A=G*5e9
 pot=-A/(r+.5)-M/D-H*np.log1p(r/16)/r
 acc=-p*(A/(r+.5)**2+H*(np.log1p(r/16)-r/(16+r))/r**2)/r-M*np.array([x,y,z*(3+B)/B])/D**3
 angle=2*(omega*time+.45);c=np.cos(angle);s=np.sin(angle)
 q=c*(x*x-y*y)+2*s*x*y
 grad=2*np.array([c*x+s*y,s*x-c*y,0])
 w=r*r+9;scale=bar*G*1e10*9/w**2.5
 return pot-scale*q,acc+scale*(grad-5*q*p/w)
def integrate(bar,tol):
 p=sun+8.5*n;v=-43*n-268*t
 initial=np.r_[gal.T@p,gal.T@v]
 def rhs(time,X):return np.r_[X[3:],force(X[:3],time,bar)[1]]
 sol=solve_ivp(rhs,[0,.25],initial,method='DOP853',rtol=tol,atol=tol,t_eval=np.linspace(0,.25,301))
 assert sol.success
 J=np.array([force(X[:3],time,bar)[0]+.5*X[3:]@X[3:]-omega*np.cross(X[:3],X[3:])[2] for X,time in zip(sol.y.T,sol.t)])
 print(bar,tol,np.ptp(J)/abs(J[0]))
 return sol.y
if __name__=='__main__':
 p=np.array([7.,4.,1.])
 a=force(p,.12)[1]
 g=np.array([(force(p+h,.12)[0]-force(p-h,.12)[0])/2e-4 for h in np.eye(3)*1e-4])
 assert np.allclose(a,-g,rtol=1e-7)
 X=integrate(1,1e-10);Z=integrate(1,1e-12);Y=integrate(0,1e-12)
 print('final position difference kpc, tolerance and bar',np.linalg.norm(X[:3,-1]-Z[:3,-1]),np.linalg.norm(Y[:3,-1]-Z[:3,-1]))
