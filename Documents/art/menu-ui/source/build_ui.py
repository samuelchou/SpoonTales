"""Main-menu and challenge-setup UI for Spoon Tales, same set as build_set.py.
Writes portable-SVG specs; codeart2d/svg_render.py draws them (no image model)."""
import json,os
from build_set import *
def planks(x,y,w,h,cs,vertical=True,step=17,line='w0'):
    s=r(x,y,w,h,cs[0]);n=0;t=0
    while t<(w if vertical else h):
        a=min(step-(n%3),(w if vertical else h)-t);c=cs[n%len(cs)]
        s+=r(x+t,y,a,h,c)+r(x+t+a-1,y,1,h,line) if vertical else r(x,y+t,w,a,c)+r(x,y+t+a-1,w,1,line)
        t+=a;n+=1
    return s
def plate(w,h,tone,state,ornaments=True,sm=False):
    """button plate, bottom 3 rows are its shadow; pressed sinks by two rows"""
    dy=2 if state=='pressed' else 0;H=h-4
    f=dict(normal=('g3','g6','g5','g1','g0'),hover=('g4','g6','g6','g2','g1'),pressed=('g2','g4','g3','g0','g0'))[state]
    b=dict(red=dict(normal=('red3','red4','red2'),hover=('red4','t4','red3'),pressed=('red2','red3','red1')),wood=dict(normal=('w2','w3','w1'),hover=('w3','w4','w2'),pressed=('w1','w2','w0')))[tone][state]
    s=box(1,1+dy,w-2,H,f[0])+r(0,H+1+dy,w,3-dy,'ink')+r(1,1+dy,w-2,1,f[1])+r(1,1+dy,1,H,f[2])+r(1,H+dy,w-2,1,f[3])+r(w-2,1+dy,1,H,f[3])
    s+=r(4,4+dy,w-8,H-6,'red0' if tone=='red' else 'w0')+r(5,5+dy,w-10,H-8,b[0])+r(5,5+dy,w-10,1,b[1])+r(5,H-5+dy,w-10,2,b[2])
    for a,q,l in((16,.3,14),(38,.65,20),(66,.4,12),(84,.75,10)):
        if a+l<w-10: s+=r(a,5+dy+int((H-8)*q),l,1,b[2])
    if ornaments:
        for x in(3,w-4):
            for y in(3,H-2): s+=box(x-1,y-1+dy,3,3,f[0])+r(x-1,y-1+dy,3,1,f[1])+r(x+1,y+dy,1,2,f[3])
    return s
def btn_primary(state): return 126,31,plate(126,31,'red',state)
def btn_wood(state): return 90,24,plate(90,24,'wood',state)
def option(state): return 104,30,plate(104,30,'wood',state)
def card(state):
    w,h=104,88;f=dict(normal=('w4','w5','w3','w2'),hover=('g3','g6','g5','g1'),pressed=('g2','g4','g3','g0'),locked=('w2','w3','w2','w1'))[state]
    s=box(1,1,w-2,h-4,f[0])+r(0,h-3,w,3,'ink')+r(1,1,w-2,1,f[1])+r(1,1,1,h-4,f[2])+r(1,h-4,w-2,1,f[3])+r(w-2,1,1,h-4,f[3])
    s+=r(3,3,w-6,56,'ink')+r(4,4,w-8,54,'k1')
    a,b,c=('c3','c4','c2') if state!='locked' else ('c1','c2','w5')
    s+=r(3,60,w-6,h-65,'ink')+r(4,61,w-8,h-67,a)+r(4,61,w-8,1,b)+r(4,h-7,w-8,1,c)
    for x,y in((3,3),(w-6,3),(3,h-8),(w-6,h-8)): s+=r(x,y,3,3,f[0])+r(x,y,3,1,f[1])+r(x+1,y+1,1,1,'ink')
    return w,h,s
