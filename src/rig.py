"""Make a Cubism 4 runtime model from the registered, trimmed layers and atlas.
All transforms return a fresh array. The native warp hierarchy carries secondary motion.
"""
from tree import Tree, grid, indices, np, Path, math
import json, re
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'Hush'
art=json.loads((ROOT/'src/art.json').read_text('utf8'))
t=Tree(1460,1840)
def dump(p,obj):
    p.parent.mkdir(exist_ok=True,parents=True)
    p.write_text(json.dumps(obj,ensure_ascii=False,indent=1),encoding='utf8')
def smooth(a,b,x):
    u=np.clip((x-a)/(b-a),0,1)
    return u*u*(3-2*u)
def xy(a,b):return np.stack((a,b),axis=-1)
def rot(p,c,degrees):
    a=np.deg2rad(degrees);co,si=np.cos(a),np.sin(a)
    x,y=(p-np.array(c)).T
    return xy(x*co-y*si,x*si+y*co)+c
def param(n,keys=(-1,0,1),default=0,cn=''):
    t.param('Param'+n,keys,default,cn)
    return 'Param'+n
X,Y,Z=[param('Angle'+s,[-a,0,a],0,n) for s,a,n in zip('XYZ',[30,30,20],['头部左右','头部俯仰','头部倾斜'])]
BX,BY,BZ=[param('BodyAngle'+s,[-10,0,10],0,n) for s,n in zip('XYZ',['身体转向','身体起伏','身体重心'])]
B=param('Breath',[0,1],0,'呼吸')
GX=param('EyeBallX',cn='视线左右');GY=param('EyeBallY',cn='视线上下')
PUP=param('EyeBallForm',cn='瞳孔大小')
M=param('MouthOpenY',[0,.08,.35,.68,1],0,'嘴巴开合')
F=param('MouthForm',cn='嘴角')
V=param('LipShape',cn='圆唇与展唇')
BLUSH=param('Cheek',[0,1],0,'脸红')
PUFF=param('CheekPuff',[0,1],0,'鼓腮')
TEAR=param('Tears',[0,1],0,'泪花')
LEG=param('Step',cn='提脚')
SWAY=param('Skirt',cn='裙摆')
CURL=param('HairAhoge',cn='呆毛')
SIDE={};hair={}
POSE_NAMES=json.loads((ROOT/'src/poses.json').read_text('utf8'))
sk=[0]
for i in range(1,len(POSE_NAMES)):
    half=np.float32(i-.5)
    sk.extend([float(np.nextafter(half,np.float32(0))),float(half),i])
POSE=param('Pose',sk,0,'完整姿势')
LIFT=param('PoseLift',cn='姿势起伏')
ROCK=param('PoseSwing',cn='姿势轻摆')
AIR=param('AirFlow',cn='柔风方向')
FAN=param('TailSpread',cn='双尾开合')
WAVE={side:param('Tress'+side,cn=cn+'细发回摆') for side,cn in zip('RL','右左')}
FLEX=param('HairAhogeBend',cn='呆毛回弹')
MOOD=param('AhogeMood',cn='呆毛情绪')
BANG=param('HairCenter',cn='中央碎发')
FALL=param('FringeFlow',cn='额发回摆')
LILT=param('FringeLift',cn='额发轻扬')
SPARK=param('EyeSpark',cn='眼神光')
WET=param('EyeDew',[0,.5,1],.5,'湿润亮边')
FOCUS=param('EyeFocus',cn='近看与远望')
CANS=param('Phones',[0,.5,.75,float(np.nextafter(np.float32(.75),np.float32(1))),.86,1],0,'戴耳机')
NOTES={s:param(s,[0,.16,.47,.76,1],0,c) for s,c in zip(('NoteA','NoteB','DreamA','DreamB'),('右侧音符','左侧音符','小睡符号','熟睡符号'))}
for s,title in [('R','右'),('L','左')]:
    SIDE[s]=dict(
        op=param('Eye'+s+'Open',[0,.08,.32,.65,1,1.32],1,title+'眼开合'),
        happy=param('Eye'+s+'Smile',[0,1],0,title+'眼笑意'),
        by=param('Brow'+s+'Y',cn=title+'眉高度'),
        ba=param('Brow'+s+'Angle',cn=title+'眉角度'),
        lash=param('Lash'+s,cn=title+'睫毛轻颤'),
        drift=param('Feather'+s,cn=title+'睫毛余摆'),
        tilt=param('Eye'+s+'Shape',cn=title+'眼尾神态'),
        arch=param('Brow'+s+'Form',cn=title+'眉弧度')
        )
    for name,cn in [('Tail','马尾'),('Wisp','外发丝'),('Side','鬓发'),('Front','刘海'),('Bow','发结'),('Ribbon','垂带'),('Tip','发梢'),('Loop','后侧细发'),('Inner','内翘发'),('Drag','发梢余摆')]:
        hair[name+s]=param('Hair'+name+s,cn=title+cn)
