"""Spoon Tales title logo and main-menu tableware, one matching set.
Writes portable-SVG specs; agent-sprite-forge's codeart2d/svg_render.py draws them (no image model).
Lettering outlines come from Noto Sans TC (SIL OFL 1.1), converted to paths."""
import json,os
import numpy as np
from PIL import Image,ImageFont,ImageDraw
C=dict(ink='#1b0e08',
 s0='#1f222b',s1='#4a5362',s2='#75818f',s3='#a3afba',s4='#ccd6dc',s5='#eef4f5',s6='#ffffff',
 red0='#4a120c',red1='#6f1a14',red2='#98281f',red3='#b8382b',red4='#d2543a',
 g0='#6b4216',g1='#9c6a22',g2='#cf9434',g3='#ecb948',g4='#f9d76e',g5='#ffefae',g6='#fffbe6',
 w0='#2e1a0e',w1='#4a2d18',w2='#643f22',w3='#80532d',w4='#a06c3b',w5='#c48d53',
 t0='#5e2416',t1='#8c3a22',t2='#b85433',t3='#d8714a',t4='#f0986c',
 c1='#a89c88',c2='#cdc2ad',c3='#ebe3d1',c4='#fbf8ee',
 p0='#a63f66',p1='#e2708f',p2='#f7a3b8',b0='#173a86',b1='#2c5fd0',b2='#6a9bff',k0='#15161d',k1='#33353f',k2='#666a78',
 jade='#2f8f7b',seal='#b3261c',y1='#d0a132',y2='#f2cd55',y3='#ffe89a')
def r(x,y,w,h,c): return f'<rect class="c-{c}" x="{x}" y="{y}" width="{w}" height="{h}"/>' if w>0 and h>0 else ''
def p(d,c): return f'<path class="c-{c}" d="{d}"/>'
def e(x,y,a,b,c): return f'<ellipse class="c-{c}" cx="{x}" cy="{y}" rx="{a}" ry="{b}"/>'
def o(d,c,k='s0'): return f'<path class="line-{k}" d="{d}"/>'+p(d,c)
def oe(x,y,a,b,c,k='s0'): return f'<ellipse class="line-{k}" cx="{x}" cy="{y}" rx="{a}" ry="{b}"/>'+e(x,y,a,b,c)
def box(x,y,w,h,c,k='ink'): return r(x-1,y,w+2,h,k)+r(x,y-1,w,h+2,k)+r(x,y,w,h,c)       # cut corners
def g(s,t): return f'<g transform="{t}">{s}</g>'
def runs(m,ox,oy,c):
    d=''
    for y,row in enumerate(m):
        x=0
        while x<len(row):
            if row[x]:
                a=x
                while x<len(row) and row[x]: x+=1
                d+=f'M{ox+a} {oy+y}h{x-a}v1h{a-x}z'
            else: x+=1
    return p(d,c) if d else ''