def card_locked():
    s=r(0,0,96,54,'k0')+planks(0,0,96,54,('k1','k0'),step=12,line='s0')
    for t in('rotate(24 48 27)','translate(96 0) scale(-1 1) rotate(24 48 27)'):
        s+=g(o('M4 24.5L92 25.5V28.5L4 29.5Z','red3','ink')+p('M4 24.5L92 25.5V26.3L4 25.6Z','red4')+r(8,24,10,6,'g3')+r(8,24,10,1,'g5')+p('M64 25.2L92 25.5V28.5L64 28.8Z','w4'),t)
    s+=o('M39 13H57V43L54 41L51 44L48 41L45 44L42 41L39 43Z','y2','ink')+r(39,13,18,1,'y3')+r(39,13,1,29,'y3')+r(56,13,1,29,'y1')+r(41,15,14,1,'seal')+r(41,38,14,1,'seal')+r(41,15,1,24,'seal')+r(54,15,1,24,'seal')
    return 96,54,s+small('封',48,27,13,500,'seal','y2')
def select_frame():
    w=h=40;s=''
    for i,c in enumerate(('ink','g6','g4','g3','ink')): s+=r(i,i,w-2*i,1,c)+r(i,h-1-i,w-2*i,1,'g2' if c in('g4','g3') else c)+r(i,i,1,h-2*i,c)+r(w-1-i,i,1,h-2*i,'g2' if c in('g4','g3') else c)
    return w,h,s+studs(4,4,w-5,h-5)
def badge():
    s=oe(11,11,9.5,9.5,'g1','ink')+e(10.6,10.6,9.2,9.2,'g5')+e(11.3,11.3,9,9,'g3')+e(11,11,7.5,7.5,'red0')+e(11,11.5,7,7,'red3')
    d='M6 11L8 9L10 11.5L15 6L17 8L10 15.5Z'
    return 22,22,s+g(p(d,'red0'),'translate(1 1)')+p(d,'g6')
def tag():
    return 38,11,box(1,1,36,9,'red2')+r(1,1,36,1,'red4')+r(1,9,36,1,'red1')+r(2,2,1,7,'g3')+r(35,2,1,7,'g3')
def setup_sign():
    w,h,cx=170,54,85;s=roof(cx,13,7,64,1.1,10)+box(10,21,150,30,'g3')+r(9,52,152,2,'ink')+r(10,21,150,1,'g6')+r(10,21,1,30,'g5')+r(10,50,150,1,'g1')+r(159,21,1,30,'g1')
    s+=r(12,23,146,26,'red0')+planks(13,24,144,24,('red2','red3'),line='red1')+studs(12,23,157,48)
    for i,ch in enumerate('選擇挑戰'): s+=small(ch,cx+(i-1.5)*29,36,22,500,'g5','red0')
    return w,h,s
def board():
    w,h=370,184;s=box(1,1,w-2,h-4,'g3')+r(0,h-3,w,3,'ink')+r(1,1,w-2,1,'g6')+r(1,1,1,h-4,'g5')+r(1,h-4,w-2,1,'g1')+r(w-2,1,1,h-4,'g1')+r(4,4,w-8,h-10,'ink')
    s+=planks(5,5,w-10,h-12,('w1','w2','w1','w1'),False,16)
    import random;R=random.Random(7)
    for _ in range(90):
        x,y,l=R.randrange(8,w-60),R.randrange(7,h-12),R.randrange(12,48);s+=r(x,y,l,1,R.choice(('w0','w2','w1')))
    s+=r(5,5,w-10,2,'w0')
    return w,h,s+studs(5,5,w-6,h-8)
if __name__=='__main__':
    os.makedirs('specs',exist_ok=True);json.dump({'colors':C},open('specs/palette.json','w'),indent=1);A={}
    for st in('normal','hover','pressed'): A[f'menu_btn_primary_{st}']=btn_primary(st);A[f'menu_btn_wood_{st}']=btn_wood(st);A[f'menu_option_{st}']=option(st)
    for st in('normal','hover','pressed','locked'): A[f'stage_card_{st}']=card(st)
    A.update(stage_card_sealed=card_locked(),select_frame=select_frame(),badge_selected=badge(),stage_tag=tag(),setup_sign=setup_sign(),setup_board=board())
    st='<style>'+''.join(f'.line-{k}{{fill:{C[k]};stroke:{C[k]};stroke-width:2;stroke-linejoin:round}}' for k in('ink','s0','red0'))+'</style>'
    for n,(w,h,s) in A.items(): open(f'specs/{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" shape-rendering="crispEdges">{st}{s}</svg>')