def body(p,d):
    x,y=p.T;bx=d[BX]/10;by=d[BY]/10;bz=d[BZ]/10;air=d[B]
    top=1-smooth(820,1550,y)
    dx=bx*18*top-bx*abs(bx)*(x-482)*.018*top
    dy=top*(-16*by-7*air)
    dx+=air*(x-482)*.024*smooth(615,726,y)*(1-smooth(777,912,y))
    q=xy(x+dx,y+dy)
    return rot(q,[482,1100],bz*4.9*(1-smooth(982,1515,y)))
t.warp('Torso','Body',None,(-250,-240,1214,1670),9,26,[BX,BY,BZ,B],body)
t.warp('Tilt','Head','Torso',(-130,-110,1080,920),4,5,[Z],lambda p,d:rot(p,[482,627],.67*d[Z]))
def projected(p,d,kind):
    x,y=p.T;a=d[X]/30;h=d[Y]/30
    u=(x-479)/264;v=(y-431)/251;depth=np.clip(1-u*u,0,1)
    if kind=='Hair':
        dx=a*(depth*46-4)*smooth(76,406,y)-6*a*(1-depth)
        dy=-h*(8+20*depth)*smooth(73,404,y)+h*(1-depth)*3
        dy+=4*a*u*smooth(190,400,y)
        dx-=abs(a)*u*3
    elif kind=='Rear':
        dx=-19*a+3*a*v;dy=h*9+2*a*u
    elif kind=='Skin':
        dx=a*(10+23*depth);dy=-h*(14+7*depth)+4*a*u
        dy+=np.maximum(-h,0)*(-11)*smooth(542,655,y)
        dx-=abs(a)*u*4
        dx+=d[PUFF]*u*17*np.exp(-((y-569)/62)**2)
        dy+=d[M]*5*smooth(596,649,y)
    elif kind=='Ears':
        dx=-11*a;dy=8*h+3*a*u
    else:
        dx=a*(58-25*u*u)-abs(a)*u*9
        dy=-h*(34-8*u*u) + 5*a*u + 5*h*smooth(565,629,y)
        dy+=np.maximum(-h,0)*(-14)*smooth(538,645,y)
        dx-=a*7*smooth(557,638,y)
    return xy(x+dx,y+dy)
for n,rect,grp,pars in [('Hair',(162,0,800,723),'Hair',[]),('Rear',(-65,155,1035,912),'Twin',[]),('Skin',(259,184,729,685),'Face',[M,PUFF]),('Ears',(191,389,787,620),'Face',[]),('Features',(223,335,740,675),'Face',[])]:
    t.warp(n,grp,'Tilt',rect,16,17,[X,Y]+pars,lambda p,d,n=n:projected(p,d,n))
def neck(p,d):
    x,y=p.T
    w=1-smooth(601,663,y)
    return xy(x+w*(d[X]*.68+.19*d[Z]),y-w*d[Y]*.4)
t.warp('Neck','Neck','Torso',(385,542,579,756),4,8,[X,Y,Z],neck)
def hem(p,d):
    x,y=p.T;w=smooth(860,1115,y)
    return xy(x+w*d[SWAY]*19,y+(x-482)*w*d[SWAY]*.025)
