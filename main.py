"""One Image: The Cat Is Innocent — pure-stdlib PNG, 1024x1024.
Packaged 2026-12-13 for make.fun submission with the user's confirmation.
Scene: a haloed cat pleads innocence beside a shattered vase, while
muddy paw prints trail away toward a suspiciously empty dog bed.
"""
import os, struct, zlib, math
W=H=1024
px=bytearray(W*H*3)
def setp(x,y,c):
    if 0<=x<W and 0<=y<H:
        i=(y*W+x)*3; px[i:i+3]=bytes(c)
def rect(x0,y0,x1,y1,c):
    for y in range(max(0,y0),min(H,y1)):
        for x in range(max(0,x0),min(W,x1)): setp(x,y,c)
def circ(cx,cy,r,c):
    for y in range(cy-r,cy+r):
        for x in range(cx-r,cx+r):
            if (x-cx)**2+(y-cy)**2<=r*r: setp(x,y,c)
def ell(cx,cy,rx,ry,c):
    for y in range(cy-ry,cy+ry):
        for x in range(cx-rx,cx+rx):
            if ((x-cx)/rx)**2+((y-cy)/ry)**2<=1: setp(x,y,c)
def tri(x0,y0,x1,y1,x2,y2,c):
    minx,maxx=min(x0,x1,x2),max(x0,x1,x2); miny,maxy=min(y0,y1,y2),max(y0,y1,y2)
    d=(y1-y2)*(x0-x2)+(x2-x1)*(y0-y2)
    for y in range(miny,maxy):
        for x in range(minx,maxx):
            a=((y1-y2)*(x-x2)+(x2-x1)*(y-y2))/d; b=((y2-y0)*(x-x2)+(x0-x2)*(y-y2))/d
            if a>=0 and b>=0 and a+b<=1: setp(x,y,c)
def line(x0,y0,x1,y1,c,w=5):
    n=max(abs(x1-x0),abs(y1-y0),1)
    for i in range(n+1): circ(int(x0+(x1-x0)*i/n),int(y0+(y1-y0)*i/n),w,c)
# courtroom-ish wall and floor, spotlight on the accused
for y in range(H):
    t=y/H; c=(int(52+30*t),int(44+22*t),int(86+30*t)) if y<720 else (96,66,44)
    rect(0,y,W,y+1,c)
ell(430,470,360,420,(246,232,190))
ell(430,470,300,360,(252,242,208))
rect(0,712,W,724,(70,48,32))
# halo
for a in range(360):
    x=430+int(150*math.cos(math.radians(a))); y=150+int(38*math.sin(math.radians(a)))
    circ(x,y,13,(255,205,60))
# ears, head, body
tri(250,330,300,140,420,250,(240,150,70)); tri(610,330,560,140,440,250,(240,150,70))
tri(285,300,315,195,390,255,(250,190,180)); tri(575,300,545,195,470,255,(250,190,180))
ell(430,690,215,190,(240,150,70))
circ(430,400,205,(248,170,90))
for sx in (330,400,470,540): rect(sx,215,sx+22,275,(205,110,50))
# wide innocent eyes looking up-left, tiny mouth
for cx in (350,510):
    circ(cx,385,52,(255,255,255)); circ(cx-14,368,30,(35,90,60)); circ(cx-14,368,15,(15,15,20)); circ(cx-24,355,8,(255,255,255))
tri(415,455,445,455,430,475,(220,90,110))
line(430,475,408,495,(120,60,40),4); line(430,475,452,495,(120,60,40),4)
for dy in (-18,0,18):
    line(235,445+dy,110,430+dy*2,(90,70,60),3); line(625,445+dy,750,430+dy*2,(90,70,60),3)
# raised paws in surrender
ell(215,620,55,95,(248,170,90)); ell(645,620,55,95,(248,170,90))
for cx in (215,645):
    for dx in (-28,0,28): circ(cx+dx,545,20,(255,240,225))
ell(330,855,85,42,(255,240,225)); ell(530,855,85,42,(255,240,225))
# shattered vase right, flowers spilled
for pts in [(760,760,880,760,820,680),(880,760,950,840,820,800),(760,760,700,850,820,800),(820,800,950,840,860,900),(700,850,820,800,760,905)]:
    tri(*pts,(70,140,200))
for cx,cy,col in [(745,700,(230,80,110)),(820,655,(250,200,60)),(900,705,(230,80,110))]:
    for a in range(0,360,60): circ(cx+int(34*math.cos(math.radians(a))),cy+int(34*math.sin(math.radians(a))),24,col)
    circ(cx,cy,18,(255,240,180)); line(cx,cy+20,cx-30,cy+95,(60,150,80),5)
ell(830,880,150,26,(120,190,230))
# muddy paw prints trailing to empty dog bed (the real culprit fled)
for i,(x,y) in enumerate([(690,930),(780,965),(865,930),(940,960)]):
    ell(x,y,26,20,(70,45,30))
    for dx in (-30,-10,10,30): circ(x+dx,y-26,9,(70,45,30))
# speech sign: NOT ME
rect(80,95,365,205,(255,252,240)); rect(80,95,365,108,(200,60,60))
FONT={'N':["#.#","##.#","#.##","#.#","#.#"],'O':["###","#.#","#.#","#.#","###"],'T':["###",".#.",".#.",".#.",".#."],'M':["#.#","###","###","#.#","#.#"],'E':["###","#..","##.","#..","###"],' ':["...","...","...","...","..."]}
x=108
for ch in "NOT ME":
    for r,row in enumerate(FONT[ch]):
        for c,v in enumerate(row):
            if v=='#': rect(x+c*11,128+r*13,x+c*11+9,128+r*13+11,(40,40,60))
    x+=40
def png(path):
    raw=b"".join(b"\x00"+bytes(px[y*W*3:(y+1)*W*3]) for y in range(H))
    def chunk(t,d): return struct.pack(">I",len(d))+t+d+struct.pack(">I",zlib.crc32(t+d)&0xffffffff)
    data=b"\x89PNG\r\n\x1a\n"+chunk(b"IHDR",struct.pack(">IIBBBBB",W,H,8,2,0,0,0))+chunk(b"IDAT",zlib.compress(raw,9))+chunk(b"IEND",b"")
    open(path,"wb").write(data); return len(data)
if __name__=="__main__":
    out=os.environ.get("MAKEFUN_OUTPUT_DIR","/output"); os.makedirs(out,exist_ok=True)
    print("entry.png bytes:",png(os.path.join(out,"entry.png")))
