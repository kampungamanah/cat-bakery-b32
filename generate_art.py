#!/usr/bin/env python3
"""Dev-only renderer for artwork.png (Pillow). main.py does not import this."""
import math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

S=2; W=1024
img=Image.new("RGB",(W*S,W*S),(23,63,58)); d=ImageDraw.Draw(img,"RGBA")
def sc(v): return v*S
def box(b): return [x*S for x in b]
def E(b,fill=None,outline=None,width=1): d.ellipse(box(b),fill=fill,outline=outline,width=int(width*S))
def R(b,fill=None,outline=None,width=1,r=0):
    if r: d.rounded_rectangle(box(b),radius=r*S,fill=fill,outline=outline,width=int(width*S))
    else: d.rectangle(box(b),fill=fill,outline=outline,width=int(width*S))
def P(pts,fill=None,outline=None,width=1):
    q=[(x*S,y*S) for x,y in pts]; d.polygon(q,fill=fill)
    if outline: d.line(q+[q[0]],fill=outline,width=int(width*S),joint="curve")
def L(pts,fill,width=3):
    d.line([(x*S,y*S) for x,y in pts],fill=fill,width=int(width*S),joint="curve")
def A(b,start,end,fill,width=3): d.arc(box(b),start,end,fill=fill,width=int(width*S))
def font(sz,bold=True):
    p="/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    return ImageFont.truetype(p,int(sz*S))
def text(xy,s,sz,fill,anchor="mm",bold=True,stroke=0,sc_=(0,0,0)):
    d.text((xy[0]*S,xy[1]*S),s,font=font(sz,bold),fill=fill,anchor=anchor,stroke_width=int(stroke*S),stroke_fill=sc_)
random.seed(1225)

# wall + warm glow
for y in range(0,1024,4):
    t=y/1024; d.rectangle([0,y*S,1024*S,(y+4)*S],fill=(int(18+20*t),int(58+18*t),int(54+8*t)))
glow=Image.new("RGBA",img.size,(0,0,0,0)); gd=ImageDraw.Draw(glow)
gd.ellipse(box([170,40,900,760]),fill=(255,176,82,105)); glow=glow.filter(ImageFilter.GaussianBlur(90*S))
img.paste(Image.alpha_composite(img.convert("RGBA"),glow).convert("RGB"),(0,0)); d=ImageDraw.Draw(img,"RGBA")
for _ in range(160):
    x,y=random.uniform(0,1024),random.uniform(0,700); r=random.uniform(1,2.6)
    E([x-r,y-r,x+r,y+r],fill=(255,225,170,55))
# floor
P([(0,900),(1024,900),(1024,1024),(0,1024)],fill=(92,52,34))
for x in range(-200,1200,150): L([(x,1024),(x+90,900)],(70,38,26,160),4)

# snowy arched window (left) - night, humans gone
R([52,104,322,462],fill=(43,31,28),r=28)
d.pieslice(box([52,52,322,322]),180,360,fill=(43,31,28))
R([70,122,304,444],fill=(22,42,78),r=18); d.pieslice(box([70,70,304,304]),180,360,fill=(22,42,78))
E([238,96,282,140],fill=(255,238,190))  # moon
E([226,90,266,130],fill=(22,42,78))
for _ in range(70):
    x,y=random.uniform(80,295),random.uniform(85,360); r=random.uniform(1.5,3.5); E([x-r,y-r,x+r,y+r],fill=(255,255,255,210))
P([(70,392),(150,348),(225,392),(304,360),(304,444),(70,444)],fill=(225,238,248))
P([(70,400),(180,350),(304,405),(304,444),(70,444)],fill=(245,250,255))
for x,y in [(105,370),(205,385),(262,365)]:
    P([(x-28,y+34),(x,y),(x+28,y+34)],fill=(38,92,70)); R([x-5,y+30,x+5,y+44],fill=(90,55,35))
