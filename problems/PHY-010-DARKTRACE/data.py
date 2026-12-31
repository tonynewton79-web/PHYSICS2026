import numpy as np
from astropy.coordinates import SkyCoord
from astropy import units as u
R=np.array([[-.4776303088,-.1738432154,.8611897727],[.510844589,-.8524449229,.111245042],[.7147776536,.4930681392,.4959603976]])
ra,dec,y,e=np.loadtxt('H.csv',delimiter=',',skiprows=1,usecols=(1,2,3,4)).T
x=R@SkyCoord(ra,dec,unit='deg').cartesian.xyz.value
l=np.degrees(np.arctan2(x[1],x[0]));b=np.degrees(np.arcsin(x[2]))
if __name__=='__main__':print(np.round(np.c_[l,b,y,e][::3],2));print(np.median(e))
