from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np, math, argparse
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
AS=ROOT/'assets'
AS.mkdir(exist_ok=True)
W=960
BG=(11,7,24)
P=(155,105,255)
BR=(212,180,255)
TEXT=(246,239,255)
MUT=(179,164,211)
MUT2=(134,114,172)
BORDER=(70,48,114)
FONTBASE=str(Path(__file__).resolve().parent/'fonts')+'/'
fontpaths={'bold':'space-grotesk/SpaceGrotesk_700Bold.ttf','regular':'space-grotesk/SpaceGrotesk_400Regular.ttf','mono':'dm-mono/DMMono_400Regular.ttf','body':'manrope/Manrope_400Regular.ttf','strong':'manrope/Manrope_700Bold.ttf'}
fonts={}
def f(name,sz):
    if (name,sz) not in fonts: fonts[name,sz]=ImageFont.truetype(FONTBASE+fontpaths[name],sz)
    return fonts[name,sz]
def txt(d,xy,s,sz=16,fill=TEXT,name='regular',anchor=None):
    d.text(xy,s,font=f(name,sz),fill=fill,anchor=anchor)
def line(d,pts,c,w=1): d.line(pts,fill=c,width=w)
def mix(a,b,t): return tuple(int(x+(y-x)*t) for x,y in zip(a,b))
def glowbg(w,h, cx=.78,cy=.42):
    yy,xx=np.mgrid[:h,:w]; X=xx/w;Y=yy/h
    t=np.exp(-(((X-cx)/.42)**2+((Y-cy)/.82)**2)*1.9)
    t2=np.exp(-(((X-.08)/.55)**2+((Y-.9)/.95)**2)*2.8)
    ar=np.empty((h,w,3),np.uint8)
    for j in range(3): ar[:,:,j]=np.clip(BG[j]+t*[34,12,64][j]+t2*[13,5,22][j],0,255)
    return Image.fromarray(ar)
def panel(w,h, cx=.8, cy=.4):
    a=glowbg(w,h,cx,cy); d=ImageDraw.Draw(a)
    d.rounded_rectangle((1,1,w-2,h-2),radius=19,outline=(83,54,130),width=2)
    # angular corner markers
    for x,y,sx,sy in [(15,15,1,1),(w-16,15,-1,1),(15,h-16,1,-1),(w-16,h-16,-1,-1)]:
        line(d,[(x,y+sy*12),(x,y),(x+sx*12,y)],(122,81,199))
    return a
def pill(d,x,y,w,label,accent=False):
    d.rounded_rectangle((x,y,x+w,y+31),radius=15,fill=(37,23,67) if accent else (22,14,41),outline=(117,76,191) if accent else (72,51,113))
    txt(d,(x+w/2,y+15.5),label,12,BR if accent else MUT,'mono','mm')
def save_gif(frames,path,duration=85, hold=None):
    # One global palette derived from several frames, to reduce flicker and file size
    n=min(8,len(frames)); picks=np.linspace(0,len(frames)-1,n,dtype=int)
    thumb=Image.new('RGB',(frames[0].width,frames[0].height*n))
    for k,i in enumerate(picks): thumb.paste(frames[i],(0,k*frames[0].height))
    pal=thumb.quantize(colors=192,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE)
    quant=[frame.quantize(palette=pal,dither=Image.Dither.NONE) for frame in frames]
    dur=[duration]*len(quant) if hold is None else hold
    quant[0].save(path,save_all=True,append_images=quant[1:],duration=dur,loop=0,optimize=True,disposal=1)
def orbit(cx,cy,rx,ry,ang,t):
    c,s=math.cos(ang),math.sin(ang);x=rx*math.cos(t);y=ry*math.sin(t)
    return (cx+x*c-y*s,cy+x*s+y*c)
def star(d,x,y,r,col):
    line(d,[(x-r,y),(x+r,y)],col)
    line(d,[(x,y-r),(x,y+r)],col)