t.warp('Dress','Dress','Torso',(-45,295,1025,1190),21,23,[SWAY],hem)
def leg(p,d,sign):
    f=max(0,sign*d[LEG]);x,y=p.T
    return xy(x+sign*26*f*smooth(1200,1570,y),y-f*56*smooth(1190,1584,y))
for s in 'RL':
    sign=-1 if s=='R' else 1
    t.warp('Leg'+s,'Legs','Torso',(190,980,768,1630),4,11,[LEG],lambda p,d,sg=sign:leg(p,d,sg))
def pose_plate(p,d,id):
    """A single continuous field per drawing. No pivot, elbow, shoulder, cuff or hand cut."""
    x,y=p.T;h=d[LIFT];w=d[ROCK]
    amp=smooth(96,335,np.abs(x-482))*smooth(710,995,y)
    dx=(x-482)/380*amp*(h*8)+w*amp*5.6
    dy=-amp*(h*12+w*(x-482)/385*6)
    if id=='Wave':
        # Retain the neckline even at maximum amplitude. Move the drawing clear of a tilted face.
        root=smooth(615,703,y)
        zone=smooth(501+54*root,573+94*root,x)*(1-smooth(637,832,y))
        dx+=zone*(64+(750-y)*.204*w+5*h+max(0,d[X])*1.01+max(0,d[Z])*1.27)
        dy+=zone*(-7-18*h-5*w+.13*w*(x-666))
    elif id=='Peace':
        zone=(1-smooth(281,423,x))*(1-smooth(610,855,y))
        dx+=zone*(6*h+(694-y)*.117*w+min(0,d[X])*.69+min(0,d[Z])*.81)
        dy+=zone*(-15*h+6*w+(x-235)*.119*w)
    elif id=='Point':
        zone=smooth(537,699,x)*(1-smooth(578,854,y))
        dx+=zone*((709-y)*.136*w-5*h+max(0,d[X])*.67+max(0,d[Z])*.82)
        dy+=zone*(-22*h+5*w+(x-749)*.133*w)
    elif id=='Cheer':
        zone=smooth(39,168,np.abs(x-482))*(1-smooth(672,902,y))
        k=np.sign(x-482)
        dx+=zone*(k*(h*8+19)+w*8)
        dy+=zone*(-h*32+w*k*16)
    elif id=='Shy':
        zone=np.exp(-((x-482)/214)**4-((y-903)/83)**2)
        dx+=zone*(w*7-3*h)
        dy+=zone*(-9*h+2*w*np.tanh((x-482)/25))
    elif id=='Pout':
        zone=np.exp(-((x-482)/196)**4-((y-849)/116)**4)
        dx+=zone*6*w;dy+=zone*(-11*h+w*(x-482)*.035)
    elif id=='Sleep':
        zone=np.exp(-((x-439)/105)**2-((y-739)/105)**2)
        dx+=zone*(w*7+3*h);dy-=zone*(h*8+1.2*w)
    elif id=='Phones':
        # Hands settle onto the ear pads while the shoulder line stays anchored.
        side=np.sign(x-482)
        zone=smooth(44,170,np.abs(x-482))*smooth(792,573,y)
        dx+=zone*(side*(37+4*h)+4*w)
        dy+=zone*(-26-5*h+3*w*side)
    elif id=='Cuddle':
        z=smooth(696,786,y)*smooth(1027,928,y)*np.exp(-((x-482)/269)**6)
        dx+=z*(w*12-.049*h*(x-482));dy+=z*(-20*h+.035*w*(x-482))
    elif id=='Rub':
        zone=np.exp(-((x-361)/126)**2-((y-562)/111)**2)
        dx+=zone*(-5+13*w-4*h)
        dy+=zone*(-10-11*h-6*w)
    elif id=='Cover':
        zone=smooth(566,476,x)*smooth(767,638,y)
        dx+=zone*(11+6*w+3*h)
        dy+=zone*(-12-19*h+2*w)
    elif id=='Stretch':
        zone=smooth(30,277,np.abs(x-482))*smooth(776,539,y)
        side=np.sign(x-482)
        dx+=zone*(side*(21+h*12)+12*w);dy+=zone*(-19-38*h+21*w*side)
    pinned=garment_weight(x,y,id)
    return xy(x+dx*pinned,y+dy*pinned)