L([(187,78),(187,444)],(43,31,28),10); L([(70,272),(304,272)],(43,31,28),10)
# CLOSED sign hanging crooked on window
L([(132,150),(150,196)],(210,180,130),3); L([(238,150),(224,196)],(210,180,130),3)
sign=Image.new("RGBA",(220*S,86*S),(0,0,0,0)); sd=ImageDraw.Draw(sign)
sd.rounded_rectangle([4*S,4*S,216*S,82*S],radius=14*S,fill=(250,240,214,255),outline=(150,42,42,255),width=5*S)
sd.text((110*S,44*S),"CLOSED",font=font(42),fill=(150,42,42),anchor="mm")
sign=sign.rotate(7,expand=True,resample=Image.BICUBIC); img.paste(sign,(int(78*S),int(188*S)),sign); d=ImageDraw.Draw(img,"RGBA")
# wreath on window top-left corner
for a in range(0,360,18):
    x=92+34*math.cos(math.radians(a)); y=128+34*math.sin(math.radians(a)); E([x-15,y-15,x+15,y+15],fill=(35,105,66))
for a in range(10,360,45):
    x=92+34*math.cos(math.radians(a)); y=128+34*math.sin(math.radians(a)); E([x-6,y-6,x+6,y+6],fill=(205,48,52))
P([(92,158),(74,186),(92,178),(110,186)],fill=(190,40,48))

# shelf right with jars + gingerbread
R([700,150,978,172],fill=(105,62,38),r=6); R([700,258,978,280],fill=(105,62,38),r=6)
for x,c in [(730,(196,52,52)),(790,(238,190,92)),(850,(70,130,92)),(915,(238,225,200))]:
    R([x-24,92,x+24,150],fill=c,r=8); R([x-26,82,x+26,96],fill=(90,52,32),r=5)
    E([x-10,112,x+10,132],fill=(255,248,230,200))
def ginger(cx,cy,s=1,icing=(255,250,240)):
    c=(166,96,48)
    E([cx-16*s,cy-42*s,cx+16*s,cy-10*s],fill=c)          # head
    R([cx-15*s,cy-14*s,cx+15*s,cy+34*s],fill=c,r=int(12*s))
    L([(cx-13*s,cy-2*s),(cx-34*s,cy+16*s)],c,int(15*s)); L([(cx+13*s,cy-2*s),(cx+34*s,cy+16*s)],c,int(15*s))
    L([(cx-8*s,cy+30*s),(cx-18*s,cy+54*s)],c,int(16*s)); L([(cx+8*s,cy+30*s),(cx+18*s,cy+54*s)],c,int(16*s))
    E([cx-8*s,cy-30*s,cx-2*s,cy-24*s],fill=icing); E([cx+2*s,cy-30*s,cx+8*s,cy-24*s],fill=icing)
    A([cx-8*s,cy-26*s,cx+8*s,cy-12*s],15,165,icing,int(3*s))
    for dy in (2,16): E([cx-4*s,cy+dy*s,cx+4*s,cy+(dy+8)*s],fill=(205,48,52))
for x in (745,825,905): ginger(x,205,0.82)

# string lights
for (x0,x1,sag,y0) in [(0,512,86,18),(512,1024,86,18)]:
    pts=[(x0+(x1-x0)*t/40, y0+sag*math.sin(math.pi*t/40)) for t in range(41)]
    L(pts,(30,26,22),4)
    cols=[(255,92,82),(255,205,92),(110,220,150),(120,190,255),(255,150,200)]
    for i,t in enumerate(range(2,40,4)):
        x,y=pts[t]; c=cols[i%5]
        E([x-17,y-4,x+17,y+30],fill=c+(70,)); E([x-9,y+2,x+9,y+24],fill=c); E([x-3,y+5,x+2,y+11],fill=(255,255,255,220))

# oven (right, glowing, working)
R([748,420,972,770],fill=(58,54,60),r=22,outline=(30,28,34),width=5)
R([748,420,972,478],fill=(76,70,80),r=20)
for x in (792,860,928):
    E([x-19,433,x+19,471],fill=(235,225,205),outline=(30,28,34),width=4)
    L([(x,452),(x+11,441)],(190,40,48),5); E([x-4,448,x+4,456],fill=(30,28,34))