def hero():
    h=302; base=panel(W,h); d=ImageDraw.Draw(base)
    # right geometric grid, only in artwork region
    for x in range(565,943,27): line(d,[(x,28),(x,268)],(40,23,69))
    for y in range(32,272,27): line(d,[(568,y),(930,y)],(40,23,69))
    cx,cy=751,152
    for rx,ry in [(139,85),(111,68),(65,42)]:
        pts=[orbit(cx,cy,rx,ry,-.51,k*math.tau/150) for k in range(151)]
        line(d,pts,(76,46,123),1)
    for a in [-.51, .63, 1.62]:
        pts=[orbit(cx,cy,132,47,a,k*math.tau/120) for k in range(121)]
        line(d,pts,(103,57,163),1)
    # crystalline core, triangles
    pts=[(cx,cy-59),(cx+50,cy-18),(cx+36,cy+41),(cx-5,cy+61),(cx-47,cy+13),(cx-39,cy-32)]
    d.polygon(pts,fill=(36,20,78),outline=(169,118,255),width=2)
    d.polygon([pts[0],pts[1],(cx+2,cy-1),pts[-1]],fill=(84,44,153))
    d.polygon([pts[1],pts[2],pts[3],(cx+2,cy-1)],fill=(53,29,112))
    d.polygon([pts[3],pts[4],pts[5],(cx+2,cy-1)],fill=(44,25,95))
    for p in pts: line(d,[(cx+2,cy-1),p],(117,75,193),1)
    for x,y,r in [(609,66,3),(867,78,5),(889,219,4),(621,237,3),(814,39,2),(711,263,2)]:
        star(d,x,y,r,(149,111,222))
    d.rounded_rectangle((39,29,218,60),radius=15,fill=(36,22,65),outline=(103,72,153))
    d.ellipse((51,40,59,48),fill=(196,151,255))
    txt(d,(68,45),'DEV / IN MOTION',12,BR,'mono','lm')
    txt(d,(40,73),'Tahleesh',79,TEXT,'bold')
    txt(d,(43,164),'COMPUTER SCIENCE',16,BR,'mono')
    txt(d,(43,198),'Learning. Building. Evolving.',23,TEXT,'regular')
    line(d,[(43,244),(514,244)],(74,49,114))
    txt(d,(44,267),'PTUK   /   PALESTINE',12,MUT,'mono','lm')
    d.polygon([(927,263),(931,267),(927,271),(923,267)],outline=BR)
    name_mask=Image.new('L',(450,96),0)
    ImageDraw.Draw(name_mask).text((0,0),'Tahleesh',font=f('bold',79),fill=255)
    frames=[]; N=48
    for i in range(N):
        t=i/N*math.tau
        im=base.copy(); d=ImageDraw.Draw(im)
        # A continuous violet highlight travels over the actual name.
        center= -90 + (i/N)*630
        strength=np.exp(-((np.arange(450)-center)/54)**2)
        shade=np.array(TEXT)[None,:]*(1-strength[:,None])+np.array((191,126,255))[None,:]*strength[:,None]
        strip=np.repeat(shade.astype('uint8')[None,:,:],96,axis=0)
        im.paste(Image.fromarray(strip),(40,73),name_mask)
        # three orbital satellites with trails
        for j,(rx,ry,a,offset) in enumerate([(132,47,-.51,0),(115,56,.63,2.1),(107,45,1.62,4.1)]):
            u=t+offset
            for k in range(18,0,-1):
                p1=orbit(cx,cy,rx,ry,a,u-k*.07);p2=orbit(cx,cy,rx,ry,a,u-(k-1)*.07)
                line(d,[p1,p2],mix((83,45,137),(222,166,255),1-k/19),2)
            x,y=orbit(cx,cy,rx,ry,a,u)
            for r,c in [(9,(91,51,152)),(6,(144,88,220)),(3,(243,211,255))]:
                d.ellipse((x-r,y-r,x+r,y+r),fill=c)
        x=43+int((471-70)*(1-math.cos(t))/2)
        d.rounded_rectangle((x,242,x+70,246),radius=2,fill=(210,161,255))
        # A pulsing terminal cursor, in the title line
        cursor=mix((99,55,164),(225,179,255),.5+.5*math.sin(t*2))
        cx_cursor=43+int(d.textlength('COMPUTER SCIENCE',font=f('mono',16)))+10
        d.rounded_rectangle((cx_cursor,169,cx_cursor+8,184),radius=2,fill=cursor)
        frames.append(im)
    save_gif(frames,AS/'hero.gif',80); base.save(AS/'hero-static.png')
    return frames[9]