def garment_weight(x,y,pid):
    # An intact collar in the same mesh as the sleeve. Limit local gesture
    # motion to the outer fabric. The breathing/torso/depth still affect it.
    side=smooth(93,195,np.abs(x-482))
    low=smooth(742,857,y)
    above=1-smooth(570,685,y)
    if pid=='Cover':
        # The cuff is in front of the left half of the neckline. Give it
        # movement toward the lips while the visible red collar stays put.
        return 1-(1-side)*(1-low)*smooth(601,724,y)
    if pid=='Sleep':
        return 1-(1-side)*(1-low)*(.98-.41*smooth(684,750,y))
    return 1-(1-side)*(1-above)*(1-low)
def contact(p,d,pid):
    x,y=p.T;a=d[X]/30;b=d[Y]/30;z=d[Z]
    if pid=='Phones':
        weight=smooth(805,577,y)*smooth(34,189,np.abs(x-482))
        delta=xy(x*0-11*a,5*b+3*a*(x-482)/258)
    elif pid=='Rub':
        weight=np.exp(-((x-360)/133)**2-((y-549)/115)**2)
        delta=xy(x*0+48*a,y*0-26*b-1.9*a)
    else:
        weight=smooth(771,637,y)*smooth(610,496,x)
        delta=xy(x*0+42*a,y*0-20*b)
    return p+(weight*garment_weight(x,y,pid))[:,None]*(rot(p+delta,[482,627],z*.66)-p)
for i,pid in enumerate(POSE_NAMES):
    root='Select'+pid
    # The only selection channel. No return phase or intermediate pictures.
    t.warp(root,'Poses','Dress',(-127,256,1074,1235),2,2,[POSE],lambda p,d:p,
           lambda d,i=i:int(d[POSE]+.5)==i)
    if pid in ('Phones','Rub','Cover'):
        t.warp('Contact'+pid,'Poses',root,(-78,303,1045,1199),31,32,[X,Y,Z],lambda p,d,n=pid:contact(p,d,n))
        root='Contact'+pid
    pars=[LIFT,ROCK]+([X,Z] if pid in ('Wave','Peace','Point') else [])
    t.warp('Drawing'+pid,'Poses',root,(-77,311,1040,1197),38,35,pars,lambda p,d,n=pid:pose_plate(p,d,n))
def sway(p,amt,pivot,len0,angle,twist=0):
    w=smooth(-.1,1.08,(p[:,1]-pivot[1])/len0)
    return rot(p,pivot,-angle*amt*(.22+.78*w))+xy(twist*amt*np.sin(w*3.14),w*2*abs(amt))
# A broad arc carries the root. A second, lower envelope bends the tips as they
# catch up. The front lock, silhouette lock and rear loop share both envelopes.
for s in 'RL':
    sg=-1 if s=='R' else 1
    pivot=[180,366] if s=='R' else [799,363]
    rect=(-82,302,349,937) if s=='R' else (614,302,1053,937)
    def tail(p,d,s=s,pivot=pivot):
        amt=d[hair['Tail'+s]];tip=d[hair['Tip'+s]]
        x,y=p.T;u=smooth(361,807,y)
        angle=-8.5*amt*(.055+.945*u)
        f=smooth(523,843,y)
        return rot(p,pivot,angle)+xy(26*tip*f+6.5*amt*np.sin(u*math.pi),-f*(.062*tip*(x-pivot[0])+5.5*abs(tip)))
    def air(p,d,s=s,sg=sg,pivot=pivot):
        x,y=p.T;wind=d[AIR];flare=d[FAN];lag=d[hair['Drag'+s]]
        a=smooth(380,804,y);b=smooth(552,852,y);mid=np.sin(math.pi*a)
        drift=wind*(29*a+5*mid)+sg*flare*(22*a+7.4*b)
        kick=lag*(18*b-7.2*mid)
        dx=drift+kick
        dy=-a*(13.8*flare+4.5*sg*wind+5.5*abs(lag))-.063*wind*a*(x-pivot[0])
        dy+=sg*lag*4.6*b
        return p+xy(dx,dy)
    t.warp('Locks'+s,'Twin'+s,'Rear',rect,10,18,[hair['Tail'+s],hair['Tip'+s]],tail)
    t.warp('Air'+s,'Twin'+s,'Locks'+s,rect,10,18,[AIR,FAN,hair['Drag'+s]],air)
