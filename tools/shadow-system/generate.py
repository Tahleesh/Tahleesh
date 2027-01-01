from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import math,random, numpy as np
ROOT=Path(__file__).resolve().parents[2]
HERE=Path(__file__).resolve().parent
AS=ROOT/'assets';AS.mkdir(exist_ok=True)
W=1080
V=(186,112,255); WHITE=(247,240,255); MUTE=(184,163,215); DEEP=(10,6,24)
fonts={}
fs={
    'display':('barlow-condensed','BarlowCondensed_700Bold.ttf'),
    'bold':('space-grotesk','SpaceGrotesk_700Bold.ttf'),
    'regular':('space-grotesk','SpaceGrotesk_400Regular.ttf'),
    'mono':('dm-mono','DMMono_400Regular.ttf'),
    'body':('manrope','Manrope_400Regular.ttf'),
    'strong':('manrope','Manrope_700Bold.ttf')
}
def font(k,n):
    if (k,n) not in fonts: fonts[k,n]=ImageFont.truetype(str(HERE/'fonts'/fs[k][0]/fs[k][1]),n)
    return fonts[k,n]
def text(d,xy,s,n=18,c=WHITE,k='regular',anchor=None):
    d.text(xy,s,font=font(k,n),fill=c,anchor=anchor)
def line(d,points,fill,width=1): d.line(points,fill=fill,width=width)
def lerp(a,b,p):return tuple(int(x+(y-x)*p) for x,y in zip(a,b))
def polybox(d,x,y,w,h,cut,fill,outline,width=1):
    pts=[(x+cut,y),(x+w-cut,y),(x+w,y+cut),(x+w,y+h-cut),(x+w-cut,y+h),(x+cut,y+h),(x,y+h-cut),(x,y+cut)]
    d.polygon(pts,fill=fill);d.line(pts+[pts[0]],outline,width=width)
def diamond(d,x,y,r,col,width=1):
    d.line([(x,y-r),(x+r,y),(x,y+r),(x-r,y),(x,y-r)],fill=col,width=width)
def gradient(w,h):
    Y,X=np.mgrid[:h,:w];t=np.exp(-((X-w*.52)/(w*.48))**2-((Y-h*.40)/(h*.75))**2)
    arr=np.zeros((h,w,3),np.uint8)
    for i,(a,b) in enumerate(zip(DEEP,(31,13,72))):arr[:,:,i]=a+(b-a)*t
    return Image.fromarray(arr,'RGB')
def system_border(d,w,h):
    line(d,[(21,2),(w-21,2),(w-2,21),(w-2,h-21),(w-21,h-2),(21,h-2),(2,h-21),(2,21),(21,2)],(118,69,187),2)
    for x,y,sx,sy in [(12,12,1,1),(w-13,12,-1,1),(12,h-13,1,-1),(w-13,h-13,-1,-1)]:
        line(d,[(x,y+sy*28),(x,y+sy*8),(x+sx*8,y),(x+sx*28,y)],(226,163,255),2)
def sparkle(d,x,y,r,col):
    d.line([(x-r,y),(x+r,y)],col,width=1)
    d.line([(x,y-r),(x,y+r)],col,width=1)
