"""Secondary motion on the bow ribbons, both pigtails, wisps, bangs, cowlick and hem."""
import json
from pathlib import Path
out=Path(__file__).resolve().parents[1]/'Hush'
def ref(id):return {'Target':'Parameter','Id':'Param'+id}
def create():
    settings=[];names=[]
    # Radius, mobility, delay, acceleration, gain in local angle space, input contributions.
    def pendulum(target,title,length,mobile,delay,accel,gain,inputs,tip=None):
        i=len(settings)+1;identity='PhysicsSetting'+str(i)
        ins=[dict(Source=ref(name.lstrip('-')),Type='Angle' if name.endswith('Z') else 'X',Weight=amount,Reflect=name.startswith('-')) for name,amount in inputs]
        assert sum(x[1] for x in inputs)==100
        particle=lambda y,r:{'Position':{'X':0,'Y':y},'Mobility':mobile,'Delay':delay,'Acceleration':accel,'Radius':r}
        verts=[particle(0,0),particle(length,length)]
        outs=[dict(Destination=ref(target),VertexIndex=1,Scale=gain,Weight=100,Type='Angle',Reflect=False)]
        if tip:
            target2,size,free,lag,k,gain2=tip
            verts.append(dict(Position={'X':0,'Y':length+size},Mobility=free,Delay=lag,Acceleration=k,Radius=size))
            outs.append(dict(Destination=ref(target2),VertexIndex=2,Scale=gain2,Weight=100,Type='Angle',Reflect=False))
        settings.append(dict(Id=identity,Input=ins,Output=outs,Vertices=verts,Normalization={
            k:dict(Minimum=-x,Default=0,Maximum=x) for k,x in [('Position',11),('Angle',13)]}))
        names.append(dict(Id=identity,Name=title))
    common=[('AngleX',40),('AngleY',7),('AngleZ',32),('BodyAngleX',9),('AirFlow',12)]
    for i,side in enumerate('RL'):
        label='右左'[i]
        pendulum('Feather'+side,label+'上睫毛回弹',3.72+i*.19,.66,.63+i*.02,1.62,.48,[('Eye'+side+'Open',79),('AngleY',11),('EyeBallY',10)])
        dy=('-' if i==0 else '')+'BodyAngleY'
        spread=('-' if i==0 else '')+'TailSpread'
        # The tip output is the angle of link two relative to link one.
        pendulum('HairTail'+side,label+'马尾与发梢',14.6+i*1.3,.852-i*.013,.86-i*.038,1.12,3.15,
          [('AngleX',41),('AngleZ',29),('BodyAngleX',9),(dy,7),('AirFlow',9),(spread,5)],
          ('HairTip'+side,9.6+i*.7,.844,.87-i*.05,1.26,2.5))
        pendulum('HairDrag'+side,label+'末端余摆',14.1+i*.3,.858,.72+i*.051,1.23,2.25,
          [('AngleX',24),('AngleZ',21),('HairTail'+side,18),(spread,16),('AirFlow',21)])
        pendulum('HairSide'+side,label+'鬓发',9.5+i*1.1,.778,.86,1.26,3.05,common)
        pendulum('HairFront'+side,label+'刘海',7.63+i*1.11,.766,.83+i*.025,1.36,2.91,common)
        pendulum('HairBow'+side,label+'蝴蝶结',11+i,.776,.8,1.17,2.46,common)
        pendulum('HairWisp'+side,label+'外发丝',9.7+i*.86,.865,.882-i*.04,1.29,3.08,
          [('AngleX',27),('AngleZ',27),('AirFlow',19),(spread,12),('HairTail'+side,15)])
        pendulum('HairLoop'+side,label+'后侧细发',8.3+i,.79,.91,1.34,2.93,
          [('AirFlow',35),('AngleX',19),('AngleZ',23),(spread,23)])
        pendulum('HairInner'+side,label+'内翘发',8.75+i*.5,.85,.74+i*.039,1.3,2.93,
          [('HairTail'+side,19),('AngleZ',24),(dy,16),('AirFlow',19),('AngleX',22)])
        pendulum('HairRibbon'+side,label+'蝴蝶结垂带',10.1+i*1.8,.813,.769,1.14,2.93,
          [('AngleZ',32),('AngleX',25),('AirFlow',20),('HairBow'+side,23)])
    pendulum('HairCenter','中间碎发',7.11,.779,.85,1.42,2.91,[('AngleX',43),('AngleZ',31),('AngleY',11),('AirFlow',15)])
    pendulum('HairAhoge','头顶翘发',6.7,.841,.83,1.33,2.48,[('AngleX',39),('AngleY',20),('AngleZ',27),('AirFlow',14)])
    pendulum('HairAhogeBend','呆毛回弹',5.82,.837,.77,1.46,2.44,[('AngleY',31),('BodyAngleY',22),('HairAhoge',24),('AhogeMood',14),('AngleZ',9)])
    pendulum('Skirt','毛衣下摆',12.8,.71,.89,1.18,2.4,[('BodyAngleX',49),('BodyAngleZ',40),('Step',11)])
    n=len(settings)
    return dict(Version=3,Meta=dict(PhysicsSettingCount=n,TotalInputCount=sum(len(s['Input']) for s in settings),
               TotalOutputCount=sum(len(s['Output']) for s in settings),VertexCount=sum(len(s['Vertices']) for s in settings),Fps=60,EffectiveForces=dict(Gravity=dict(X=0,Y=-1),Wind=dict(X=0,Y=0)),
               PhysicsDictionary=names),PhysicsSettings=settings)
if __name__=='__main__':
    (out/'Hush.physics3.json').write_text(json.dumps(create(),ensure_ascii=False,separators=(',',':')),encoding='utf8')
