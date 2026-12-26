"""Menu focus cursor: the game's own small spoon (spoon-fall frame 0), turned to point right, handle shortened.
Writes a portable-SVG spec; codeart2d/svg_render.py draws it (no image model).
usage: build_cursor_spoon.py <spoon-fall-sheet@8x.png> <out dir>"""
import sys,json
from PIL import Image
f=Image.open(sys.argv[1]).convert('RGBA').crop((0,0,128,256)).resize((16,32),0)
f=f.crop(f.getbbox());rows=[[f.getpixel((x,y)) for x in range(f.width)] for y in range(f.height)]
i=len(rows)-1                                   # drop repeated handle rows until 21 long
while len(rows)>21 and i>0:
    if i>12 and rows[i]==rows[i-1]: del rows[i]
    i-=1
w,h=len(rows),f.width;C={};s=''
for y in range(h):
    x=0
    while x<w:
        c=rows[w-1-x][y];n=1                    # quarter turn clockwise: bowl to the right
        while x+n<w and rows[w-1-x-n][y]==c: n+=1
        if c[3]: k=C.setdefault('#%02x%02x%02x'%c[:3],f'p{len(C)}');s+=f'<rect class="c-{k}" x="{x}" y="{y}" width="{n}" height="1"/>'
        x+=n
open(sys.argv[2]+'/cursor_spoon.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" shape-rendering="crispEdges">{s}</svg>')
json.dump({'colors':{k:c for c,k in C.items()}},open(sys.argv[2]+'/cursor_spoon.palette.json','w'),indent=1);print(w,h)