def save(frames,p,dt,static=True):
    # Quantize to one palette; stable colors and visually continuous GIF playback.
    sm=Image.new('RGB',(frames[0].width,frames[0].height*4))
    for j,i in enumerate([0,len(frames)//4,len(frames)//2,len(frames)*3//4]): sm.paste(frames[i],(0,j*frames[0].height))
    pal=sm.quantize(colors=256,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE)
    fs=[im.quantize(palette=pal,dither=Image.Dither.NONE) for im in frames]
    fs[0].save(p,save_all=True,append_images=fs[1:],duration=dt,loop=0,disposal=1,optimize=True)
    if static:frames[len(frames)//5].save(p.with_name(p.stem+'-static.png'))
    print(p.name, len(frames), p.stat().st_size)

def hero():
    H=360
    base=Image.open(HERE/'shadow-art.png').convert('RGB').resize((W,H),Image.Resampling.LANCZOS)
    d=ImageDraw.Draw(base)
    system_border(d,W,H)
    # Header annotation and small ornamental diamond.
    polybox(d,31,26,222,34,7,(24,10,51),(154,93,230),1)
    diamond(d,48,43,6,(226,180,255),2)
    text(d,(66,43),'SHADOW SYSTEM',15,(231,190,255),'mono','lm')
    text(d,(36,83),'TAHLEESH',102,WHITE,'display')
    # Frame text is permanently legible even if the visitor disables animation.
    text(d,(40,194),'COMPUTER SCIENCE',17,(211,183,255),'mono')
    text(d,(39,234),'Arise. Build. Evolve.',27,WHITE,'bold')
    line(d,[(40,294),(468,294)],(92,49,157),2)
    text(d,(40,317),'PTUK  /  PALESTINE',14,(204,173,240),'mono')
    text(d,(1035,324),'◆',24,(234,187,255),'bold','mm') if False else diamond(d,1031,324,11,(225,175,255))
    # Title mask for a focused, subtle sweeping violet light.
    mask=Image.new('L',(530,118),0); md=ImageDraw.Draw(mask)
    md.text((0,0),'TAHLEESH',font=font('display',102),fill=255)
    # deterministic particles in the shadow aura (no overlap with text)
    rng=random.Random(116)
    stars=[(rng.uniform(525,1050),rng.uniform(26,340),rng.uniform(13,32),rng.uniform(0,6.283),rng.randint(1,3)) for _ in range(29)]
    N=48;frames=[]
    for i in range(N):
        t=i/N;rad=t*math.tau
        im=base.copy()
        # Smooth sweep through the title.
        center=-100+t*700
        s=np.exp(-((np.arange(530)-center)/48)**2)
        s=np.minimum(s*.97,1)
        shade=np.array(WHITE)[None,:]*(1-s[:,None])+np.array((189,104,255))[None,:]*s[:,None]
        strip=np.repeat(shade.astype('uint8')[None,:,:],118,axis=0)
        im.paste(Image.fromarray(strip),(36,83),mask)
        dd=ImageDraw.Draw(im)
        # Progress pulse, cosmetic only.
        x=40+int(355*(.5-.5*math.cos(rad)))
        dd.rounded_rectangle((x,291,x+73,297),radius=3,fill=(216,143,255))
        for j,(sx,sy,amp,ph,r) in enumerate(stars):
            x=sx+amp*math.sin(rad+ph)
            y=sy+amp*.7*math.cos(rad+ph)
            a=.5+.5*math.sin(rad*2+ph)
            if a<.32:continue
            col=lerp((99,43,172),(243,201,255),a)
            if r==1:dd.ellipse((x-1,y-1,x+1,y+1),fill=col)
            else:
                # bright elongated ember with subtle purple halo
                dd.ellipse((x-r-1,y-r-1,x+r+1,y+r+1),fill=lerp((78,34,133),(160,73,245),a*.7))
                sparkle(dd,x,y,r+1,col)
        # Decorative electric charge on the border
        yy=25+int(275*(.5-.5*math.cos(rad+.6)))
        line(dd,[(1077,yy),(1077,min(yy+38,335))],(228,172,255),2)
        frames.append(im)
    save(frames,AS/'shadow-banner.gif',84)
    return frames[10]

def quest():
    H=143;base=gradient(W,H);d=ImageDraw.Draw(base);system_border(d,W,H)
    # Arcane insignia
    for r,c in [(49,(79,43,137)),(41,(128,73,205)),(30,(176,110,255))]:
        diamond(d,78,70,r,c,1)
    line(d,[(78,40),(91,70),(78,100),(65,70),(78,40)],(235,181,255),2)
    line(d,[(78,49),(83,70),(78,91),(73,70),(78,49)],(184,112,255),2)
    text(d,(147,25),'SYSTEM NOTIFICATION',14,(213,160,255),'mono')
    text(d,(147,48),'A new quest has appeared.',31,WHITE,'bold')
    text(d,(148,98),'Learn something new. Build something useful. Keep leveling up.',18,MUTE,'body')
    # Small anime-inspired rune, not a game score.
    d.line([(885,24),(885,119)],fill=(72,35,128),width=1)
    text(d,(970,51),'ARISE',30,(218,155,255),'display','mm')
    text(d,(970,89),'LEVEL UP',13,MUTE,'mono','mm')
    frames=[];N=36
    for i in range(N):
        im=base.copy();dd=ImageDraw.Draw(im);a=i/N*math.tau
        for j in range(4):
            q=a+j*math.pi/2
            x=78+50*math.cos(q);y=70+50*math.sin(q)
            dd.ellipse((x-3,y-3,x+3,y+3),fill=(234,190,255))
        glow=.5+.5*math.sin(a)
        col=lerp((116,62,194),(244,196,255),glow)
        text(dd,(970,51),'ARISE',30,col,'display','mm')
        frames.append(im)
    save(frames,AS/'shadow-quest.gif',100)
    return frames[10]
# Compact monograms for technologies. The color accent differentiates the tiles,
# and the full label is always visible. These are decorative, not proficiency scores.
GROUPS=[
 ('LANGUAGES', [('Java','JV',(246,151,77)),('Python','PY',(120,178,255)),('JavaScript','JS',(247,222,102)),('C++','C++',(117,181,255)),('Dart','DA',(84,212,247)),('PHP','PHP',(187,164,255))]),
 ('FRAMEWORKS & RUNTIMES',[('Flutter','FL',(96,218,255)),('Node.js','N',(125,221,131)),('Express','EX',(236,237,246)),('FastAPI','FA',(81,224,203)),('Bootstrap','B',(203,146,255)),('jQuery','JQ',(121,189,249))]),
 ('DATA & DEVELOPER TOOLS',[('MySQL','SQL',(255,192,118)),('MongoDB','M',(137,228,135)),('Git','GIT',(255,147,109)),('GitHub','GH',(233,230,254)),('Docker','DK',(101,191,255)),('VS Code','VS',(122,196,255))])
]
def skills():
    H=466;base=gradient(W,H);d=ImageDraw.Draw(base);system_border(d,W,H)
    text(d,(32,28),'SKILL TREE',33,WHITE,'display')
    text(d,(1044,45),'TECHNOLOGIES I USE & EXPLORE',14,(210,168,255),'mono','rm')
    line(d,[(32,76),(1047,76)],(96,47,156),1)
    # Three rows of six tiles: room for technology name and compact color glyph.
    tiles=[]
    for ri,(label,items) in enumerate(GROUPS):
        y=90+ri*120
        text(d,(34,y),label,15,(220,177,255),'mono')
        for j,(name,ab,col) in enumerate(items):
            x=33+j*170;yy=y+26;cw=163;ch=77
            fill=(19,10,40);out=(84,44,145)
            polybox(d,x,yy,cw,ch,8,fill,out)
            # skill crystal + technology initial on the top row
            cx=x+cw/2;cy=yy+23
            diamond(d,cx,cy,19,lerp((78,38,135),col,.5),1)
            d.polygon([(cx,cy-13),(cx+13,cy),(cx,cy+13),(cx-13,cy)],fill=lerp((24,12,50),col,.12))
            text(d,(cx,cy),ab,14 if len(ab)>2 else 18,col,'bold','mm')
            text(d,(cx,yy+57),name,17,WHITE,'strong','mm')
            # segmented line, not a proficiency meter
            line(d,[(x+9,yy+68),(x+25,yy+68)],lerp((91,55,163),col,.6),1)
            line(d,[(x+cw-25,yy+68),(x+cw-9,yy+68)],lerp((91,55,163),col,.6),1)
            tiles.append((x,yy,cw,ch,cx,cy,col,ri,j))
    N=48;frames=[]
    for i in range(N):
        im=base.copy();dd=ImageDraw.Draw(im)
        t=i/N
        for x,y,cw,ch,cx,cy,col,ri,j in tiles:
            # A ripple progresses across each row, slightly offset across the three groups.
            pos=(t*6-j+ri*.67)%6
            strength=max(0,1-min(pos,6-pos)/1.25)
            if strength>.02:
                hue=lerp((84,44,145),(214,150,255),strength)
                pts=[(x+8,y),(x+cw-8,y),(x+cw,y+8),(x+cw,y+ch-8),(x+cw-8,y+ch),(x+8,y+ch),(x,y+ch-8),(x,y+8)]
                dd.line(pts+[pts[0]],hue,width=2)
                diamond(dd,cx,cy,19,lerp((104,61,175),col,strength),2)
                k=int(strength*65)
                line(dd,[(x+cw//2-k,y+ch-2),(x+cw//2+k,y+ch-2)],hue,2)
        frames.append(im)
    save(frames,AS/'shadow-skills.gif',90)
    return frames[10]
if __name__=='__main__':
    hi=hero();qi=quest();si=skills()
    # Preview uses the actual artwork, with no invented contribution calendar.
    h=hi.height+qi.height+si.height+128
    page=Image.new('RGB',(1120,h),(13,12,19));d=ImageDraw.Draw(page)
    text(d,(20,15),'TAHLEESH  /  SHADOW SYSTEM',20,WHITE,'bold')
    y=54
    for im in [hi,qi,si]:
        page.paste(im,(20,y));y+=im.height+17
    text(d,(25,y+2),'Existing contribution snake remains below this section.',15,MUTE,'mono')
    page.save(ROOT.parent/'Tahleesh_Shadow_Preview.png')
