#!/usr/bin/env python3
"""Sleepy owl barista pouring a hilariously crooked latte heart."""
import math, os, random
from PIL import Image, ImageDraw, ImageFont
S=2; W=1024*S
img=Image.new('RGB',(W,W),(58,42,64)); d=ImageDraw.Draw(img,'RGBA')
def sc(v): return int(v*S)
def box(x,y,x2,y2): return [sc(x),sc(y),sc(x2),sc(y2)]
def ell(x,y,x2,y2,**k): d.ellipse(box(x,y,x2,y2),**k)
def rrect(x,y,x2,y2,r,**k): d.rounded_rectangle(box(x,y,x2,y2),radius=sc(r),**k)
def line(pts,**k):
    if 'width' in k: k['width']=sc(k['width'])
    d.line([(sc(x),sc(y)) for x,y in pts],**k)
def poly(pts,**k): d.polygon([(sc(x),sc(y)) for x,y in pts],**k)
def arc(x,y,x2,y2,a,b,**k):
    if 'width' in k: k['width']=sc(k['width'])
    d.arc(box(x,y,x2,y2),a,b,**k)
def font(sz): return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',sc(sz))
def text(x,y,s,sz,fill,anchor='mm'): d.text((sc(x),sc(y)),s,font=font(sz),fill=fill,anchor=anchor)
random.seed(11)

# dawn cafe wall gradient plum -> peach
for y in range(1024):
    t=y/1024
    d.line([(0,sc(y)),(W,sc(y))],fill=(int(74+120*t),int(52+70*t),int(88-10*t)))
# big round window sunrise behind owl
ell(70,60,620,610,fill=(255,196,120),outline=(70,44,54),width=sc(14))
ell(105,95,585,575,fill=(255,224,160))
ell(230,300,460,530,fill=(255,170,90)); ell(270,340,420,490,fill=(255,205,110))
for cx,cy in [(190,210),(470,180),(350,140)]:
    for dx,r in [(-45,38),(0,50),(48,40)]:
        ell(cx+dx-r,cy-r*.55,cx+dx+r,cy+r*.55,fill=(255,240,220,230))
line([(345,66),(345,604)],fill=(70,44,54),width=10); line([(76,335),(614,335)],fill=(70,44,54),width=10)
# menu board right
rrect(690,80,975,360,18,fill=(44,52,58),outline=(150,100,60),width=sc(10))
text(832,125,'MORNING',34,(255,220,160)); text(832,168,'MENU',34,(255,220,160))
line([(730,200),(935,200)],fill=(255,220,160),width=4)
for i,(a,b) in enumerate([('LATTE','5'),('MOCHA','6'),('NAP','FREE')]):
    text(735,240+i*48,a,26,(240,245,240),anchor='lm'); text(930,240+i*48,b,26,(255,205,110),anchor='rm')
# hanging lamps
for x in [140,520]:
    line([(x,0),(x,95)],fill=(40,30,40),width=6)
    poly([(x-58,150),(x+58,150),(x+28,92),(x-28,92)],fill=(232,120,80),outline=(150,70,45))
    ell(x-24,142,x+24,182,fill=(255,225,140))
    ell(x-90,130,x+90,260,fill=(255,220,140,45))
# shelf cups right
rrect(665,455,985,480,10,fill=(110,70,45))
for x,c in [(690,(240,150,140)),(775,(150,210,200)),(860,(250,210,130))]:
    rrect(x,400,x+68,458,10,fill=c,outline=(90,60,50),width=sc(4)); arc(x+55,410,x+95,450,270,90,fill=(90,60,50),width=7)

# counter
rrect(30,790,994,850,20,fill=(150,92,55),outline=(100,60,36),width=sc(6))
rrect(55,850,970,1000,16,fill=(72,110,105),outline=(45,78,75),width=sc(6))
for x in [110,370,630]:
    rrect(x,878,x+220,972,14,outline=(230,245,238,160),width=sc(5))
# croissants on plate left
ell(70,745,300,800,fill=(245,240,230),outline=(190,170,150),width=sc(4))
for cx,cy in [(130,745),(190,730),(245,748)]:
    for dx,r in [(-42,26),(-18,34),(10,38),(38,28)]:
        ell(cx+dx-r,cy-r*.7,cx+dx+r,cy+r*.7,fill=(222,150,70),outline=(170,105,45),width=sc(3))