def style_hair(name,s):
    if name=='Curl':
        def ahoge(p,d):
            x,y=p.T;f=d[FLEX];swing=d[CURL]+.44*d[AIR];mood=d[MOOD]
            tip=smooth(460,573,x)
            root=smooth(173,69,y)
            return rot(p,[466,159],(1.45+12.7*root)*swing)+xy(-5.3*f*tip+3.1*root*swing-mood*root*4,17.8*tip*f-.048*f*root*(x-545)-mood*(18.7*tip+5.3*root))
        return 'Hair',[CURL,FLEX,MOOD,AIR],ahoge
    if name=='CenterLock':
        def loose(p,d):
            x,y=p.T;w=smooth(221,511,y);a=d[BANG]+d[AIR]*.26
            u=smooth(388,514,y);tip=smooth(501,471,x)*u
            sweep=d[FALL];lift=d[LILT];fan=d[hair['FrontL']]
            # The small fork catches up after the heavier section.
            dx=(14.54*a+2.1*fan+10.45*sweep)*w+.76*sweep*np.sin(w*3.14)
            dx+=(3.55*lift-3.2*fan)*tip+1.75*lift*u
            dy=-u*(2.3*abs(a)+5.81*lift+1.57*fan)+tip*(3.15*sweep-2.15*lift)
            return xy(x+dx,y+dy)

        return 'Hair',[BANG,hair['FrontL'],AIR,FALL,LILT],loose
    if name.startswith(('Tail','Wisp','Ribbon','Bow','Loop','Inner')):
        sg=-1 if s=='R' else 1
        pivot=[212,354] if s=='R' else [757,354]
        k=hair['Tail'+s];l=hair['Bow'+s]
        if name.startswith('Bow'):
            def bow(p,d):
                x,y=p.T;near=np.hypot(x-pivot[0],y-pivot[1])
                free=smooth(22,175,near)
                return rot(p,pivot,free*(d[l]*4.85+1.25*d[AIR]))+xy(0*free,-4.4*free*d[FAN])
            return 'Rear',[l,AIR,FAN],bow
        if name.startswith('Ribbon'):
            r=hair['Ribbon'+s]
            def drape(p,d):
                x,y=p.T;z=smooth(404,698,y)
                return sway(p,.16*d[l]+.95*d[r]+.34*d[AIR]+.31*d[WAVE[s]],pivot,341,7.9,4.2)+xy(sg*8.2*z*d[FAN],-2.7*z*d[FAN])
            return 'Rear',[l,r,AIR,FAN,WAVE[s]],drape
        if name.startswith('Wisp'):
            wisp=hair['Wisp'+s]
            def strand(p,d):
                x,y=p.T;u=.81*d[wisp]+.21*d[AIR]+.21*sg*d[FAN]+.78*d[WAVE[s]]
                tip=smooth(356,784,y)
                free=1-smooth(47,142,x) if s=='R' else smooth(828,920,x)
                return p+xy((4.25+18.7*free)*tip*u+5.1*u*np.sin(math.pi*tip),-tip*free*(sg*12.2*u+3.6*abs(u)))
            return 'Air'+s,[wisp,AIR,FAN,WAVE[s]],strand
        if name.startswith('Loop'):
            loop=hair['Loop'+s]
            def back(p,d):
                x,y=p.T;mid=smooth(367,581,y)*(1-smooth(581,724,y))
                w=d[loop]+.37*d[AIR]-.17*d[FAN]*sg+.52*d[WAVE[s]]
                return p+xy(15.6*mid*w,-5.4*mid*sg*w)
            return 'Air'+s,[loop,AIR,FAN,WAVE[s]],back
        if name.startswith('Inner'):
            inner=hair['Inner'+s]
            def curltip(p,d):
                x,y=p.T;w=.71*d[inner]+.26*d[AIR]-.24*d[FAN]*sg-.76*d[WAVE[s]]
                free=smooth(640,785,y)*smooth(0,67,(-sg)*(x-(194 if s=='R' else 781))+11)
                return p+xy(w*(15.7*free+1.45*smooth(656,807,y)),sg*15.2*w*free-3.2*abs(w)*free)
            return 'Air'+s,[inner,AIR,FAN,WAVE[s]],curltip
        return 'Air'+s,[],None
    if name.startswith('Temple'):
        k=hair['Side'+s]
        def temple(p,d):
            x,y=p.T;sg=-1 if s=='R' else 1
            a=d[k]+.38*d[AIR];b=d[FALL];c=d[LILT]
            w=smooth(318,671,y);late=smooth(504,684,y)
            return p+xy(w*(23.7*a+6.81*b-1.93*sg*c)+late*sg*c*4.33,-late*(4.9*c+4.32*abs(a)+sg*b*3.57)+sg*w*a*3.63)
        return 'Hair',[k,AIR,FALL,LILT],temple
    if name.startswith('Fringe') or name in ['Cross','Heart']:
        k=hair['Front'+(s if name.startswith('Fringe') else 'L')]
        def bangs(p,d):
            x,y=p.T;sg=-1 if name=='FringeR' else 1
            w=smooth(212,512,y);u=smooth(352,517,y)
            tip=smooth(125,36,np.abs(x-464))
            a=d[k]+.25*d[AIR]
            near=smooth(189,89,np.abs(x-482))
            flow=d[FALL];b=d[LILT]
            dx=w*(12.85*a+6.26*flow)+u*tip*(3.34*flow+2.21*b*sg)
            dy=-w*(3.36*b+1.16*abs(a))+u*a*(x-475)*.031-u*near*b*(2.6+1.62*sg)
            return p+xy(dx*(.73+.27*near),dy)
        return 'Hair',[k,AIR,FALL,LILT],bangs
    return 'Hair',[],None

