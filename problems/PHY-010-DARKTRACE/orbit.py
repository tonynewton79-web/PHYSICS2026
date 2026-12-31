from data import *
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares
from scipy.stats import chi2
gal=R@SkyCoord([0,90,0],[0,0,90],unit='deg',frame='galactic').icrs.cartesian.xyz.value
sun=gal@[-8.2,0,.02];vs=gal@[11,244,7]
L=np.radians(l);l0=np.radians(-35)
n=np.array([np.cos(l0),np.sin(l0),0]);t=np.array([-n[1],n[0],0]);z=np.array([0,0,1])
def calc(p,vc,tol=1e-8):
 d,b0,vr,vt,vb=p
 r0=d*(n*np.cos(b0)+z*np.sin(b0));init=np.r_[r0,vr*n+vt*t+vb*z]
 def rhs(a,X):
  r=X[:3];v=X[3:];g=sun+r
  return np.r_[v,-vc**2*g/(g@g)]*((r[0]**2+r[1]**2)/(r[0]*v[1]-r[1]*v[0]))
 A=np.empty((6,len(l)))
 for cond in [L<l0,L>=l0]:
  edge=L[cond].min() if cond[0] else L[cond].max()
  sol=solve_ivp(rhs,(l0,edge),init,rtol=tol,atol=tol,dense_output=True,method='DOP853')
  if not sol.success:raise ValueError
  A[:,cond]=sol.sol(L[cond])
 r=A[:3];v=A[3:];unit=r/np.linalg.norm(r,axis=0)
 return np.sum((v-vs[:,None])*unit,axis=0),np.degrees(np.arcsin(unit[2]))
if __name__=='__main__':
 for vc in [220,200,240]:
  err=np.hypot(e,3.09)
  def f(p):
   try:a,c=calc(p,vc)
   except ValueError:return np.full(2*len(l),1e4)
   return np.r_[(a-y)/err,(c-b)/.35]
  fit=least_squares(f,[8.5,0,-45,-230,0],bounds=([8.499999,-.1,-150,-400,-80],[8.500001,.1,50,-100,80]),x_scale='jac')
  a,c=calc(fit.x,vc);assert max(abs(calc(fit.x,vc,1e-11)[0]-a))<1e-4
  print(vc,fit.success,fit.x, np.sum(fit.fun**2),np.sum(fit.fun[:67]**2),chi2.sf(fit.fun@fit.fun,130),np.std(y-a),flush=True)
  np.savez('orbit%d.npz'%vc,j=fit.jac,r=-fit.fun,params=fit.x,rv=a,lat=c)
