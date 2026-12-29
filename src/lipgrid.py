"""Closed and open lips share corners. Sample the ink along the normal to each curve."""
import numpy as np
from tree import indices
def lipmesh(r,M,F,V):
    id=r['id'];line=id in ['LipTop','LipBottom','Closed']
    nx=36;ny=6 if line else 12
    theta=np.linspace(0,np.pi,nx+1)
    u,b=-np.cos(theta),np.sin(theta)
    def pos(d):
        a=d[M];f=d[F];v=d[V]
        half=max(7.8,11.35+10.75*a+f*(2.1+6*a)+v*(2.8+4.1*a))
        x=478+u*half
        q=b*b;mid=601.6+1.25*a+(2.7-(6.8 if f>0 else 2.2)*f)*(1-2*q)*(1-a*.48)-3.8*a*f
        top=mid-a*(11.3*b+1.6*q);bot=mid+a*(20.65*b+2.7*q)
        if line:
            y=mid if id=='Closed' else (top if id=='LipTop' else bot)
            # Nested elliptical rims around a common, curved centreline.
            # A constant-radius normal offset folds the inside of tight corners
            # when the aperture is below a few pixels. First keep the ink vertical,
            # then fan it out along the end caps as the jaw opens.
            radius={'LipTop':2.18,'LipBottom':1.93,'Closed':2.25}[id]
            vtx=np.linspace(-radius,radius,ny+1)[:,None]
            if id=='Closed':
                xx=x+np.zeros_like(vtx);yy=y+vtx
                xx[:,0]-=.3;xx[:,-1]+=.3
            else:
                sign=-1 if id=='LipTop' else 1
                k=min(1,max(0,(a-.14)/.56))
                k=k*k*(3-2*k)
                xx=x+u*vtx*k*sign
                # Keep the expression's smile curve parallel even at narrow vowels.
                z=(xx-478)/half
                centre=601.6+1.25*a+(2.7-(6.8 if f>0 else 2.2)*f)*(2*z*z-1)*(1-a*.48)-3.8*a*f
                yy=centre+(y-mid)+vtx*(1-k+k*b)
            return np.stack([xx,yy],-1).reshape(-1,2)
        t=np.linspace(0,1,ny+1)[:,None]
        return np.stack([np.broadcast_to(x,(ny+1,nx+1)),top+t*(bot-top+.02)],-1).reshape(-1,2)
    if line:
        # All along the curve, use the physical width and natural antialias of the painted stroke.
        x,y,rad={'Closed':(478,599.3,2.8),'LipTop':(478,587.5,2.25),'LipBottom':(478,624,2.)}[id]
        sx=x+u*.36;sy=y+np.linspace(-rad,rad,ny+1)[:,None]
    else:
        # The opening is the clip source. Inset the source so the opaque field reaches its ink.
        if id=='Cavity':
            sx=478+u*12.0
            sy=591+np.linspace(0,1,ny+1)[:,None]*22
        elif id=='Tongue':
            sx=478+u*22.5
            sy=590+np.linspace(0,1,ny+1)[:,None]*(34*b**.89)
        else:
            sx=478+u*23
            sy=588+2.5*u**2+np.linspace(0,1,ny+1)[:,None]*(37*b**.89)
    x0,y0,w,h=r['at']
    xx=x0+np.clip((sx-r['x'])*2,.25,w-.25)
    yy=y0+np.clip((sy-r['y'])*2,.25,h-.25)
    uv=np.stack(np.broadcast_arrays(xx/4096,1-yy/4096),-1).reshape(-1,2)
    return pos({M:0,F:0,V:0}),uv,indices(nx,ny),lambda p,d:pos(d)