# Keep the lens circular while the eyelids change angle and follow the vertical gaze.
for s in 'RL':
    sign=-1 if s=='R' else 1
    cen=375 if s=='R' else 582
    def eyelids(p,d,s=s,sign=sign,cen=cen):
        x,y=p.T;u=np.clip(sign*(x-cen)/57,-1.1,1.1)
        f=d[SIDE[s]['tilt']]
        follow=-d[GY]*smooth(579,505,y)*4.45
        return xy(x+sign*f*(2.4*u+1.6),y+follow-f*(6.1*u+1.9*u*u+2.7*(1-u*u)*smooth(556,503,y)))
    def focus(p,d,s=s,sign=sign,cen=cen):
        f=d[FOCUS];x,y=p.T
        return xy(x-sign*f*4.8+.023*(x-cen)*f,y+1.3*f)
    rect=(cen-102,421,cen+96,615)
    t.warp('Lids'+s,'Face','Features',rect,14,10,[SIDE[s]['tilt'],GY],eyelids)
    t.warp('Focus'+s,'Face','Features',rect,4,4,[FOCUS],focus)
def eyes(kind,s):
    ss=SIDE[s];op,sm=ss['op'],ss['happy'];cx=375 if s=='R' else 582
    sign=-1 if s=='R' else 1
    def pose(p,d):
        x,y=p.T;u=np.clip((x-cx)/56,-1,1);edge=.5+.5*u*sign
        t=d[op];smile=d[sm];shut=1-min(t,1.)
        baseline=(510.8 if s=='R' else 506.2)+3.6*u*u+sign*3.1*u
        close=(550 if s=='R' else 547)+9.3*(1-u*u)-smile*(9+24*(1-u*u))
        if kind=='White':
            if t<=1:q=close+(y-close)*(.008+.992*t)
            else:q=y-(t-1)*(.84*((570 if s=='R' else 567)-y))
        elif kind in ['Lash','LashTip','Flick']:
            if t<=1:
                q=y+((close-baseline)-(y-baseline)*.295)*shut
            else:q=y-(t-1)*49
            f=d[ss['lash']];sw=d[ss['drift']]
            # Lash root keeps contact at full closure. Distal tips whip slightly later.
            q+=(f+.32*sw)*(.68+2.16*edge**2+.089*(y-baseline))
            x=x+sign*(.93*f+.51*sw)*edge
            if kind!='Lash':
                reach=np.clip((baseline-y-5)/12,0,1.12)
                # Leave clearance under the lash tip when the lid compresses.
                # A saturated curl and follow-through should still read as one arc.
                spring=min(.8*f+.53*sw,1.33-.256*shut**2)
                q+=reach*(4.27*spring+1.44*shut)
                x=x+sign*reach*(4.56*spring+2.64*shut)
            # Small arch on the return and a subtle roll at half closure.
            q-=2.36*(1-u*u)*math.sin(math.pi*shut)
        elif kind=='Canthus':
            q=close+(y-close)*t
        elif kind=='Crease':
            q=y+(1-t)*(36 if t<=1 else 48)-smile*12*shut
        else:
            q=y+shut*(close-(569 if s=='R' else 566))
        return xy(x,q)
    if kind in ['Iris','Pupil','Reflection','Glint','Pinlight']:
        def iris(p,d):
            mid=np.array([384,528] if s=='R' else [575,525])
            scale=1+.137*d[PUP]
            delta=np.array([16.6*d[GX],-10.5*d[GY]])
            if kind in ('Glint','Pupil','Pinlight'):
                f=1-min(1.,d[op])
                anchor=531.4 if s=='R' else 528
                p=p+np.array([0,24*f])-(p-[0,anchor])*np.array([0,.37*f])
            if kind in ('Glint','Pinlight'):
                centre=np.array([388.45,530.6] if s=='R' else [573.6,527.4])
                mag=.235 if kind=='Glint' else .168
                p=p+(p-centre)*np.array([mag,mag*.76])*d[SPARK]+np.array([.77,-2.7])*d[SPARK]
            elif kind=='Reflection':
                p=p+np.array([0,-1.42])*d[SPARK]
            return mid+(p-mid)*scale+delta*{'Glint':.855,'Pinlight':.701,'Reflection':.96}.get(kind,1.)
        def lens(d):
            weight=min(1,d[op]*12.5)
            if kind=='Glint':weight*=.965+.035*d[SPARK]
            if kind=='Pinlight':weight*=.59+.41*d[SPARK]
            if kind=='Reflection':weight*=.9+.1*d[SPARK]
            return weight
        return [GX,GY,PUP,op]+([SPARK] if kind in ['Glint','Pinlight','Reflection'] else []),iris,lens
    if kind=='Tear':
        return [op,sm,TEAR],pose,lambda d:d[TEAR]*min(1,d[op]*2)
    if kind=='Waterline':
        return [op,sm,WET],pose,lambda d:d[WET]*smooth(.05,.6,d[op])
    if kind=='White':alpha=lambda d:min(1,d[op]*12.5)
    elif kind in ('Underlash','Canthus'):alpha=lambda d:smooth(.02,.55,d[op])
    elif kind=='Crease':alpha=lambda d:.14+.86*min(1,d[op])
    else:alpha=None
    return [op,sm]+([ss['lash'],ss['drift']] if kind in ['Lash','LashTip','Flick'] else []),pose,alpha