def sectionhead(d, name, sub=None):
    txt(d,(31,20),name,24,TEXT,'bold')
    if sub: txt(d,(929,33),sub,12,MUT,'mono','rm')
def projects():
    h=242;base=panel(W,h,.32,.4);d=ImageDraw.Draw(base)
    sectionhead(d,'Selected work','BUILD / ITERATE')
    cards=[('EyeCare AI','Graduation project','AI / Computer Vision','eye'),('StudyRank','Study & ranking bot','Discord / Python','rank'),('Khutay','Jerusalem guide','FastAPI / Hackathon','map')]
    xs=[25,333,641];cw=294
    for i,(name,desc,stack,kind) in enumerate(cards):
        x=xs[i]; y=66
        d.rounded_rectangle((x,y,x+cw,y+149),radius=13,fill=(22,13,43),outline=(77,52,128),width=1)
        # glyph window
        d.rounded_rectangle((x+15,y+15,x+62,y+62),radius=11,fill=(46,26,87),outline=(98,66,159))
        ox=x+38.5; oy=y+38.5
        if kind=='eye':
            d.arc((ox-15,oy-11,ox+15,oy+11),180,360,fill=BR,width=2); d.arc((ox-15,oy-11,ox+15,oy+11),0,180,fill=BR,width=2)
            d.ellipse((ox-5,oy-5,ox+5,oy+5),fill=(173,120,255));d.ellipse((ox-2,oy-2,ox+2,oy+2),fill=TEXT)
        elif kind=='rank':
            for k,bh in enumerate([11,17,26]):
                d.rounded_rectangle((ox-13+k*10,oy+12-bh,ox-7+k*10,oy+12),radius=2,fill=(140,94,228) if k<2 else BR)
        else:
            line(d,[(ox-14,oy+11),(ox-3,oy-4),(ox+5,oy+4),(ox+14,oy-12)],BR,2)
            for a,b in [(-14,11),(-3,-4),(5,4),(14,-12)]: d.ellipse((ox+a-3,oy+b-3,ox+a+3,oy+b+3),fill=TEXT)
        txt(d,(x+74,y+19),name,25,TEXT,'bold')
        txt(d,(x+16,y+78),desc,16,MUT,'body')
        txt(d,(x+16,y+113),stack,13,BR,'mono')
        line(d,[(x+16,y+137),(x+cw-16,y+137)],(61,40,106))
    frames=[];N=42
    for i in range(N):
        im=base.copy();d=ImageDraw.Draw(im)
        t=i/N*math.tau
        for j,x in enumerate(xs):
            p=(i/N+j*.31)%1
            # moving signal pulse, avoids text
            xx=x+16+int(p*(cw-72))
            d.rounded_rectangle((xx,201,xx+40,205),radius=2,fill=mix((109,70,178),(221,166,255),.5+.5*math.sin(t+j*1.2)))
            pulse=.5+.5*math.sin(t-2*j)
            d.ellipse((x+cw-24,83,x+cw-16,91),fill=mix((73,45,123),(210,161,255),pulse))
        frames.append(im)
    save_gif(frames,AS/'projects.gif',100); base.save(AS/'projects-static.png')
    return frames[10]