# OWL body big left-center, slightly leaning (sleepy tilt via offset head)
ell(250,855,560,925,fill=(0,0,0,60))
# tail feathers
for dx in [-70,-25,25,70]:
    poly([(405+dx,800),(435+dx,800),(420+dx,885)],fill=(120,82,58),outline=(88,58,40))
# body
ell(215,420,600,860,fill=(156,106,72),outline=(102,66,42),width=sc(9))
ell(285,545,530,845,fill=(250,226,190))
# belly scallops
for row in range(4):
    for col in range(3):
        cx=345+col*62+(row%2)*28; cy=620+row*52
        arc(cx-30,cy-22,cx+30,cy+24,15,165,fill=(220,180,140),width=6)
# apron teal over belly lower
poly([(300,610),(515,610),(545,845),(275,845)],fill=(64,150,148),outline=(38,105,105))
rrect(300,585,515,632,16,fill=(64,150,148),outline=(38,105,105),width=sc(5))
line([(340,600),(330,500)],fill=(38,105,105),width=18); line([(475,600),(490,500)],fill=(38,105,105),width=18)
rrect(355,720,460,800,14,outline=(255,255,255,180),width=sc(5))
# tiny coffee bean logo on apron
ell(385,640,432,695,fill=(120,72,42)); arc(398,642,420,693,90,270,fill=(250,226,190),width=6)
# feet on counter
for cx in [335,475]:
    for dx in [-28,0,28]: line([(cx,855),(cx+dx,888)],fill=(245,166,35),width=15)
# left wing drooping sleepily
poly([(250,560),(150,700),(205,790),(300,700)],fill=(128,86,56),outline=(92,60,38))
for i in range(3): arc(185,640+i*42,285,710+i*42,20,150,fill=(92,60,38),width=6)
# head big, tilted: draw offset right/down a touch
ell(195,175,625,585,fill=(170,118,80),outline=(102,66,42),width=sc(9))
# ear tufts ruffled
for pts in [[(250,230),(205,120),(320,185)],[(300,205),(300,105),(385,180)],[(520,185),(585,105),(590,225)],[(565,230),(650,150),(625,270)]]:
    poly(pts,fill=(170,118,80),outline=(102,66,42))
# face heart mask cream
ell(255,255,565,545,fill=(252,234,205))
ell(255,255,430,470,fill=(252,234,205)); ell(390,255,565,470,fill=(252,234,205))
poly([(285,420),(535,420),(410,565)],fill=(252,234,205))
# ruffled feather spikes on cheeks
for x,y in [(262,380),(275,440),(555,380),(545,445)]:
    poly([(x,y),(x-38,y+18),(x+6,y+42)],fill=(252,234,205))
# eyes: left half-shut sleepy, right wide trying
# left eye
ell(292,330,392,430,fill=(255,255,255),outline=(102,66,42),width=sc(5))
ell(322,368,368,424,fill=(45,35,40)); ell(332,374,348,392,fill=(255,255,255))
ell(288,318,396,398,fill=(170,118,80))  # heavy rounded lid
ell(288,360,396,432,fill=(255,255,255))
ell(322,368,368,424,fill=(45,35,40)); ell(332,374,348,392,fill=(255,255,255))
arc(292,330,392,430,0,180,fill=(102,66,42),width=6)
line([(294,378),(390,386)],fill=(102,66,42),width=8)
for x in [315,345,375]: line([(x,380),(x-4,398)],fill=(102,66,42),width=6)
# right eye wide, pupil looking down at mug
ell(432,322,538,438,fill=(255,255,255),outline=(102,66,42),width=sc(5))
ell(465,360,518,428,fill=(45,35,40)); ell(478,368,498,390,fill=(255,255,255)); ell(500,404,512,418,fill=(255,255,255))
arc(438,300,532,355,205,335,fill=(102,66,42),width=9)
arc(300,300,390,350,205,330,fill=(102,66,42),width=9)
# under-eye sleepy bags
arc(305,425,385,465,15,165,fill=(210,170,140),width=6)
arc(445,432,528,472,15,165,fill=(210,170,140),width=6)
# beak small, yawning open
poly([(382,438),(442,438),(412,492)],fill=(245,166,35),outline=(190,120,25))
ell(392,462,432,500,fill=(150,70,60))
# cheeks
ell(272,445,340,492,fill=(255,160,145,180)); ell(485,445,553,492,fill=(255,160,145,180))
# one ruffled feather sticking up
poly([(405,195),(440,110),(475,195)],fill=(170,118,80),outline=(102,66,42))
# Zzz floating beside the head, clear of the menu
for x,y,s in [(648,300,40),(642,228,54),(650,145,68)]:
    text(x,y,'Z',s,(255,240,210))
