import numpy as np, json, base64
from scipy.ndimage import map_coordinates, gaussian_filter
t=np.load('trail.npz'); dem=np.load('dem1m.npy'); far=np.load('far40.npy')
E0,N0=int(t['E0']),int(t['N0'])
print(E0,N0)
dems=gaussian_filter(dem,1.2)
xs=-784+4*np.arange(393); zs=-1554+4*np.arange(778)
X,Z=np.meshgrid(xs,zs)            # rows = z (north -> south)
E=X+E0; N=-Z+N0
col=E-586700; row=5262900-N
near=map_coordinates(dems,[row,col],order=1)
print('near',near.shape,near.min(),near.max())
nq=np.round((near-100)*20).astype('<u2')
fq=np.round(far[50:450,50:450]*10).clip(0,65535).astype('<u2')
# far x origin: cell k center x = (587554-10000+20+40k)-E0
fx0=(587554-10000+20+40*50)-E0; fz0=-((5261201+10000-20-40*50)-N0)
print('far origin',fx0,fz0)
d={'name':'Raging River','L':float(t['L']),'NT':int(t['NT']),
 'x':[round(float(v),2) for v in t['x']],'z':[round(float(v),2) for v in t['z']],'h':[round(float(v),2) for v in t['h']],
 'near':{'x0':-784,'z0':-1554,'step':4,'nx':393,'nz':778,'off':100,'scale':20,'b64':base64.b64encode(nq.tobytes()).decode()},
 'far':{'x0':fx0,'z0':fz0,'step':40,'nx':400,'nz':400,'off':0,'scale':10,'b64':base64.b64encode(fq.tobytes()).decode()},
 'src':'USGS 3DEP 1 m lidar DEM (WA King County 2021) + 1/3 arc-second DEM; line from GPX'}
s=json.dumps(d,separators=(',',':'))
open('trail.json','w').write(s); print(len(s))