FONT='C:/Windows/Fonts/NotoSansTC-VF.ttf'
def glyph(ch,sz,wt,thr=.5,k=16):
    f=ImageFont.truetype(FONT,sz*k);f.set_variation_by_axes([wt])
    im=Image.new('L',(sz*k*2,sz*k*2));ImageDraw.Draw(im).text((sz*k//2,sz*k//2),ch,font=f,fill=255);im=im.crop(im.getbbox())
    return np.asarray(im.resize((round(im.width/k),round(im.height/k)),Image.BOX))>=thr*255
def sh(m,dx,dy):
    q=np.zeros_like(m);h,w=m.shape
    q[max(0,dy):h+min(0,dy),max(0,dx):w+min(0,dx)]=m[max(0,-dy):h+min(0,-dy),max(0,-dx):w+min(0,-dx)];return q
def grow(m): return np.any([sh(m,a,b) for a in(-1,0,1) for b in(-1,0,1)],0)

def carved(ch,cx,cy,sz=46,wt=700):
    """gilded carved letter: lit bevel top/left, shaded bevel bottom/right, short extrusion"""
    a=np.pad(glyph(ch,sz,wt),5);h,w=a.shape;x=round(cx-w/2);y=round(cy-h/2);q=grow(a)
    s=runs(sh(q,1,1)|sh(q,2,2)|sh(q,1,2)|sh(q,2,3)|sh(q,1,3),x,y,'ink')+runs(q,x,y,'red0')
    yy=np.arange(h)[:,None]*np.ones((1,w));t=(yy-5)/(h-10)
    for i,c in enumerate(('g5','g4','g4','g3','g3','g2','g2')): s+=runs(a&(t>=i/7),x,y,c)
    top=a&~sh(a,0,1);lef=a&~sh(a,1,0);bot=a&~sh(a,0,-1);rig=a&~sh(a,-1,0)
    s+=runs(rig&(t<.55),x,y,'g3')+runs(rig&(t>=.55),x,y,'g1')+runs(lef&(t<.7),x,y,'g6')+runs(lef&(t>=.7),x,y,'g4')
    s+=runs(bot&(t<.4),x,y,'g2')+runs(bot&(t>=.4),x,y,'g1')+runs(bot&(t>=.8),x,y,'g0')
    s+=runs(top&(t<.7),x,y,'g6')+runs(top&(t>=.7),x,y,'g5')
    return s
def small(ch,cx,cy,sz,wt,c,sd,hi=None,thr=.5):
    a=np.pad(glyph(ch,sz,wt,thr),2);h,w=a.shape;x=round(cx-w/2);y=round(cy-h/2)
    s=runs(sh(a,1,1)&~a,x,y,sd)+runs(a,x,y,c)
    return s+(runs(a&~sh(a,0,1),x,y,hi) if hi else '')
def marble(cx,cy,rad,d,m,l):
    """glass marble with a cat-eye streak"""
    s=oe(cx,cy,rad,rad,d,'ink')+e(cx-.5,cy-.5,rad-1,rad-1,m)
    s+=p(f'M{cx-1} {cy+rad-1.5}Q{cx+3} {cy} {cx} {cy-rad+1.5}Q{cx+1} {cy} {cx-1} {cy+rad-1.5}Z',l)+r(cx+1,cy+rad-2,2,1,l)
    return s+r(cx-3,cy-2,2,2,'c4')+r(cx-2,cy-3,2,1,'c4')

def roof(cx,y0,h,top,slope,ridge,per=6):
    """barrel tiles with round end caps under a cream ridge with porcelain inlay and forked swallowtails"""
    bot=top+round(h*slope);s=o(f'M{cx-top} {y0}H{cx+top}L{cx+bot} {y0+h}H{cx-bot}Z','t1','ink')
    n=bot//per+1
    for i in range(-n,n+1):
        x=cx+i*per-2
        for q,c in enumerate(('t4','t3','t2','t0')):       # one barrel tile, lit from the left
            xx=x+q;dist=abs(xx+.5-cx);ys=y0 if dist<=top else y0+int(np.ceil((dist-top)/slope))
            if ys<y0+h: s+=r(xx,ys,1,y0+h-ys,c)
        for yy in range(y0+4,y0+h-2,4):
            if abs(x+1.5-cx)+2<=top+(yy-y0)*slope: s+=r(x,yy,4,1,'t1')
    s+=r(cx-top,y0,2*top,1,'t0')+r(cx-bot,y0+h-1,2*bot,1,'t0')+r(cx-bot-1,y0+h,2*bot+2,3,'ink')
    for i in range(-n,n+1):
        x=cx+i*per-2
        if abs(x+2-cx)<=bot-2: s+=r(x,y0+h-1,4,3,'t2')+r(x,y0+h-1,4,1,'t4')+r(x+1,y0+h,2,1,'g3')
    k=ridge;R=cx+top
    t1,t2=R+k*.95,R+k*1.13;b=y0-5
    up=f'M{cx-1} {b}H{R-k*.3}C{R+k*.35} {b} {R+k*.78} {b-k*.2} {t1} {b-k*.85}L{t1+2} {b-k*.8}C{R+k*.96} {b-k*.1} {R+k*.5} {y0-1} {R} {y0}H{cx-1}Z'
    lo=f'M{R+k*.45} {b}C{R+k*.75} {b-k*.02} {R+k} {b-k*.15} {t2} {b-k*.42}L{t2+1.6} {b-k*.36}C{R+k*1.08} {b+k*.02} {R+k*.8} {y0-1.5} {R+k*.3} {y0-1}Z'
    for f in('',f'translate({2*cx} 0) scale(-1 1)'):
        q=o(lo,'c2','ink')+o(up,'c3','ink');s+=g(q,f) if f else q
    s+=r(cx-2,b,4,5,'c3')
    s+=r(cx-top+2,y0-5,2*top-4,1,'c4')+r(cx-top+2,y0-1,2*top-4,1,'c1')+r(cx-top+2,y0-2,2*top-4,1,'c2')
    for j,x in enumerate(range(12,top-4,10)):
        for sg in(-1,1): s+=r(cx+sg*x-1,y0-4,3,2,('jade','red3','b1')[j%3])+r(cx+sg*x,y0-4,1,1,'g4')
    return s
def finial(cx,y):
    return oe(cx,y-3,4,3.5,'g3','ink')+oe(cx,y-8,2.6,2.6,'g3','ink')+e(cx,y-3,4,3.5,'g3')+r(cx-3,y-5,2,2,'g6')+r(cx-1,y-10,1,2,'g6')+r(cx+1,y-2,2,2,'g1')+r(cx+1,y-8,1,2,'g1')+r(cx-1,y-12,2,2,'ink')
def studs(x0,y0,x1,y1):
    s=''
    for x in(x0,x1):
        for y in(y0,y1): s+=box(x-2,y-2,5,5,'g3')+r(x-2,y-2,5,1,'g5')+r(x-2,y-2,1,5,'g5')+r(x+2,y-1,1,4,'g1')+r(x-1,y+2,4,1,'g1')+r(x,y,1,1,'g6')
    return s
def frame(x,y,w,h,inner):
    """gold frame with a lit top/left edge"""
    s=box(x,y,w,h,'g3')+r(x-1,y+h+1,w+2,2,'ink')+r(x,y,w,1,'g6')+r(x,y,1,h,'g5')+r(x,y+h-1,w,1,'g1')+r(x+w-1,y,1,h,'g1')+r(x,y+h,w,1,'g0')
    return s+r(x+3,y+3,w-6,h-6,'red0' if inner=='red' else 'w0')
def logo():
    W,H,cx=216,134,108;s=roof(cx,23,13,82,1.2,22);s+=finial(cx,18)
    s+=frame(4,39,208,58,'red');wd=[17,16,18,17,16,17,18,16,17,16,17,16];x=8;i=0
    while x<208:
        w=min(wd[i%12],208-x);s+=r(x,44,w,48,('red2','red3')[i%2])+r(x,44,1,48,('red3','red4')[i%2])+r(x+w-1,44,1,48,'red1')
        for a,b,l in((4,3,9),(9,22,12),(5,37,8)): s+=r(x+a+(i%3),44+b+(i*5)%7,1,min(l,48-b-(i*5)%7),('red1','red2')[i%2])
        x+=w;i+=1
    s+=r(8,43,200,1,'red0')+r(8,44,200,2,'red1')+studs(6,41,209,94)
    ws=[glyph(c,46,700).shape[1] for c in '湯匙物語'];gap=5;x=cx-(sum(ws)+gap*3)/2
    for ch,w in zip('湯匙物語',ws): s+=carved(ch,x+w/2,67.5);x+=w+gap
    # spoon that carries the subtitle
    y=117
    s+=o(f'M46 {y-5}C54 {y-3} 56 {y-3} 62 {y-3}H186C190 {y-3} 190 {y-7} 196 {y-7}H207Q213 {y-7} 213 {y}Q213 {y+7} 207 {y+7}H196C190 {y+7} 190 {y+3} 186 {y+3}H62C56 {y+3} 54 {y+3} 46 {y+5}Z','s3')
    s+=p(f'M186 {y-3}C190 {y-3} 190 {y-7} 196 {y-7}H207Q212 {y-7} 213 {y-1}Q210 {y-5} 206 {y-5}H197C192 {y-5} 191 {y-2} 186 {y-2}Z','s6')+p(f'M186 {y+3}C190 {y+3} 190 {y+7} 196 {y+7}H207Q213 {y+7} 213 {y}Q211 {y+4} 206 {y+4}H197C192 {y+4} 191 {y+1} 186 {y+1}Z','s2')
    s+=r(196,y-2,11,1,'s1')+r(195,y-1,1,2,'s1')+r(196,y+1,11,1,'s5')+r(207,y-1,1,2,'s5')
    s+=oe(27,y,24.5,15,'s2')+e(26.5,y-.7,24,14.3,'s4')+e(27,y+.8,23.2,13.4,'s3')+p(f'M4 {y-3}C7 {y-12} 18 {y-14.5} 28 {y-14.5}C38 {y-14.5} 46 {y-11} 49 {y-6}C43 {y-11} 36 {y-12.5} 27 {y-12.5}C17 {y-12.5} 9 {y-10} 4 {y-3}Z','s6')
    s+=e(27,y,19.5,10.5,'s0')+e(27,y+.6,19,10,'s1')+e(28,y+3,16.5,7,'s2')+p(f'M14 {y+6}C20 {y+10} 34 {y+10} 41 {y+5}C36 {y+11} 20 {y+12} 14 {y+6}Z','s4')
    # subtitle board on two rings
    for q in(74,168): s+=r(q-2,99,5,7,'ink')+r(q-1,99,3,6,'g2')+r(q-1,99,1,6,'g5')
    bx,by,bw,bh=55,104,132,26;s+=box(bx,by,bw,bh,'g2')+r(bx-1,by+bh+1,bw+2,1,'ink')+r(bx,by,bw,1,'g5')+r(bx,by,1,bh,'g4')+r(bx,by+bh-1,bw,1,'g0')+r(bx+bw-1,by,1,bh,'g0')
    s+=r(bx+2,by+2,bw-4,bh-4,'w2')+r(bx+2,by+2,bw-4,1,'w0')+r(bx+2,by+3,bw-4,1,'w1')
    for a,b,l in((4,7,22),(40,5,30),(84,8,26),(12,15,18),(58,19,34),(100,17,24),(20,20,26),(70,12,16)): s+=r(bx+a,by+b,l,1,'w1')+r(bx+a+4,by+b+1,l-9,1,'w3')
    for i,ch in enumerate('三合院倖存者'): s+=small(ch,bx+bw/2+(i-2.5)*20.6,by+bh/2,20,600,'g5','w0','g6')
    return W,H,s

def fork():
    d='M14 1H18Q20 1 20 4L19 34H18V50C18 58 28 58 28 67V93Q26.5 96 25 93V75Q23 71 21 75V93Q19.5 96 18 93V75Q16 71 14 75V93Q12.5 96 11 93V75Q9 71 7 75V93Q5.5 96 4 93V67C4 58 14 58 14 50V34H13L12 4Q12 1 14 1Z'
    s=o(d,'s3')+p('M14 1H16V34H13L12 4Q12 1 14 1Z','s5')+r(14,3,1,31,'s6')+r(17,3,1,31,'s2')+p('M18 1Q20 1 20 4L19 34H18V2Z','s1')
    s+=r(14,34,1,18,'s6')+r(15,34,1,18,'s4')+r(17,34,1,18,'s1')+r(16,34,1,18,'s2')
    s+=p('M14 50C14 58 4 58 4 67V74H6V68C6 61 16 60 16 52V50Z','s6')+p('M16 52C16 60 6 62 6 68V74H8V69C9 63 16 61 17 55Z','s4')+p('M18 50C18 58 28 58 28 67V76H25V69C25 62 17 60 17 50Z','s2')+p('M27 63Q28 65 28 67V93H27Z','s1')
    s+=r(13,62,1,8,'s2')+r(14,62,1,9,'s5')+r(18,62,1,8,'s2')+r(19,62,1,9,'s5')
    for x in(4,11,18,25): s+=r(x,74,1,19,'s6')+r(x+2,75,1,18,'s1')
    return 32,97,s+oe(16,6,1.5,2.2,'s0')+r(15,24,2,1,'s1')+r(15,26,2,1,'s1')+r(15,28,2,1,'s1')
def chopsticks():
    s=''
    for d,h,q,x in(('M6 1H13L14 93Q12.5 95 11 93Z','M6 1H8L12 93H11Z','M11.6 1H13L14 93H13Z',6),('M19 1H26L21 93Q19.5 95 18 93Z','M19 1H21L19 93H18Z','M24.6 1H26L21 93H20Z',19)):
        s+=o(d,'red3','ink')+p(h,'red4')+p(q,'red1')
        s+=r(x,5,7,13,'g3')+r(x,5,1,13,'g6')+r(x+1,5,1,13,'g5')+r(x+5,5,2,13,'g1')+r(x,7,7,1,'red0')+r(x,15,7,1,'red0')
        s+=r(x+3,9,1,5,'red3')+r(x+2,10,3,1,'red3')+r(x+2,12,3,1,'red3')+r(x,3,7,1,'red1')
    s+=p('M9.7 68H13.7L14 93Q12.5 95 11 93Z','w4')+p('M9.7 68H11L12 93H11Z','w5')+p('M18.3 68H22.4L21 93Q19.5 95 18 93Z','w4')+p('M18.3 68H19.6L19 93H18Z','w5')
    for y in(74,80,86): s+=r(12,y,2,1,'w2')+r(19,y,2,1,'w2')
    s+=r(9,66,5,2,'g3')+r(18,66,5,2,'g3')+r(9,66,5,1,'g5')+r(18,66,5,1,'g5')
    s+=o('M5 26H27V34H5Z','red2','ink')
    for x in range(5,27,4): s+=p(f'M{x} 34L{x+3} 26H{min(27,x+4.5)}L{x+1.5} 34Z','red4')
    s+=r(5,26,22,1,'red4')+r(5,33,22,1,'red0')
    s+=o('M14 38H18V41H20V60H12V41H14Z','red3','ink')+r(12,44,8,2,'g3')+r(12,44,8,1,'g5')
    for x in(12,14,16,18): s+=r(x,46,1,14,'red4')+r(x+1,46,1,14,'red1')
    s+=o('M16 24L23 31L16 38L9 31Z','red3','ink')+o('M16 27.5L19.5 31L16 34.5L12.5 31Z','g3','red0')+r(15,29,2,1,'g6')+p('M16 24L9 31H10.5L16 25.5Z','red4')
    return 32,97,s
def straw():
    def stripes(x,w,y0,y1,per=9):
        q=''
        for k in range(y0-w,y1+w,per):
            for i in range(w):
                a=max(y0,k-i);b=min(y1,k-i+5)
                if b>a: q+=r(x+i,a,1,b-a,'p2' if i<2 else 'p1' if i<w-2 else 'p0')
        return q
    s=g(o('M10 0H19V28H10Z','c4','ink')+r(17,0,2,28,'c2')+stripes(10,9,0,28)+r(12,0,1,28,'c4')+oe(14.5,0,4.5,1.6,'p0','ink'),'rotate(38 14 30) translate(0 5)')
    s+=o('M10 34H19V94H10Z','c4','ink')+r(17,34,2,60,'c2')+stripes(10,9,36,94)+r(12,36,1,56,'c4')+r(10,93,9,1,'p0')
    for y in(24,28,32): s+=box(9,y,11,3,'c3')+r(9,y,11,1,'c4')+r(9,y+2,11,1,'c1')+r(17,y,3,3,'c1')
    return 40,97,s
def ladle():
    c=22;s=o('M20 1H24Q26 1 26 4L25 36H24V74H20V36H19L18 4Q18 1 20 1Z','s3')+p('M20 1H22V36H19L18 4Q18 1 20 1Z','s5')+r(20,3,1,33,'s6')+r(23,3,1,33,'s2')+p('M24 1Q26 1 26 4L25 36H24Z','s1')
    s+=o('M4 73H40C40 87 32 95.5 22 95.5S4 87 4 73Z','s3')+p('M40 73C40 87 32 95.5 22 95.5C14 95.5 9 91 6.5 86C14 95 34 92 35 73Z','s2')+p('M40 73C40 87 32 95.5 22 95.5C18 95.5 14 94 11 92C26 95 37 86 38 73Z','s1')
    s+=p('M4 75C4 82 7 88 11 91.5C8 86 7 80 7 75Z','s6')+p('M12 79C12 84 14 88 17 90L19 89C16 87 15 83 15 79Z','s6')+r(20,90,4,1,'s5')+p('M30 90C34 87 36 83 37 79L38 80C37 85 34 89 31 91Z','s4')
    s+=oe(c,73,18.5,5.6,'s4')+p('M4 72C6 67 15 67.4 22 67.4S38 67 40 72C36 69 28 68.8 22 68.8S8 69 4 72Z','s6')+e(c,73.3,15.5,3.9,'s0')+e(c,73.8,15,3.4,'s1')+e(24,75,11,2,'s2')+r(10,72,6,1,'s3')
    s+=r(20,36,1,38,'s6')+r(21,36,1,38,'s4')+r(22,36,1,38,'s2')+r(23,36,1,38,'s1')
    return 44,97,s+oe(22,6,1.5,2.2,'s0')+r(21,25,2,1,'s1')+r(21,27,2,1,'s1')+r(21,29,2,1,'s1')
def skimmer():
    s=o('M20 38H24V62H20Z','s3')+r(20,38,1,24,'s6')+r(21,38,1,24,'s4')+r(23,38,1,24,'s1')
    s+=o('M20 1H24Q27 2 27 8L25 24L26.5 34L25 39H19L17.5 34L19 24L17 8Q17 2 20 1Z','w4','ink')+p('M20 1H21L19.5 8L21 24L19.5 34L20.5 39H19L17.5 34L19 24L17 8Q17 2 20 1Z','w5')+p('M24 1Q27 2 27 8L25 24L26.5 34L25 39H23.5L24.5 34L23 24L25 8Z','w3')
    s+=r(21,13,1,9,'w3')+r(22,24,1,8,'w3')+r(19,35,7,3,'g3')+r(19,35,7,1,'g5')+r(24,35,2,3,'g1')
    s+=oe(22,77,18.5,18,'s1')+e(21.4,76.4,17.8,17.3,'s6')+e(22,77,17.3,16.8,'s4')+e(22.5,77.5,16.8,16.3,'s3')+e(22,77,14,13.5,'s1')+e(22.5,77.6,13.4,12.9,'s2')+p('M31 89C27 92 17 92 13 89C18 91 26 91 31 89Z','s4')
    for rr,n,ph in((0,1,0),(4.6,6,0),(9.2,12,15)):
        for i in range(n):
            a=np.radians(ph+i*360/n);x=round(22+rr*np.cos(a)-1);y=round(77+rr*np.sin(a)-1);s+=r(x,y,2,2,'s0')+r(x,y+2,2,1,'s4')
    return 44,97,s+oe(22,6,1.5,2.2,'w0')
def cleaver():
    s=o('M7 1H12Q15 1 15 5V40H4V5Q4 1 7 1Z','w2','ink')+r(4,5,1,35,'w3')+r(5,2,2,38,'w4')+r(7,1,2,39,'w3')+p('M12 1Q15 1 15 5V40H12Z','w1')
    for y in(14,23,32): s+=box(9,y,2,2,'g4')+r(10,y+1,1,1,'g1')
    s+=r(6,11,1,6,'w3')+r(12,17,1,9,'w0')+r(6,28,1,8,'w3')
    s+=o('M3 45H34Q40 46 40 53V94H3Z','s3')+o('M4 40H15V45H4Z','g3','ink')+r(4,40,11,1,'g5')+r(12,40,3,5,'g1')
    s+=p('M3 45H12L3 60Z','s4')+p('M15 45H23L3 78V65Z','s4')+p('M31 62V74L18 94H10Z','s4')+r(3,45,30,1,'s6')+r(3,45,1,49,'s6')
    s+=p('M32 45H34Q40 46 40 53V94H32Z','s5')+r(32,47,1,47,'s2')+r(33,47,1,47,'s6')+p('M38 48Q40 50 40 53V94H38Z','s6')+r(4,92,28,2,'s2')
    for x,y,w in((6,50,4),(26,49,5),(5,85,4),(28,87,3),(28,68,3),(7,68,2)): s+=r(x,y,w,1,'t1')+r(x+1,y+1,w-1,1,'t3')+r(x,y-1,w-2,1,'t2')+r(x+1,y+2,1,1,'t1')
    for y in(58,69,82): s+=p(f'M40 {y-2}L36 {y+.5}L40 {y+3}Z','s1')+r(39,y,2,1,'s0')
    s+=o('M9 53H26V88L23.5 86L21 89L18 86L15 88.5L12 86L9 88Z','y2','ink')+r(9,53,17,1,'y3')+r(9,53,1,34,'y3')+r(25,53,1,34,'y1')+p('M11 86L14 86.5L15 88.5L12 86Z','y1')
    s+=r(11,55,13,1,'seal')+r(11,55,1,29,'seal')+r(23,55,1,29,'seal')+r(11,83,13,1,'seal')+r(16,57,3,3,'seal')+r(15,58,5,1,'seal')
    for j,q in enumerate(['..#.....#.','.###..####','..#.....#.','####..#.#.','..#....##.','.###....#.','..#.....#.','#####..##.']):
        for i,v in enumerate(q): s+=r(13+i,62+j,1,1,'seal') if v=='#' else ''
    s+=r(17,71,1,10,'seal')+r(15,73,5,1,'seal')+r(14,76,7,1,'seal')+r(14,78,1,3,'seal')+r(20,78,1,3,'seal')+r(16,81,3,1,'seal')
    return 44,97,s+oe(9.5,6,1.5,2,'ink')
I=dict(fork=fork,chopsticks=chopsticks,straw=straw,ladle=ladle,skimmer=skimmer,cleaver=cleaver)
CREST=dict(fork='叉',chopsticks='筷',straw='吸',ladle='勺',skimmer='漏',cleaver='刀')
HX=dict(cleaver=10,straw=14)
def crest(cx,cy,ch,dim=False):
    """round family crest on the beam"""
    s=oe(cx,cy,10,10,'g1','ink')+e(cx-.4,cy-.4,9.6,9.6,'g5')+e(cx+.3,cy+.3,9.3,9.3,'g3')+e(cx,cy,8,8,'red0')+e(cx,cy+.5,7.5,7.5,'w1' if dim else 'red2')
    return s+small(ch,cx,cy,13,500,'c2' if dim else 'g5','w0' if dim else 'red0',thr=.45)
def rack(names):
    w,h,cx=126,170,63;s=''
    for x in(23,100): s+=r(x-1,0,5,24,'ink')+r(x,0,3,24,'w4')+''.join(r(x,y,1,2,'w5')+r(x+2,y+2,1,2,'w2') for y in range(0,20,4))
    cs=(25,61,98);dr=(50,72,50)
    for k in(1,0,2):
        n=names[k];_,_,q=I[n]();c=cs[k]-(6 if n=='cleaver' else 4 if n=='straw' else 0);y=dr[k];x=c-HX.get(n,I[n]()[0]//2)
        if n in('chopsticks','straw'):
            b=y+(24 if n=='chopsticks' else 42);s+=r(c-1,40,3,b-40,'ink')+r(c,40,1,b-40,'red4')+g(q,f'translate({x} {y})')
            if n=='straw': s+=r(c-1,40,3,y-40+14,'ink')+r(c,40,1,y-40+14,'red4')+box(x+9,b,11,3,'red3')+r(x+9,b,11,1,'red4')+r(x+9,b+2,11,1,'red1')
        else: s+=g(q,f'translate({x} {y})')+r(c-2,40,4,y-40+8,'ink')+r(c-1,40,2,y-40+7,'g3')+r(c,40,1,y-40+7,'g1')
    s+=o('M4 34H122V45H4Z','w2','ink')+r(4,34,118,2,'w1')+r(4,43,118,2,'w0')+r(4,37,118,1,'w3')+''.join(r(x,40,8,1,'w1')+r(x+4,41,6,1,'w3') for x in range(8,110,15))
    s+=roof(cx,21,10,50,1.0,11)
    for x in(4,117): s+=box(x,33,5,13,'g3')+r(x,33,5,1,'g6')+r(x,33,1,13,'g5')+r(x+4,34,1,12,'g1')+r(x,44,5,2,'g1')
    for n,c in zip(names,cs): s+=crest(c,41,CREST[n],n=='cleaver')
    return w,h,s
def rail():
    s=''
    for y in(5,14):
        s+=o(f'M3 {y-3}H76V{y-2.5}L212 {y-1.5}Q215 {y} 212 {y+1.5}L76 {y+2.5}V{y+3}H3Z','red3','ink')+p(f'M3 {y-3}H76V{y-2.5}L212 {y-1.5}V{y-.5}L76 {y-1.5}V{y-2}H3Z','red4')+p(f'M3 {y+3}H76V{y+2.5}L212 {y+1.5}V{y+.5}L76 {y+1.4}V{y+1}H3Z','red1')
        s+=r(8,y-3,20,6,'g3')+r(8,y-3,20,1,'g6')+r(8,y+1,20,2,'g1')+r(10,y-3,1,6,'red0')+r(25,y-3,1,6,'red0')+r(13,y-1,10,1,'red3')+r(15,y-2,1,3,'red3')+r(20,y-2,1,3,'red3')
        s+=r(74,y-3,3,6,'g3')+r(74,y-3,3,1,'g6')+r(74,y+2,3,1,'g1')
        s+=p(f'M160 {y-1.9}L212 {y-1.5}Q215 {y} 212 {y+1.5}L160 {y+1.9}Z','w4')+r(160,y-2,52,1,'w5')+r(157,y-2,3,4,'g3')+r(157,y-2,3,1,'g6')+''.join(r(x,y,2,1,'w2') for x in(172,184,196))
    return 217,19,s
def cursor():
    d='M1 5H8V3H9V1H19V3H12V5H19V7H12V9H19V11H9V9H8V7H1Z'
    return 21,12,o(d,'s4','ink')+r(1,5,8,1,'s6')+r(1,6,8,1,'s2')+''.join(r(12,y,7,1,'s6')+r(12,y+1,7,1,'s2') for y in(1,5,9))+r(9,1,3,1,'s6')+r(9,10,3,1,'s2')+r(1,5,3,2,'g3')
if __name__=='__main__':
    os.makedirs('specs',exist_ok=True);json.dump({'colors':C},open('specs/palette.json','w'),indent=1)
    A={'spoon-tales-logo':logo()};A.update({f'tableware-{k}':f() for k,f in I.items()})
    A.update({'rack-left':rack(('fork','chopsticks','straw')),'rack-right':rack(('ladle','skimmer','cleaver')),'chopstick-rail':rail(),'cursor-fork':cursor()})
    st='<style>'+''.join(f'.line-{k}{{fill:{C[k]};stroke:{C[k]};stroke-width:2;stroke-linejoin:round}}' for k in('ink','s0','red0'))+'</style>'
    for n,(w,h,s) in A.items(): open(f'specs/{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" shape-rendering="crispEdges">{st}{s}</svg>')
