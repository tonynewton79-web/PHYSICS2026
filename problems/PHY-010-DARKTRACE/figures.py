import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.stats import norm
import numpy as np
plt.rcParams.update({'font.size':9,'axes.spines.top':False,'axes.spines.right':False})
fig,ax=plt.subplots(1,2,figsize=(8,2.95),layout='constrained')
x=np.linspace(-400,400,301); k=430.091/(x**2+100**2)
ax[0].plot(x,-k*x,color='#125774',label='Extended')
ax[0].plot(x,-430.091*x/(x*x+60**2+80**2),'--',color='#cf5b25',label='Compact')
ax[0].legend(frameon=False); ax[0].set(xlabel='Stream distance (pc)',ylabel='Longitudinal kick (km/s)',title='Same impulse at every position')
D=np.linspace(0,5); ax[1].plot(D,np.sqrt(norm.sf(D/2)/2),color='#125774')
ax[1].axhline(.5,ls=':',color='grey');ax[1].set(xlabel='Whitened separation D',ylabel='RMSE bound / radius gap',title='Two-point precision limit',ylim=(0,.55))
fig.savefig('limits.pdf')
d=np.loadtxt('conditional.csv',delimiter=',',skiprows=1)
fig,ax=plt.subplots(figsize=(7,2.65),layout='constrained')
for i,c in [(0,'#125774'),(80,'#bc502e')]:
 a=d[d[:,1]==i]
 for j,ls in [(5,'-'),(7,'--')]:ax.plot(a[:,0],a[:,j]/1e6,ls,color=c,label=f'{i} pc, '+('independent' if j==5 else 'correlated'))
ax.set(xlabel='Test centre (deg)',ylabel='Upper endpoint (million solar masses)',yscale='log')
ax.legend(frameon=False,ncol=2,fontsize=8);fig.savefig('bands.pdf')
