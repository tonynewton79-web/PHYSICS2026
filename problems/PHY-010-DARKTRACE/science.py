from model import *
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from scipy.special import logsumexp
from scipy.linalg import solve_triangular
from scipy.optimize import minimize
from astropy.coordinates import Galactocentric
mpl.rcParams.update({'font.size':9,'axes.spines.top':False,'axes.spines.right':False,'axes.titlelocation':'left','axes.titleweight':'bold','axes.labelcolor':'#173754'})
blue='#125774';red='#bc502e'
r,d,L,B,Y,E,F=np.loadtxt('EDR.txt',skiprows=34,usecols=range(1,8)).T
co=SkyCoord(r,d,unit='deg')
dist=co.match_to_catalog_sky(SkyCoord(ra,dec,unit='deg'))[1].arcsec
sel=(dist>3)&(F<-1.8)&(F>-4)&(abs(B)<1.5)&(L>=min(l))&(L<=max(l))&(E>0)
assert len(L)==261 and sel.sum()==155
L,B,Y,E=[v[sel] for v in (L,B,Y,E)]
A=co[sel].galactic.cartesian.xyz.value.T
base=np.vander((L+40)/45,4)@beta
Z=Y-base-A@[12.9,245.6,7.78]
assert np.isclose(np.median(Z),-8.19437515449)
for solar in ([12.9,245.6,7.78],[11,244,7],[11.1,232.24,7.25],[11.1,252.24,7.25]):
 print('solar',solar,np.median(Y-base-A@solar))
print('constant/dipole singular values',np.linalg.svd(np.c_[np.ones(len(L)),A],compute_uv=False))
def mixture(width,trend):
 def objective(p,ret=False):
  delta=p[0]+p[1]*(L+25)/25
  weights=np.array([.7*(1-p[2]),.3*(1-p[2]),p[2]])
  q=np.asarray([norm.logpdf(Z,delta,np.hypot(E,s)) for s in (2.49,6.13)]+[norm.logpdf(Y,0,np.hypot(E,width))]).T+np.log(weights)
  a=logsumexp(q,axis=1)
  return np.exp(q-a[:,None]) if ret else -a.sum()
 fits=[minimize(objective,[i,0,.3],bounds=[(-50,50),(-40,40) if trend else (0,0),(.001,.999)]) for i in (-15,0,15)]
 opt=min(fits,key=lambda x:x.fun)
 assert opt.success
 w=objective(opt.x,True);assert np.allclose(w.sum(1),1)
 print(width,trend,opt.x, opt.fun,w.sum(0))
 return opt.x,w
for width in (80,120,180):mixture(width,False)
p,w=mixture(120,True)
np.savetxt('components.csv',np.c_[L,B,Y,E,Z,w],delimiter=',',header='longitude,latitude,GSR,error,residual,cold,hot,field')
fig,ax=plt.subplots(1,2,figsize=(9,3.25),layout='constrained')
ax[0].scatter(L,Y,s=10,color=blue); ax[0].set(title='A   Regional velocity sample',ylabel='GSR velocity (km/s)',xlabel='Stream longitude (deg)')
ax[1].scatter(L,Z,c=w[:,2],s=14,cmap='coolwarm',vmin=0,vmax=1)
xx=np.linspace(min(L),max(L));ax[1].plot(xx,p[0]+p[1]*(xx+25)/25,color='black');ax[1].axhline(0,ls=':',color='grey')
ax[1].set(title='B   Forecast residuals, central range',ylabel='Observed minus predicted (km/s)',xlabel='Stream longitude (deg)',ylim=(-42,42))
print('outside',sum(abs(Z)>42))
fig.savefig('velocity.pdf')
# Gaussian submodel simultaneous band
S=(np.radians(l[:,None]-np.arange(-65,-9,2))*8500)
G=.00430091
def bound(corr):
 err=np.hypot(e,3.09)
 C=np.diag(err**2)+corr**2*np.exp(-abs(l[:,None]-l)/5)
 W=np.linalg.inv(np.linalg.cholesky(C));Q=np.linalg.qr(W@X)[0]
 P=(np.eye(len(y))-Q@Q.T)@W
 R=P@y
 print('Q, p',R@R, __import__('scipy').stats.chi2.sf(R@R,63))
 results=[]
 for a in [0,20,80,160]:
  t=P@(-2*G/200*S/(S**2+60**2+a*a))
  se=1/np.linalg.norm(t,axis=0);m=(R@t)*se**2
  c=norm.isf(.05/(2*112))
  assert np.allclose(P@X,0,atol=1e-9)
  results.extend(zip(np.arange(-65,-9,2),[a]*28,m,se,m-c*se,m+c*se))
 out=np.array(results)
 print('max |z|, c, range U',max(abs(out[:,2]/out[:,3])),c,out[:,5].min(),out[:,5].max())
 return out
D=bound(0);D2=bound(5)
np.savetxt('conditional.csv',np.c_[D,D2[:,4:]],delimiter=',',header='centre,a,Mhat,se,low,high,low_corr,high_corr')
allrows=np.loadtxt('EDR.txt',skiprows=34,usecols=range(1,7))
obj=SkyCoord(allrows[:,0],allrows[:,1],unit='deg')
idx,sep,_=obj.match_to_catalog_sky(SkyCoord(ra,dec,unit='deg'))
m=sep.arcsec<=3
diff=allrows[m,4]-y[idx[m]]-obj[m].galactic.cartesian.xyz.value.T@[12.9,245.6,7.78]
sig=np.hypot(allrows[m,5],e[idx[m]])
print('pairs',len(set(idx[m])),np.round(diff,2),np.median(diff),np.average(diff,weights=sig**-2),sum(sig**-2)**-.5)
np.savetxt('pairs.csv',np.c_[idx[m],sep.arcsec[m],diff,sig],delimiter=',',header='H_index,separation_arcsec,difference,error')