def skills():
    h=237;base=panel(W,h,.83,.65);d=ImageDraw.Draw(base)
    sectionhead(d,'Toolbox','TECHNOLOGIES I WORK WITH')
    groups=[
      ('LANGUAGES',['Java','Python','JavaScript','C++','Dart','PHP']),
      ('FRAMEWORKS / DATA',['Flutter','Node.js','Express','FastAPI','MySQL','MongoDB']),
    ]
    # skill tiles: 6 per row
    tiles=[]
    for row,(label,names) in enumerate(groups):
        y=66+82*row
        txt(d,(29,y),label,12,MUT,'mono')
        for j,n in enumerate(names):
            x=29+j*151; yy=y+22
            d.rounded_rectangle((x,yy,x+146,yy+47),radius=10,fill=(26,15,49),outline=(78,52,129))
            txt(d,(x+73,yy+23),n,17,TEXT,'strong','mm')
            tiles.append((x,yy))
    frames=[];N=48
    for i in range(N):
        im=base.copy();d=ImageDraw.Draw(im)
        for j,(x,y) in enumerate(tiles):
            # A wave of violet light travels across the tool tiles.
            p=(i/N*len(tiles)-j)%len(tiles)
            intensity=max(0,1-min(p,len(tiles)-p)/2.0)
            if intensity>0:
                c=mix((78,52,129),(211,161,255),intensity)
                d.rounded_rectangle((x,y,x+146,y+47),radius=10,outline=c,width=2)
                d.rounded_rectangle((x+10,y+42,x+10+int(126*intensity),y+43),radius=1,fill=c)
        frames.append(im)
    save_gif(frames,AS/'skills.gif',90); base.save(AS/'skills-static.png')
    return frames[4]
def contrib():
    h=149;base=panel(W,h,.8,.35);d=ImageDraw.Draw(base)
    txt(d,(32,24),'Contribution orbit',25,TEXT,'bold')
    txt(d,(32,64),'Awaiting first GitHub Actions sync.',19,MUT,'body')
    txt(d,(32,105),'REAL ACTIVITY / DAILY REFRESH',12,BR,'mono')
    # no fabricated activity grid. A distinct spinner.
    cx,cy=813,73
    d.ellipse((cx-46,cy-46,cx+46,cy+46),outline=(76,51,129),width=2)
    d.ellipse((cx-28,cy-28,cx+28,cy+28),outline=(59,40,105),width=1)
    txt(d,(cx,cy),'SYNC',13,BR,'mono','mm')
    frames=[]
    for i in range(24):
        im=base.copy();dd=ImageDraw.Draw(im)
        dd.arc((cx-46,cy-46,cx+46,cy+46),i*15,i*15+95,fill=(204,152,255),width=3)
        a=math.radians(i*15+95);x=cx+46*math.cos(a);y=cy+46*math.sin(a)
        dd.ellipse((x-4,y-4,x+4,y+4),fill=TEXT)
        frames.append(im)
    if not (AS/'contributions.gif').exists() or args.reset_contributions:
        save_gif(frames,AS/'contributions.gif',90)
    return frames[7]
if __name__ == '__main__':
    parser=argparse.ArgumentParser(description='Rebuild Tahleesh animated profile artwork.')
    parser.add_argument('--reset-contributions', action='store_true', help='Replace the contribution GIF with the awaiting-sync placeholder.')
    parser.add_argument('--preview', type=Path, help='Write a static artwork preview to a chosen path.')
    args=parser.parse_args()
    hero_im=hero(); projects_im=projects(); skills_im=skills(); cont_im=contrib()
    if args.preview:
        preview=Image.new('RGB',(1000,1088),(13,11,20));pd=ImageDraw.Draw(preview)
        txt(pd,(20,20),'Tahleesh  /  Profile preview',20,TEXT,'bold')
        y=58
        # Contribution thumbnail shows the startup placeholder, not live data.
        for im in [hero_im,projects_im,skills_im,cont_im]:
            preview.paste(im,(20,y));y+=im.height+18
        txt(pd,(22,1056),'Static artwork preview · contribution panel shown before first sync',13,MUT,'mono')
        preview.save(args.preview)
