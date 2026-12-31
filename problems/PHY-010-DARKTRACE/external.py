from model import *
import pathlib,urllib.request as u
file=pathlib.Path('EDR.txt')
if not file.exists():u.urlretrieve('https://content.cld.iop.org/journals/0004-637X/980/1/71/revision1/apjada690t4_mrt.txt',file)
a=np.loadtxt(file,skiprows=34,usecols=range(1,8))
r,d,L,B,Y,E,F=a.T
co=SkyCoord(r,d,unit='deg')
dist=co.match_to_catalog_sky(SkyCoord(ra,dec,unit='deg'))[1].arcsec
take=(dist>3)&(F<-1.8)&(F>-4)&(abs(B)<1.5)&(L>=min(l))&(L<=max(l))&(E>0)
print(len(L),sum(dist<=3),take.sum())
pred=np.vander((L+40)/45,4)@beta+np.array([12.9,245.6,7.78])@co.galactic.cartesian.xyz.value
np.savetxt('external.csv',np.c_[L,B,Y,E,F,dist,pred,take],delimiter=',',header='longitude,latitude,vgsr,error,feh,nearest_H_arcsec,forecast,used')
z=np.clip(((Y-pred)/np.hypot(E,4))[take],-2,2)
q=L[take,None]-np.arange(-65,-9,2)
A=np.column_stack([f/(1+(q/h)**2) for h in (1,2,4) for f in (q/h,np.ones_like(q))])
A/=np.linalg.norm(A*z[:,None],axis=0)
obs=max(abs(z@A))
rng=np.random.default_rng(31031)
count=sum(sum(np.max(abs((rng.choice([-1,1],(1000,len(z)))*z)@A),axis=1)>=obs-1e-10) for _ in range(50))
print('max stat, global p',obs,(1+count)/50001,'median residual',np.median((Y-pred)[take]))
