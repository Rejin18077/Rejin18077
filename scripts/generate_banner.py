"""Render the profile's looping GIF. Requires Pillow: python -m pip install Pillow."""
from math import sin, cos, pi
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

W, H, COUNT = 900, 285, 60
FONT = '/usr/share/fonts/dejavu-sans-fonts/DejaVuSans.ttf'
BOLD = '/usr/share/fonts/dejavu-sans-fonts/DejaVuSans-Bold.ttf'
regular = lambda n: ImageFont.truetype(FONT, n)
bold = lambda n: ImageFont.truetype(BOLD, n)
small, tiny, title, body = bold(11), regular(9), bold(48), regular(16)
base = Image.new('RGB', (W, H))
draw = ImageDraw.Draw(base)
for y in range(H):
    draw.line((0,y,W,y), fill=(10 + y//145, 17 + y//95, 34 + y//45))
draw.line((0,52,W,52), fill=(27,40,64), width=1)
draw.line((0,233,W,233), fill=(27,40,64), width=1)
for x,c in [(47,'#6bf0cd'),(61,'#988af7'),(75,'#52657f')]:
    draw.ellipse((x-3,25-3,x+3,25+3),fill=c)
draw.text((754,23),'R E J I N  /  P R O F I L E',font=tiny,fill='#9aaac3')
draw.text((49,259),'RESEARCH  ·  CODE  ·  REAL-WORLD IMPACT',font=tiny,fill='#94a6c2')
draw.text((700,259),'PLAKSHA UNIVERSITY  /  MOHALI',font=tiny,fill='#94a6c2')
draw.text((49,79),"H E L L O ,   I ' M",font=small,fill='#72f1d4')
points=[(-1.0,-.4,.05),(-.52,-.85,-.25),(.20,-.85,.34),(.96,-.40,-.08),(.88,.52,.2),(.15,.87,-.3),(-.77,.68,.20),(0,0,0)]
edges=[(0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(6,0),(0,7),(1,7),(2,7),(3,7),(4,7),(5,7),(6,7),(1,5),(2,6)]
frames=[]
for i in range(COUNT):
    im=base.copy(); d=ImageDraw.Draw(im)
    # Text reveals in order, then remains legible throughout the rotation.
    progress=min(1, i/14)
    name='Rejin Prasad.'
    length=min(len(name),int(progress*len(name))+1)
    shown=name[:length]
    d.text((47+2,96+3),shown,font=title,fill='#304064')
    d.text((47,96),shown,font=title,fill='#f3f6ff')
    if i>=12:
        d.text((49,157),'Making machines see the world better.',font=body,fill='#bdcbe0')
    if i>=18:
        d.rounded_rectangle((49,192,254,216),radius=12,fill='#193345')
        d.text((62,198),'COMPUTER VISION / AI',font=small,fill='#86f4d8')
    # Perspective projection of a rotating three-dimensional graph.
    t=2*pi*i/COUNT; projected=[]
    for x,y,z in points:
        x1=x*cos(t)+z*sin(t); z1=-x*sin(t)+z*cos(t)
        y1=y*cos(.35)-z1*sin(.35); z2=y*sin(.35)+z1*cos(.35)
        scale=1/(1.7+z2*.32)
        projected.append((727+x1*135*scale,127+y1*125*scale,z2))
    for radius in (59,90):
        d.ellipse((727-radius,127-radius,727+radius,127+radius),outline='#273451',width=1)
    for a,b in edges:
        xa,ya,za=projected[a]; xb,yb,zb=projected[b]
        d.line((xa,ya,xb,yb),fill='#526a9d',width=1)
    for j in sorted(range(len(points)),key=lambda k: projected[k][2],reverse=True):
        x,y,z=projected[j]; r=8 if j==7 else max(3,int(5-z))
        if j==7: d.ellipse((x-14,y-14,x+14,y+14),outline='#716cae',width=1)
        d.ellipse((x-r,y-r,x+r,y+r),fill='#ab9aff' if j==7 else '#74ead5')
    frames.append(im.quantize(colors=128,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE))
out=Path(__file__).resolve().parents[1]/'assets'/'header-animated.gif'
frames[0].save(out,save_all=True,append_images=frames[1:],duration=100,loop=0,optimize=True,disposal=2)
print(f'Wrote {out} ({out.stat().st_size:,} bytes, {len(frames)} frames)')