R([782,500,938,668],fill=(42,24,20),r=18,outline=(150,145,155),width=6)
R([796,514,924,654],fill=(255,138,44),r=14)
R([796,580,924,654],fill=(255,176,64),r=12)
for x in (828,868,902):
    E([x-24,596,x+24,622],fill=(150,84,40)); 
    for dx,dy in [(-10,4),(6,0),(0,9)]: E([x+dx-3,604+dy,x+dx+3,610+dy],fill=(70,38,24))
L([(782,500),(938,500)],(190,185,195),8)
R([782,690,938,716],fill=(40,38,44),r=10); L([(800,703),(920,703)],(190,185,195),7)
# steam from oven top tray
for x in (812,868,922):
    pts=[(x+14*math.sin(t/16),408-t) for t in range(0,64,6)]; L(pts,(255,250,240,150),6)

# order tickets clipped up (he's RUNNING the place)
L([(330,150),(700,132)],(230,210,170),3)
for i,x in enumerate(range(356,690,66)):
    y=148-i*2; R([x,y,x+50,y+66],fill=(252,246,226),r=4,outline=(190,170,140),width=2)
    E([x+19,y-6,x+31,y+6],fill=(205,48,52))
    for j in range(3): L([(x+9,y+18+j*13),(x+41,y+18+j*13)],(150,140,125),3)
    L([(x+10,y+50),(x+20,y+60),(x+42,y+38)],(45,140,80),5)  # tick

# ---------- CAT (focal, caught) ----------
# tail curling right, tip near oven dial, bell
pts=[(630+185*math.sin(t/150),720-t) for t in range(0,360,8)]
L(pts,(214,116,44),40); L(pts,(240,140,58),30)
for t in range(50,350,58):
    x=630+185*math.sin(t/150); y=720-t; L([(x-15,y),(x+15,y-6)],(178,84,34),8)
E([788,344,824,380],fill=(255,205,72),outline=(170,120,30),width=3); L([(794,366),(818,366)],(170,120,30),4)

# left arm up holding tray (viewer left)
L([(420,600),(300,500),(252,438)],(240,140,58),58)
for t in (0.25,0.55,0.85):
    x=420+(252-420)*t; y=600+(438-600)*t; L([(x-24,y+14),(x+18,y-20)],(178,84,34),9)