# right wing extended holding pitcher toward mug
poly([(545,575),(745,540),(790,600),(570,700)],fill=(128,86,56),outline=(92,60,38))
for i in range(3): line([(605+i*48,585),(640+i*48,650)],fill=(92,60,38),width=6)

# MUG foreground right big
ell(600,880,940,945,fill=(0,0,0,60))
ell(615,845,925,905,fill=(245,240,230),outline=(190,170,150),width=sc(5))  # saucer
# mug body
poly([(640,670),(900,670),(875,865),(665,865)],fill=(232,84,74),outline=(160,50,45))
ell(638,600,902,712,fill=(255,250,240),outline=(160,50,45),width=sc(7))
# coffee surface, seen from above so the latte art reads
ell(660,612,880,700,fill=(122,72,42))
ell(676,620,864,692,fill=(150,92,55))
# crooked heart latte art: tiny left lobe, giant right lobe, tip bent hard left
ell(700,626,750,662,fill=(255,246,228))
ell(748,618,842,672,fill=(255,246,228))
poly([(704,646),(838,646),(782,694),(742,664)],fill=(255,246,228))
poly([(742,664),(782,694),(716,694)],fill=(255,246,228))  # bent tail flick
# mug handle + stripe + sleepy face on mug
arc(875,690,975,830,270,95,fill=(160,50,45),width=26)
arc(875,690,975,830,270,95,fill=(232,84,74),width=15)
rrect(655,790,885,825,12,fill=(255,220,160))
for cx in [725,805]:
    arc(cx-22,715,cx+22,750,15,165,fill=(255,240,230),width=7)
arc(745,745,790,775,15,165,fill=(255,240,230),width=7)
# pitcher tilted above mug, spout down-left, held by wing tip
poly([(705,500),(815,470),(838,565),(735,600)],fill=(200,212,220),outline=(110,130,145))
poly([(708,512),(648,552),(712,572)],fill=(200,212,220),outline=(110,130,145))  # spout
ell(702,478,818,522,fill=(255,252,245),outline=(110,130,145),width=sc(5))
arc(808,485,882,570,270,100,fill=(110,130,145),width=14)
line([(735,600),(838,565)],fill=(160,180,195),width=6)
# milk stream wobbly thin into mug, missing heart center a bit
line([(660,558),(698,598),(728,640)],fill=(255,252,245),width=13)
line([(660,558),(698,598),(728,640)],fill=(255,255,255),width=7)
for x,y,r in [(712,622,7),(748,652,6),(700,590,5)]:
    ell(x-r,y-r,x+r,y+r,fill=(255,252,245))
# (steam omitted: the Zzz and yawning beak already tell the story)
# sparkles
for cx,cy,s in [(120,650,22),(950,600,24),(640,420,18)]:
    poly([(cx,cy-s),(cx+s*.28,cy-s*.28),(cx+s,cy),(cx+s*.28,cy+s*.28),(cx,cy+s),(cx-s*.28,cy+s*.28),(cx-s,cy),(cx-s*.28,cy-s*.28)],fill=(255,215,110))

img=img.resize((1024,1024),Image.LANCZOS)
os.makedirs(os.path.join(os.path.dirname(__file__),'..','assets'),exist_ok=True)
out=os.path.join(os.path.dirname(__file__),'..','assets','entry.png')
img.save(out,optimize=True); print(out,img.size,os.path.getsize(out))
