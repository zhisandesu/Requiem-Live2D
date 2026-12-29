"""Hierarchical Cubism warp tree and parameter bindings. Coordinates in the original portrait's pixel frame."""
from pathlib import Path
import sys,itertools,math
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parent/'moclib'))
from autorig.build import RigBuilder,ArtMeshSpec
from autorig.mesh import Mesh
def grid(rect,nx,ny,reverse=False):
    x0,y0,x1,y1=rect
    y=np.linspace(y0,y1,ny+1)
    if reverse:y=y[::-1]
    return np.stack(np.meshgrid(np.linspace(x0,x1,nx+1),y),axis=-1).reshape(-1,2)
def indices(nx,ny):
    i=(np.arange(ny)[:,None]*(nx+1)+np.arange(nx)).reshape(-1,1)
    return (i+np.array([0,nx+1,1,1,nx+1,nx+2])).astype('uint16').ravel()
class Tree:
    def __init__(self,w=1440,h=1840,cx=482,cy=802):
        self.b=RigBuilder(w,h,1)
        self.cx,self.cy=cx,cy
        self.b.canvas.pixels_per_unit=h/2
        self.b.canvas.canvas_flag=1
        self.ppu=h/2
        self.defs=[]; self.ids={};self.parts={};self.pars={};self.labels={};self.meshes=[];self.w=w;self.h=h
    def param(self,id,keys,default=0,label=''):
        assert id not in self.pars and default in keys
        self.pars[id]=self.b.add_param(id,min(keys),max(keys),default,list(keys))
        self.labels[id]=label or id
    def part(self,name):
        if name not in self.parts:self.parts[name]=self.b.add_part('Part'+name)
        return self.parts[name]
    def local(self,p,parent):
        if parent is None:return (p-[self.cx,self.cy])/[self.ppu,-self.ppu]
        x,y,r,b=self.defs[self.ids[parent]]['rect']
        return (p-[x,b])/[r-x,y-b]
    def warp(self,name,group,parent,rect,nx,ny,params,fn,alpha=None):
        assert name not in self.ids and (not parent or parent in self.ids)
        i=len(self.defs); self.ids[name]=i
        self.defs.append(dict(name=name,parent=parent,rect=rect,nx=nx,ny=ny,params=params,fn=fn,alpha=alpha,part=self.part(group)))
    def cells(self,names):
        for vals in itertools.product(*(self.b.params[self.pars[n]].keys for n in names[::-1])):
            yield dict(zip(names,vals[::-1]))
    def art(self,name,group,parent,xy,uv,idx,params=(),fn=None,alpha=None,mask=None,texture=0):
        v=Mesh(self.local(xy,parent),uv.copy(),idx)
        def run(cell):
            d={n:self.b.params[self.pars[n]].keys[k] for n,k in zip(params,cell)}
            p=fn(xy,d) if fn else xy
            return self.local(p,parent)
        i=len(self.meshes)
        self.meshes.append(dict(name=name,group=group,params=params,parent=parent,alpha=alpha,mask=mask))
        self.b.add_mesh(ArtMeshSpec('Art'+name,v,self.part(group),texture_no=texture,draw_order=50+i,
              parent_deformer=self.ids.get(parent,-1),bound_params=[self.pars[n] for n in params],deform=run))
    def write(self,path):
        m=self.b.build();s=m.sections
        def append(k,v):
            s.setdefault(k,[]).append(v)
        def binding(names):
            if not names:return 0
            i=len(s['binding_src.key_table_idx_off'])
            append('binding_src.key_table_idx_off',len(s['key_table_idx_src.idx']))
            append('binding_src.key_table_idx_len',len(names))
            s['key_table_idx_src.idx'].extend(self.pars[n] for n in names)
            return i
        count=0
        for i,a in enumerate(self.defs):
            bi=binding(a['params']); nx,ny=a['nx'],a['ny']
            pts=grid(a['rect'],nx,ny,True)
            saved={}
            for k,v in dict(id='Warp'+a['name'],binding_idx=bi,visible=1,enable=1,parent_part_idx=a['part'],parent_deformer_idx=self.ids.get(a['parent'],-1),type=0,local_idx=i).items():append('deformer_src.'+k,v)
            start=count
            for d in self.cells(a['params']):
                pos=self.local(a['fn'](pts,d),a['parent'])
                append('warp_key_src.opacity',float(a['alpha'](d)) if a.get('alpha') else 1.)
                # Static keyforms can share their vertex buffer. The same registered
                # endpoint may be reached through multiple motion paths.
                signature=pos.astype('<f4').tobytes()
                if signature not in saved:
                    saved[signature]=len(s['key_pos_src.xy'])
                    s['key_pos_src.xy'].extend(pos.reshape(-1).tolist())
                    s['key_pos_src.xy'].extend([0.]*((-len(s['key_pos_src.xy']))%16))
                append('warp_key_src.key_pos_off',saved[signature])
                count+=1
            for k,v in dict(binding_idx=bi,keyform_off=start,key_len=count-start,vertex_count=len(pts),row=ny,col=nx,quad_transform=1).items():append('warp_src.'+k,v)
        for k,n in dict(deformers=len(self.defs),warps=len(self.defs),warp_keyforms=count,keyform_pos=len(s['key_pos_src.xy']),key_table_idx=len(s['key_table_idx_src.idx']),bindings=len(s['binding_src.key_table_idx_off'])).items():m.set_count(k,n)
        ids=[a['name'] for a in self.meshes]
        assert len(set(ids))==len(ids)
        maskidx=[]
        for i,a in enumerate(self.meshes):
            if a['mask']:
                s['art_mesh_src.mask_off'][i]=len(maskidx);s['art_mesh_src.mask_len'][i]=1;maskidx.append(ids.index(a['mask']))
            if a['alpha']:
                for j,d in enumerate(self.cells(a['params'])):
                    s['art_mesh_key_src.opacity'][s['art_mesh_src.keyform_off'][i]+j]=float(a['alpha'](d))
        m.set_count('masks',len(maskidx));s['mask_src.art_mesh_idx']=maskidx
        s['art_mesh_src.drawable_flag']=[4]*len(ids)
        Path(path).write_bytes(m.to_bytes())
if __name__=='__main__':
    t=Tree(1000,1000,500,500)
    t.param('ParamAngleX',[-30,0,30])
    t.warp('A','A',None,(0,0,1000,1000),4,5,['ParamAngleX'],lambda p,d:p+[d['ParamAngleX'],0])
    t.warp('B','A','A',(50,50,800,800),4,2,['ParamAngleX'],lambda p,d:p+[0,d['ParamAngleX']*2])
    p=grid((300,200,700,500),1,1)
    t.art('Mesh','A','B',p,p/1000,indices(1,1))
    t.write('work/smoke.moc3')
