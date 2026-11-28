import numpy as np, json, base64
from scipy.ndimage import gaussian_filter1d, map_coordinates
t=np.load('trk.npy'); E,N,ele,d=t.T
# 1) light time smoothing to kill jitter while stopped
Es=gaussian_filter1d(E,1.5,mode='nearest'); Ns=gaussian_filter1d(N,1.5,mode='nearest')
# 2) drop points closer than 1.5 m to previous kept
keep=[0]
for i in range(1,len(Es)):
  if np.hypot(Es[i]-Es[keep[-1]],Ns[i]-Ns[keep[-1]])>=1.5: keep.append(i)
Es,Ns,el=Es[keep],Ns[keep],ele[keep]
dd=np.r_[0,np.cumsum(np.hypot(np.diff(Es),np.diff(Ns)))]
print('after dejitter',dd[-1],len(Es))
# 3) snap the return leg onto the outbound approach (shared 500 m)
out=dd<560; OE,ON=Es[out],Ns[out]
def proj(px,py):
  ax,ay=OE[:-1],ON[:-1]; bx,by=OE[1:],ON[1:]
  ex,ey=bx-ax,by-ay; tt=np.clip(((px-ax)*ex+(py-ay)*ey)/(ex*ex+ey*ey),0,1)
  qx,qy=ax+ex*tt,ay+ey*tt; k=np.argmin((qx-px)**2+(qy-py)**2); return qx[k],qy[k],np.hypot(qx[k]-px,qy[k]-py)
ret=np.where(dd>dd[-1]-560)[0]
for i in ret:
  qx,qy,dist=proj(Es[i],Ns[i])
  if dist<12:
    w=min(1,(dd[i]-(dd[-1]-560))/40)  # blend in over 40 m
    Es[i]=Es[i]*(1-w)+qx*w; Ns[i]=Ns[i]*(1-w)+qy*w
# also close the loop: last point = first
Es[-1],Ns[-1]=Es[0],Ns[0]
# 4) resample at 1 m, smooth sigma 3 m, resample at DS
dd=np.r_[0,np.cumsum(np.hypot(np.diff(Es),np.diff(Ns)))]
s1=np.arange(0,dd[-1],1.0)
E1=np.interp(s1,dd,Es); N1=np.interp(s1,dd,Ns)
E1=gaussian_filter1d(E1,3,mode='wrap'); N1=gaussian_filter1d(N1,3,mode='wrap')
d1=np.r_[0,np.cumsum(np.hypot(np.diff(E1),np.diff(N1)))]
L=float(round(d1[-1]+np.hypot(E1[0]-E1[-1],N1[0]-N1[-1])))
DS=4.0; NT=int(round(L/DS)); DS=L/NT
sk=np.arange(NT)*DS
EK=np.interp(sk,d1,E1); NK=np.interp(sk,d1,N1)
# 5) lidar elevation: 1 m DEM, median of 3x3 m around point, smoothed along track
dem=np.load('dem1m.npy'); x0,y0=586700,5262900
col=EK-x0; row=y0-NK
samp=[]
for oy in (-1,0,1):
  for ox in (-1,0,1):
    samp.append(map_coordinates(dem,[row+oy,col+ox],order=1))
hl=np.median(np.array(samp),axis=0)
hs=gaussian_filter1d(hl,2.5,mode='wrap')   # sigma 10 m
g=np.gradient(np.r_[hs[-1],hs,hs[0]],DS)[1:-1]
gpx=np.interp(sk,dd*(L/dd[-1]),el)
print('L',L,'NT',NT,'DS',DS)
print('lidar min/max',hs.min(),hs.max(),'gpx',gpx.min(),gpx.max())
climb=np.sum(np.clip(np.diff(np.r_[hs,hs[0]]),0,None)); print('climb lidar',climb,'gpx',np.sum(np.clip(np.diff(gaussian_filter1d(gpx,3)),0,None)))
print('max grade',g.max(),g.min(), 'p95',np.percentile(g,95),np.percentile(g,5))
print('diff lidar-gpx mean/std',np.mean(hs-gpx),np.std(hs-gpx))
E0=(EK.min()+EK.max())/2; N0=(NK.min()+NK.max())/2
E0=round(E0);N0=round(N0)
print('center',E0,N0,'xrange',EK.min()-E0,EK.max()-E0,'zrange',-(NK.max()-N0),-(NK.min()-N0))
np.savez('trail.npz',x=EK-E0,z=-(NK-N0),h=hs,L=L,NT=NT,E0=E0,N0=N0,gpx=gpx)
