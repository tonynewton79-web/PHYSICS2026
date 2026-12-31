import pathlib,urllib.request as u,hashlib,csv
from astropy.coordinates import SkyCoord
from astropy import units
prefix='https://content.cld.iop.org/journals/0004-637X/'
if not pathlib.Path('H.csv').exists():
 rows=[r.split() for r in u.urlopen(prefix+'877/1/13/revision1/apjab158at4_mrt.txt').read().decode().splitlines() if r.startswith('J')]
 c=SkyCoord([r[0][1:12]+' '+r[0][12:] for r in rows],unit=(units.hourangle,units.deg))
 with open('H.csv','w') as h:
  w=csv.writer(h);w.writerow('name ra dec rv err G pmra pmdec'.split())
  for x,r in zip(c,rows):w.writerow([r[0],x.ra.deg,x.dec.deg,r[7],r[8],r[1],r[10],r[12]])
if not pathlib.Path('EDR.txt').exists():u.urlretrieve(prefix+'980/1/71/revision1/apjada690t4_mrt.txt','EDR.txt')
