from data import *
from scipy.special import expit
from scipy.stats import norm
X=np.vander((l+40)/45,4)
def fit(use):
 v=e[:,None]**2+np.array([2.49,6.13])**2
 w=use.astype(float)
 for _ in range(100):
  beta=np.linalg.lstsq(X*np.sqrt(w[:,None]),y*np.sqrt(w),rcond=None)[0]
  a=np.array([.7,.3])*np.exp(-.5*(y-X@beta)[:,None]**2/v)/np.sqrt(v)
  prob=a/a.sum(1)[:,None]
  nw=(prob/v).sum(1)*use
  if max(abs(nw-w))<1e-12:break
  w=nw
 return beta,prob,v
beta,prob,v=fit(np.ones(len(l),bool))
if __name__=='__main__':
 j=49
 print(beta,prob[:,1].mean(),prob[j],b[j],l[j])
 p=fit(np.arange(len(l))!=j)[0]
 res=y[j]-X[j]@p
 tail=np.array([.7,.3])@(2*norm.sf(abs(res)/np.sqrt(v[j])))
 print('loo pred, residual, tail,bonf',X[j]@p,res,tail,min(1,67*tail))
 np.savetxt('mixture.csv',np.c_[l,b,y,e,X@beta,prob[:,1]],delimiter=',',header='longitude,latitude,rv,error,fit,hot_probability')
