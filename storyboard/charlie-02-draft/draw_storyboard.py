from PIL import Image, ImageDraw, ImageFont
import math
S=2; PW,PH=640*S,360*S; CAP=120*S; M=30*S
INK=(60,60,70); PAPER=(250,247,240)
YEL=(240,200,40); ORA=(225,120,40); CYA=(40,170,200); NAVY=(40,50,90); RED=(200,50,50); LIL=(170,140,200); GRN=(130,150,130)
F=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",22*S)
f=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",17*S)
fs=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Oblique.ttf",16*S)
W=3*S
def L(d,pts,c=INK,w=W): d.line([(x*S,y*S) for x,y in pts],fill=c,width=w,joint="curve")
def E(d,x0,y0,x1,y1,fill=None,c=INK,w=W): d.ellipse([x0*S,y0*S,x1*S,y1*S],fill=fill,outline=c,width=w)
def R(d,x0,y0,x1,y1,fill=None,c=INK,w=W,r=4): d.rounded_rectangle([x0*S,y0*S,x1*S,y1*S],radius=r*S,fill=fill,outline=c,width=w)
def T(d,x,y,t,font=fs,c=INK): d.text((x*S,y*S),t,fill=c,font=font)
def bubble(d,x,y,t):
    w=d.textlength(t,font=fs)/S+16; R(d,x,y,x+w,y+26,fill=(255,255,255),r=10); T(d,x+8,y+4,t)
def charlie(d,x,y,s=1,col=(245,240,230),scarf=True,light=ORA):
    k=lambda v:v*s
    E(d,x-k(14),y-k(30),x+k(14),y+k(2),fill=col)            # body
    R(d,x-k(16),y-k(58),x+k(16),y-k(32),fill=col,r=8)        # head
    R(d,x-k(12),y-k(54),x+k(12),y-k(36),fill=(30,40,50),r=5)
    E(d,x-k(7),y-k(49),x-k(3),y-k(42),fill=CYA,c=CYA); E(d,x+k(3),y-k(49),x+k(7),y-k(42),fill=CYA,c=CYA)
    E(d,x-k(3),y-k(20),x+k(3),y-k(14),fill=light,c=light)
    L(d,[(x-k(8),y),(x-k(9),y+k(14))]); L(d,[(x+k(8),y),(x+k(9),y+k(14))])
    if scarf: L(d,[(x-k(12),y-k(30)),(x+k(12),y-k(30)),(x+k(10),y-k(20))],ORA,W*2)
def person(d,x,y,h=120,coat=(235,235,225),hair=(230,230,230),head=None,extra=None):
    hh=h*0.16
    E(d,x-hh/2,y-h,x+hh/2,y-h+hh,fill=(245,215,190))
    if hair: d.chord([(x-hh/2)*S,(y-h-3)*S,(x+hh/2)*S,(y-h+hh*0.6)*S],180,360,fill=hair,outline=INK,width=W)
    R(d,x-h*0.13,y-h+hh,x+h*0.13,y-h*0.42,fill=coat,r=6)
    L(d,[(x-h*0.07,y-h*0.42),(x-h*0.08,y)]); L(d,[(x+h*0.07,y-h*0.42),(x+h*0.08,y)])
    L(d,[(x-h*0.13,y-h*0.78),(x-h*0.2,y-h*0.5)]); L(d,[(x+h*0.13,y-h*0.78),(x+h*0.2,y-h*0.5)])
    if extra: extra(d,x,y,h)
def hunter(d,x,y,h=150):
    R(d,x-h*0.1,y-h*0.98,x+h*0.1,y-h*0.84,fill=(240,235,220),r=5)
    d.polygon([((x-h*0.13)*S,(y-h)*S),((x+h*0.13)*S,(y-h)*S),((x+h*0.09)*S,(y-h*1.08)*S),((x-h*0.09)*S,(y-h*1.08)*S)],fill=(240,235,220),outline=INK)
    L(d,[(x-h*0.13,y-h),(x+h*0.13,y-h)],NAVY,W*2)
    E(d,x-h*0.05,y-h*0.93,x-h*0.02,y-h*0.9,fill=(255,255,255)); E(d,x+h*0.02,y-h*0.93,x+h*0.05,y-h*0.9,fill=(255,255,255))
    R(d,x-h*0.12,y-h*0.82,x+h*0.12,y-h*0.45,fill=NAVY,r=5)
    L(d,[(x-h*0.06,y-h*0.45),(x-h*0.07,y)],NAVY,W*2); L(d,[(x+h*0.06,y-h*0.45),(x+h*0.07,y)],NAVY,W*2)
    L(d,[(x-h*0.12,y-h*0.8),(x-h*0.16,y-h*0.48)]); L(d,[(x+h*0.12,y-h*0.8),(x+h*0.16,y-h*0.48)])
    R(d,x+h*0.14,y-h*0.56,x+h*0.22,y-h*0.44,fill=CYA,r=2)