# body / apron behind counter
P([(398,560),(626,560),(668,780),(356,780)],fill=(240,140,58))
P([(430,560),(594,560),(624,780),(400,780)],fill=(252,244,224))
P([(452,560),(512,622),(572,560),(572,586),(512,650),(452,586)],fill=(196,52,52))
R([404,664,620,684],fill=(196,52,52),r=8)
R([472,690,552,756],fill=(196,52,52),r=12)
ginger(512,716,0.42)
L([(430,560),(400,780)],(220,205,180),5); L([(594,560),(624,780)],(220,205,180),5)
# flour smears on apron
for x,y,r in [(455,660,16),(575,640,13),(545,760,18)]: E([x-r,y-r//2,x+r,y+r//2],fill=(255,255,255,190))

# head
for sgn in (-1,1):  # ears
    cx=512+sgn*118
    P([(cx-62,268),(cx+sgn*18,128),(cx+70,250)],fill=(240,140,58),outline=(178,84,34),width=5)
    P([(cx-34,252),(cx+sgn*12,168),(cx+40,240)],fill=(248,178,168))
E([342,208,682,548],fill=(246,152,66),outline=(178,84,34),width=6)
# tabby stripes forehead + cheeks
for dx in (-64,-22,22,64): L([(512+dx,222),(512+dx*0.8,272)],(190,94,38),13)
for sgn in (-1,1):
    for dy in (0,34): L([(512+sgn*158,392+dy),(512+sgn*112,402+dy)],(190,94,38),10)
# muzzle / chin cream
E([418,404,606,540],fill=(255,238,214))
E([452,478,572,548],fill=(255,238,214))
# eyes wide, caught, looking at viewer
for cx in (446,578):
    E([cx-42,318,cx+42,410],fill=(255,252,244),outline=(120,62,30),width=5)
    E([cx-27,332,cx+27,398],fill=(62,150,92))
    E([cx-13,340,cx+13,392],fill=(24,20,20))
    E([cx-16,338,cx-2,354],fill=(255,255,255)); E([cx+8,378,cx+17,387],fill=(255,255,255,220))
# raised brows
A([398,292,494,344],195,330,(150,72,32),9); A([530,292,626,344],210,345,(150,72,32),9)
# nose + small shocked 'o' mouth
P([(492,432),(532,432),(512,456)],fill=(232,105,125),outline=(180,70,92),width=3)
E([494,468,530,506],fill=(120,44,44),outline=(150,72,32),width=4)
E([503,488,521,502],fill=(238,130,140))
# flour on nose/cheek + whiskers
E([470,420,506,442],fill=(255,255,255,220)); E([586,438,628,466],fill=(255,255,255,200))
for sgn in (-1,1):
    for dy,tilt in [(-16,-26),(0,0),(16,26)]:
        L([(512+sgn*74,448+dy),(512+sgn*196,448+dy+tilt)],(255,250,240,230),5)
# rosy cheeks
E([378,424,434,466],fill=(248,150,130,130)); E([590,424,646,466],fill=(248,150,130,130))

# chef hat, tilted (drawn on rotated layer)
hat=Image.new("RGBA",(420*S,240*S),(0,0,0,0)); hd=ImageDraw.Draw(hat)
for b in [(40,70,190,200),(130,28,300,190),(235,70,385,200),(90,95,340,215)]:
    hd.ellipse(box(b),fill=(255,252,246,255),outline=(214,204,190,255),width=5*S)
hd.rounded_rectangle(box([78,158,352,222]),radius=18*S,fill=(255,252,246,255),outline=(196,52,52,255),width=6*S)
for x in range(110,340,46): hd.ellipse(box([x,182,x+16,198]),fill=(196,52,52,255))
hat=hat.rotate(-9,expand=True,resample=Image.BICUBIC)
img.paste(hat,(int(300*S),int(38*S)),hat); d=ImageDraw.Draw(img,"RGBA")

# right paw up: SHHH (the secret)
L([(612,610),(650,545),(592,505)],(240,140,58),54)
E([540,448,614,524],fill=(246,152,66),outline=(178,84,34),width=5)
for dx in (-20,0,20): L([(577+dx,458),(577+dx,490)],(178,84,34),6)
E([562,492,592,516],fill=(248,178,168))  # pad
# caught! sweat drops
for x,y in [(330,330),(694,322),(716,386)]:
    P([(x,y-20),(x-12,y+8),(x+12,y+8)],fill=(150,215,245)); E([x-12,y,x+12,y+20],fill=(150,215,245))
# paw holding tray + tray of bakes (top-left of cat)
E([218,404,286,462],fill=(246,152,66),outline=(178,84,34),width=5)
E([92,392,392,440],fill=(196,200,208),outline=(120,125,135),width=5)
E([112,398,372,430],fill=(228,232,238))
ginger(168,352,0.95); ginger(318,352,0.95)
# stollen loaf centre of tray
R([205,338,282,402],fill=(232,196,140),r=26,outline=(180,130,80),width=4)
for x in range(218,272,16): E([x,352,x+10,364],fill=(255,252,246))
for x in (228,252): E([x,374,x+12,386],fill=(205,48,52))
for x in (150,245,335):
    pts=[(x+10*math.sin(t/14),318-t) for t in range(0,52,6)]; L(pts,(255,250,240,140),5)

# ---------- counter ----------
R([28,742,996,792],fill=(122,72,42),r=14,outline=(80,46,28),width=5)   # top slab
R([48,788,976,972],fill=(150,44,48),r=16,outline=(96,28,34),width=5)
# glass display with pies/cakes
R([86,812,700,946],fill=(255,226,178),r=14,outline=(255,240,210),width=6)
R([86,812,700,946],fill=(190,225,235,70),r=14)
for i,x in enumerate(range(140,680,92)):
    # mince pie / tart
    P([(x-36,918),(x+36,918),(x+26,884),(x-26,884)],fill=(196,132,66))
    E([x-30,866,x+30,894],fill=(232,180,104),outline=(170,110,55),width=3)
    for dx in (-14,0,14): L([(x+dx,870),(x+dx,890)],(170,110,55),4)
    E([x-7,852,x+7,868],fill=(205,48,52) if i%2 else (60,140,80))
L([(110,830),(300,930)],(255,255,255,90),16); L([(380,830),(500,930)],(255,255,255,70),12)
# counter front right: menu board + till
R([724,812,946,946],fill=(38,74,66),r=12,outline=(255,240,210),width=5)
text((835,842),"TONIGHT",30,(255,214,140))
text((835,884),"mince pies",27,(255,250,240),bold=False)
text((835,920),"gingerbread ✓",27,(255,250,240),bold=False)
# on counter: cake dome left, gingerbread house right, bowl, flour sack, rolling pin
E([70,664,232,756],fill=(200,232,242,110),outline=(240,250,252),width=5)
E([138,656,164,680],fill=(205,48,52))
R([96,724,206,752],fill=(238,225,200),r=8)
R([112,688,190,728],fill=(122,66,44),r=10); R([112,688,190,704],fill=(255,250,240),r=8)
for x in (128,150,172): E([x,676,x+14,692],fill=(205,48,52))
# gingerbread house
R([716,646,846,752],fill=(166,96,48),r=8,outline=(120,64,32),width=4)
P([(700,652),(781,584),(862,652)],fill=(140,76,40),outline=(255,250,240),width=7)
R([758,694,804,752],fill=(110,58,32),r=16); E([792,724,802,734],fill=(255,205,72))
for x in (728,818): R([x,676,x+26,706],fill=(255,205,110),r=6,outline=(255,250,240),width=3)
for x in range(716,850,24): E([x,640,x+12,652],fill=(205,48,52) if (x//24)%2 else (80,180,110))
# mixing bowl + dough + rolling pin centre-left on counter
P([(258,706),(392,706),(362,756),(288,756)],fill=(70,130,150),outline=(44,90,108),width=4)
E([272,684,378,720],fill=(250,232,196))
L([(392,742),(486,724)],(214,170,116),22); L([(378,746),(402,742)],(150,100,60),14); L([(486,724),(512,720)],(150,100,60),14)
# flour sack
P([(560,752),(566,680),(640,680),(650,752)],fill=(240,228,204),outline=(190,170,140),width=4)
R([566,664,640,690],fill=(214,196,168),r=8)
E([588,706,620,734],fill=(196,52,52)); text((604,720),"F",24,(255,250,240))
# flour dust + paw prints across counter top
for _ in range(90):
    x,y=random.uniform(50,970),random.uniform(748,786); r=random.uniform(2,7); E([x-r,y-r/2,x+r,y+r/2],fill=(255,255,255,170))
def paw(x,y,s=1,alpha=220):
    E([x-13*s,y-8*s,x+13*s,y+12*s],fill=(255,255,255,alpha))
    for dx,dy in [(-16,-14),(-6,-20),(6,-20),(16,-14)]: E([x+dx*s-6*s,y+dy*s-6*s,x+dx*s+6*s,y+dy*s+6*s],fill=(255,255,255,alpha))
paw(300,772,0.9); paw(430,780,0.9); paw(660,774,0.9); paw(880,780,0.9)
paw(120,985,1.1,150); paw(240,1002,1.1,120); paw(880,990,1.1,150)

# garland along counter front top
pts=[(60+900*t/60,800+16*math.sin(t/3.2)) for t in range(61)]; L(pts,(35,105,66),9)
for i in range(0,61,5):
    x,y=pts[i]; E([x-7,y-7,x+7,y+7],fill=(205,48,52) if i%10==0 else (255,205,92))

# vignette
vig=Image.new("RGBA",img.size,(0,0,0,0)); vd=ImageDraw.Draw(vig)
vd.ellipse(box([-260,-260,1284,1284]),fill=(0,0,0,0),outline=(10,8,20,150),width=int(190*S))
vig=vig.filter(ImageFilter.GaussianBlur(70*S))
img=Image.alpha_composite(img.convert("RGBA"),vig).convert("RGB")
img=img.resize((1024,1024),Image.LANCZOS)
img.save("artwork.png",optimize=True)
print("saved")