def lips(kind):
    # Mouth edge geometry is sampled in lipgrid.py, independently of the face mesh.
    pose=None
    def opacity(d):
        if kind=='Closed':return 1-min(1,d[M]*12.5)
        if kind=='Teeth':return max(0,d[F])*.91*smooth(.08,.65,d[M])
        if kind=='Tongue':return smooth(0,.27,d[M])
        return min(1,d[M]*12.5)
    return [M,F,V],pose,opacity
def build(r):
    id=r['id'];g=r['group'];s=id[-1]
    x,y,w,h=[r[k] for k in ['x','y','w','h']]
    fn=None;alpha=None;pars=[];step=29
    parent='Torso'
    if g in ['Hair','TwinL','TwinR','SideHair','Fringe','Ornaments']:
        parent,pars,fn=style_hair(id,s);step=16
    elif g in ['EyeL','EyeR']:
        parent=('Focus' if id[:-1] in ('Iris','Pupil','Glint','Pinlight','Reflection') else 'Lids')+s
        step=4.2 if id.startswith(('Flick','Lash')) else 6
        pars,fn,alpha=eyes(id[:-1],s)
    elif g=='Brows':
        parent='Features';step=9
        k,z,arc=SIDE[s]['by'],SIDE[s]['ba'],SIDE[s]['arch'];pars=[k,z,arc]
        def fn(p,d):
            u=(p[:,0]-x)/w-.5
            sg=1 if s=='L' else -1
            lift=d[k];slant=d[z];arched=d[arc]
            inner=(.5-sg*u)**2
            return p+xy(sg*(4.15*slant-3*arched)*inner+sg*lift*2.6,-19*lift-u*sg*23*slant-arched*(8.4*(1-4*u*u)-1.8)+2.3*lift*u*sg)
    elif g=='Mouth':
        parent='Features';step=2.15
        if id=='Puff':
            pars=[PUFF];alpha=lambda d:d[PUFF]
        else:pars,fn,alpha=lips(id)
    elif id=='Skin':parent='Skin';step=18
    elif id.startswith('Ear'):parent='Ears'
    elif g=='Face':
        parent='Features'
        if id.startswith('Flush'):pars=[BLUSH];alpha=lambda d:d[BLUSH]
    elif g=='Legs':parent='Leg'+s
    elif g=='Neck':parent='Neck'
    elif g=='Music':
        parent='Tilt';step=14;pars=[CANS,X,Y]
        def fn(p,d):
            f=d[CANS];x,y=p.T;v=smooth(150,470,y)
            enter=1-f
            return p+xy(-.33*d[X]*v+(x-482)*.072*enter,-98*enter**2+4.1*math.sin(math.pi*f)+v*(.21*d[Y]+.084*d[X]*(x-482)/259))
        alpha=lambda d:float(d[CANS]>.75)
    elif g=='Signs':
        parent='Torso';step=8;k=NOTES[id];pars=[k]
        def fn(p,d):
            q=d[k]
            sign=-1 if id=='NoteB' else 1
            center=np.array([x+w/2,y+h/2])
            amp=.47+.53*math.sin(math.pi*q)**.68
            shift=sign*(q*63-29+8*math.sin(q*math.pi*2))
            return rot(center+(p-center)*amp,center,sign*(q*22-11))+np.array([shift,46-q*126])
        alpha=lambda d:smooth(0,.24,d[k])*smooth(1,.65,d[k])
    elif g=='Poses':
        parent='Drawing'+id[4:];step=21

    else:raise ValueError(id)
    nx=max(2,math.ceil(w/step));ny=max(2,math.ceil(h/step))
    pts=grid((x,y,x+w,y+h),nx,ny)
    u,v,aw,ah=r['at'];uv=grid((u/4096,1-v/4096,(u+aw)/4096,1-(v+ah)/4096),nx,ny)
    idx=indices(nx,ny)
    if g=='Mouth' and id!='Puff':
        from lipgrid import lipmesh
        pts,uv,idx,fn=lipmesh(r,M,F,V)
    t.art(id,g,parent,pts,uv,idx,pars,fn,alpha,r.get('mask'),r['page'])
for r in art:build(r)
t.write(OUT/'Hush.moc3')
info={'Version':3,'Parameters':[{'Id':p.pid,'Name':t.labels[p.pid],'GroupId':''} for p in t.b.params],'ParameterGroups':[],
'Parts':[{'Id':'Part'+k,'Name':k} for k in t.parts]}
dump(OUT/'Hush.cdi3.json',info)
dump(ROOT/'src/hierarchy.json',dict(camera=dict(w=t.w,h=t.h,cx=t.cx,cy=t.cy),parameters=[vars(p) for p in t.b.params],
    warps=[{k:v for k,v in a.items() if k not in ('fn','alpha')} for a in t.defs],art=[{k:v for k,v in a.items() if k!='alpha'} for a in t.meshes]))
print('model',len(t.meshes),'artmeshes',len(t.defs),'warps',len(t.parts),'parts',len(t.pars),'params',sum(q.mesh.vertex_count for q in t.b.meshes),'verts', (OUT/'Hush.moc3').stat().st_size)