def oldrobot(d,x,y,s=1):
    d.chord([(x-60*s)*S,(y-60*s)*S,(x+60*s)*S,(y+10*s)*S],180,360,fill=(140,160,175),outline=INK,width=W)
    for dx in (-40,-15,15,40): L(d,[(x+dx*s,y-25*s),(x+dx*s,y-5*s)])
    E(d,x-85*s,y-38*s,x-55*s,y-12*s,fill=(150,150,150))
    E(d,x-80*s,y-30*s,x-72*s,y-22*s,fill=(255,250,220)); E(d,x-68*s,y-30*s,x-60*s,y-22*s,fill=(255,250,220))
def frame(num,title,cap,shot,fn):
    im=Image.new("RGB",(PW,PH+CAP),PAPER); d=ImageDraw.Draw(im)
    fn(d); d.rectangle([0,0,PW-1,PH-1],outline=INK,width=W)
    d.text((12*S,PH+8*S),f"{num}  {title}",fill=INK,font=F)
    d.text((12*S,PH+42*S),cap,fill=INK,font=f)
    d.text((12*S,PH+72*S),"Camera: "+shot,fill=(110,110,120),font=fs)
    return im
G=300  # ground line
def ground(d,y=G): L(d,[(0,y),(640,y)],(150,150,150))
P=[]
def f0(d):
    ground(d); person(d,230,262,120,coat=(240,235,220)); R(d,140,250,330,G,fill=(210,205,195)); L(d,[(222,262),(205,275),(205,G)]); L(d,[(238,262),(255,275),(255,G)]); charlie(d,390,G,1.2)
    L(d,[(470,G),(640,220)],(160,160,160)); L(d,[(560,G),(640,250)],(160,160,160)); bubble(d,380,60,"You can go on without me.")
P.append(("00","Charlie goes on alone","Weiss sits on a low wall and rubs his knee. Charlie stands beside him.","wide two-shot, then hold as the gap between them grows",f0))
def f1(d):
    for i in range(6): L(d,[(0,250+i*8),(160,245+i*8),(320,252+i*8),(480,246+i*8),(640,251+i*8)],CYA,2*S)
    ground(d,240); charlie(d,300,240,1.1,scarf=True)
    for bx in (40,110,520,590): R(d,bx,60,bx+50,240,fill=(220,215,230))
P.append(("01","Wandering","Charlie follows a canal at night, in no hurry. Neon in the water.","slow sideways drift, Charlie walks left to right",f1))
def f2(d):
    ground(d); R(d,80,40,300,220,fill=(225,235,240)); T(d,100,60,"ASSET  42,000,000",F); 
    for i in range(5): L(d,[(100,110+i*20),(280,110+i*20)],(160,170,180),2*S)
    hunter(d,470,G,190); 
    for a in range(-60,61,30): L(d,[(470,95),(470+70*math.sin(math.radians(a)),95-50*math.cos(math.radians(a)))],YEL,2*S)
P.append(("02","The institute wants him back","The ledger shows Charlie as a missing asset. The hunter switches on.","cut from ledger to the hunter, low and symmetrical",f2))
def f3(d):
    ground(d,280); charlie(d,320,280,1.6,light=(255,170,40)); bubble(d,240,40,"I don't want to go back.")
    for a in range(0,360,45): L(d,[(320+18*math.cos(math.radians(a)),241+18*math.sin(math.radians(a))),(320+30*math.cos(math.radians(a)),241+30*math.sin(math.radians(a)))],ORA,2*S)
P.append(("03","The first wish","Charlie stops in mid-step. His chest light grows brighter.","static medium shot, long hold on the stillness",f3))
def f4(d):
    ground(d); R(d,330,170,440,G,fill=(180,190,200),r=12); charlie(d,470,G,1.0)
    person(d,230,G,85,coat=YEL,hair=(20,20,20)); L(d,[(215,G),(245,G)],RED,W*3)
    hunter(d,580,G,170); bubble(d,90,110,"Get behind the water tank.")
P.append(("04","The child","The girl points. Charlie hides behind the tank. The hunter walks past.","child's eye height, hunter crosses the frame",f4))
def f5(d):
    ground(d)
    for i in range(5): R(d,60+i*80,190,110+i*80,G,fill=(190,190,180))
    charlie(d,500,G,1.0); person(d,580,G,140,coat=(150,170,150),hair=(60,60,60)); hunter(d,60,G-5,150) if False else None
    L(d,[(0,G-120),(40,G-120)]); T(d,20,40,"Bay 9")
P.append(("05","The working man","Charlie is the last machine in the line. The man watches.","slow pan along the line, stop on Charlie and the man",f5))
def f6(d):
    ground(d); R(d,200,60,380,G,fill=(255,235,190)); hunter(d,120,G,170)
    person(d,280,G,100,coat=LIL,hair=(240,240,240)); charlie(d,340,G,0.9); R(d,315,200,370,235,fill=(255,255,255))
    bubble(d,390,80,"He still can't fold a sheet.")
P.append(("06","The old woman","At her door she faces the hunter. Behind her, Charlie holds a sheet.","doorway framing, warm light inside, cold outside",f6))
def f7(d):
    ground(d); R(d,120,90,520,110,fill=(200,200,210)); L(d,[(140,110),(140,G)]); L(d,[(500,110),(500,G)])
    charlie(d,250,G,1.0,light=(120,120,120)); oldrobot(d,430,G,1.0)
    L(d,[(350,G-20),(310,G-10),(255,G-37)],(30,30,30),W)
P.append(("07","The old robot","3 a.m. in a tram shelter. The old robot plugs its cable into Charlie.","almost no movement, very quiet",f7))
def f8(d):
    L(d,[(0,250),(640,250)]); L(d,[(0,265),(640,265)])
    for x in range(20,640,40): L(d,[(x,250),(x,230)],(150,150,150))
    charlie(d,250,250,1.3); hunter(d,420,250,180); bubble(d,180,40,"Do you like it?")
    for bx in (560,600): R(d,bx,60,bx+30,230,fill=(220,220,235))
P.append(("08","The bridge","Charlie and the hunter face each other. The institute stands far away.","wide and still, long hold on the hunter's silence",f8))
def f9(d):
    ground(d); R(d,40,150,200,G,fill=(220,225,230)); person(d,330,G,170,coat=(240,235,220)); charlie(d,450,G,1.2)
    bubble(d,240,40,"A copy.")
P.append(("09","The four answers","In the old lab Weiss answers the four questions, and stops mid-sentence.","slow push in on Weiss as the idea reaches him",f9))
def f10(d):
    ground(d); R(d,300,200,620,240,fill=(80,80,90)); person(d,460,200,90,coat=(70,70,80),hair=(170,170,170))
    person(d,170,G,150,coat=(240,235,220)); charlie(d,90,G,1.0,col=(170,170,170),scarf=False,light=(170,220,255))
    bubble(d,330,60,"You are free to do as you please.")
P.append(("10","The replica","Committee approves. The grey replica stands still in the lab.","symmetrical committee shot, echo of the first film",f10))
def f11(d):
    ground(d); L(d,[(240,G),(330,150)],(160,160,160)); L(d,[(400,G),(340,150)],(160,160,160))
    charlie(d,330,200,0.6); person(d,140,G,140,coat=(240,235,220))
    R(d,470,60,620,190,fill=(40,45,70)); charlie(d,545,180,0.9,col=(170,170,170),scarf=False,light=(170,220,255))
P.append(("11","Charlie sets off","Charlie walks away. Weiss stops at the corner.","pull back; end on the replica behind a window",f11))
frames=[frame(*p) for p in P]
for i,im in enumerate(frames): im.resize((640,480)).save(f"/home/claude/sb/frame_{i:02d}.png")
# contact sheet 3 x 4
cols=3; gap=20; fw,fh=640,480
sheet=Image.new("RGB",(cols*fw+(cols+1)*gap, 4*fh+5*gap+70),(235,232,225))
dd=ImageDraw.Draw(sheet); dd.text((gap,18),"Charlie 02  -  draft storyboard (rough sketches, not final art)",fill=INK,font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",30))
for i,im in enumerate(frames):
    r,c=divmod(i,cols); sheet.paste(im.resize((fw,fh)),(gap+c*(fw+gap),70+gap+r*(fh+gap)))
sheet.save("/home/claude/sb/Charlie 02 draft storyboard.png")
print(sheet.size)
