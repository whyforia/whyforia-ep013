"""Whyforia ep. 013 (OFF DUTY): every shot. House rules: hands rest unless the scene needs them, objects are held, every screen
shows something, nothing floats, heads never cut, characters breathe and blink, every cut is a new drawing, no shot over 5 s.
Two pictures carry the film: their language is drawn as little coral signs, and the word he doesn't pass on is a dark stone."""
import math, random
import people08 as P8, kit02 as K2
from clinic import *
from clinic import P, K, D, TAU, hx, line, circle, ellipse, outline
from scenes_ep008 import _STAMPS
SHOTS={}
def shot(lid,part=0):
    def deco(fn):
        def run(ctx,t,d):
            del _STAMPS[:]; untilt(); z=1+(0 if lid=='end' else .022*clamp(t/max(.1,d))); ctx.save(); ctx.translate(960,540); ctx.scale(z,z); ctx.translate(-960,-540); fn(ctx,t,d); ctx.restore()
            for a in _STAMPS: chapter(ctx,*a)
            del _STAMPS[:]; untilt()
        SHOTS[(lid,part)]=run; return fn
    return deco
def G(c,a,b): grad(c,hexc(a),hexc(b),0,H)
def Tt(c,s,x,y,z,col=WHITE,al="center"): T(c,s,x,y,z,col,al=al,**BN)
def boy(c,t,mood,look=(0,0),talk=False,a="FFE3A8",b="F2B45A",x=960,key="niko",s=1.55,y=1440,**kw): G(c,a,b); person(c,key,x,y,s,mood=mood,look=look,t=t,talk=talk,**kw)
def mother(c,t,mood,look=(0,0),talk=False,a="F6C9B8",b="D98A78",x=960,key="mumc",s=1.24,y=1420,**kw): G(c,a,b); person(c,key,x,y,s,mood=mood,look=look,t=t,talk=talk,**kw)
def doctor(c,t,mood,look=(0,0),talk=False,x=960,a="CFE3DC",b="8FB5AA"): G(c,a,b); person(c,"doc",x,1500,1.2,mood=mood,look=look,t=t,talk=talk)
def three(c,t,l,m,r,a="CFE3DC",b="A9CBBF",lk=((.5,.2),(0,0),(-.5,.2)),md=("flat","flat","smile"),s=.86,y=1190,talk=None,xs=(420,960,1500)):
    G(c,a,b); [person(c,k,x,y,s,mood=mm,look=q,t=t+i,talk=talk==i) for i,(k,x,mm,q) in enumerate(zip((l,m,r),xs,md,lk))]
def st(z=.6): return lambda c,x,y: stone(c,x,y-18*z,z)
# ------------------------------------------------------------------------------------------------ a
@shot("a0",0)
def _(c,t,d): consult(c,t,"worried","flat","smile",who="d" if t>.6 else None)
@shot("a0",1)
def _(c,t,d): doctor(c,t,"worried",(.3,.45),talk=True); 
@shot("a1")
def _(c,t,d): u=e(t,.2,d*.55); clinic(c,t,box=0,clk=0,chart=0); person(c,"doc",380,1130,.88,mood="talk",look=(.6,.1),t=t,talk=True); person(c,"niko",960,1060,.80,mood="flat",look=(-.4,-.3),t=t); person(c,"mumc",1540,1130,.88,mood="smile",look=(-.3,.1),t=t); [circle(c,520+i*68,170-90*math.sin(math.pi*i/13),13,CORAL) for i in range(int(14*u))]
@shot("a2")
def _(c,t,d): G(c,"F6C9B8","D98A78"); person(c,"mumc",560,1400,1.10,mood="smile",look=(.4,.1),t=t); person(c,"niko",1340,1360,1.22,mood="flat",look=(-.4,-.3),t=t); grey(c,560,100,430,130,t,n=3); ours(c,1340,190,430,150,t,seed=4)
@shot("a3",0)
def _(c,t,d): G(c,"1E2E4A","0F1A30"); xray(c,960,540,1.75,t,shadow=e(t,.6,1.4))
@shot("a3",1)
def _(c,t,d): consult(c,t,"worried","worried","smile",dl=(.5,.2),nl=(-.5,-.3),ml=(-.4,.2),who="d")
@shot("a4")
def _(c,t,d): mother(c,t,"smile",(-.35,.25),a="CFE3DC",b="A9CBBF")
@shot("a5")
def _(c,t,d): clinic(c,t,box=0,chart=0,clk=0); seat(c,700,900,1.1); seated(c,"niko",700,884,1.05,mood="worried",look=(.5,-.2),t=t); seat(c,1300,890,1.2); seated(c,"mumc",1300,874,1.0,mood="smile",look=(-.5,.2),t=t,talk=t<d*.7); ours(c,1010,150,470,150,t,tail=1,seed=7)
@shot("a6")
def _(c,t,d): boy(c,t,"worried",(.05,-.05),a="3A4468",b="1A2140"); n=3-int(3*clamp(t/d)*.999); Tt(c,str(n),1560,700,460,SUN); Tt(c,str(n),340,700,460,SUN) if 0 else None
# ------------------------------------------------------------------------------------------------ b
@shot("b0",0)
def _(c,t,d): busstop(c,t); person(c,"mumc",900,960,.66,mood="flat",look=(.3,-.1),t=t); person(c,"niko6",1130,960,.66,mood="oh",look=(.1,-.4),t=t); suitcase(c,700,960,.60,hexc("8FA84A")); suitcase(c,1310,960,.46,hexc("3E7C74")); chap(t,d,1,"THE VOICE OF THE HOUSE",CORAL)
@shot("b0",1)
def _(c,t,d): flat(c,t,True); suitcase(c,420,960,.72,hexc("8FA84A")); suitcase(c,640,960,.54,hexc("3E7C74")); person(c,"mumc",1050,980,.80,mood="smile",look=(-.2,.1),t=t); person(c,"niko6",1420,980,.80,mood="flat",look=(-.3,-.2),t=t)
@shot("b1",0)
def _(c,t,d):
    G(c,"3A4468","1A2140"); rrect(c,560,130,1000,640,34); fillstroke(c,hexc("6A4E3A"),14); c.save(); rrect(c,610,176,760,548,26); c.clip(); G(c,"8FD3FF","E8F7FF"); circle(c,990+170*math.sin(t*3),470-70*abs(math.sin(t*6)),96,hexc("FF9F7A"),INK,11); [circle(c,990+170*math.sin(t*3)+q*34,450-70*abs(math.sin(t*6)),13,INK) for q in(-1,1)]; c.rectangle(600,600,800,140); rgba(c,hexc("7CBF6A")); c.fill(); c.restore(); rrect(c,610,176,760,548,26); outline(c,10); c.stroke(); [circle(c,1465,260+i*110,32,hexc("E9DCC0"),INK,8) for i in range(2)]
    glowc(c,960,520,800,hexc("8FD3FF"),.22); c.rectangle(500,770,1120,50); fillstroke(c,hexc("8A5A3A"),10); c.rectangle(560,820,1000,300); fillstroke(c,hexc("7A4E34"),10); say(c,330,300,"HELLO!",110,h=160,tail=1)
@shot("b1",1)
def _(c,t,d): classroom(c,t,"A   B   C"); person(c,"niko6",960,1010,.92,mood="sad",look=(0,.2),t=t); person(c,"kidb",430,1010,.80,mood="grin",look=(.4,.1),t=t); person(c,"kidc",1490,1010,.80,mood="grin",look=(-.4,.1),t=t); say(c,430,190,"HA HA",90); say(c,1490,190,"HA HA",90)
@shot("b2",0)
def _(c,t,d):
    G(c,"1A2140","2E3A66"); skyline(c,t,700,seed=5,col=hexc("0E1430"),lit=.15); c.rectangle(0,700,W,400); fillstroke(c,hexc("3A4468"),10); [ (rrect(c,120+i*600,640,460,60,8),fillstroke(c,hexc("6B7690"),9),rrect(c,260+i*600,470,190,140,8),fillstroke(c,hexc("22263A"),9),line(c,355+i*600,610,355+i*600,644,INK,16)) for i in range(3)]
    x=1000+30*math.sin(t*2); person(c,"mumw",x,1100,.86,mood="flat",look=(.2,.3),t=t,arms=(True,False)); y=topy("mumw",1100,.86)+230*.86; line(c,x+150,y-150,x+290,1040,INK,20); line(c,x+150,y-150,x+290,1040,hexc("C08A5A"),10); rrect(c,x+210,1026,170,34,8); fillstroke(c,CORAL,9); P8.arm(c,x+98,topy("mumw",1100,.86)+30,x+186,y-34,hexc("4F8F8A"),40,1,SKIN["mumw"],hand=False,elbow=(x+176,y-120),ol=6); circle(c,x+186,y-34,25,SKIN["mumw"],INK,6)
@shot("b2",1)
def _(c,t,d): flat(c,t,False); person(c,"mumw",620,980,.84,mood="flat",look=(.4,.1),t=t); person(c,"niko6",1010,980,.84,mood="talk",look=(-.4,-.3),t=t,talk=True); say(c,1330,330,"FRIDGE. SPOON. THURSDAY.",74,h=130,tail=-1)
@shot("b3",0)
def _(c,t,d): G(c,"F2B632","E88A3A"); rrect(c,470,190,980,640,24); fillstroke(c,WHITE,14); rrect(c,470,190,980,130,24); fillstroke(c,NAV_,12); Tt(c,"STAFF",960,286,104,SUN); c.save(); rrect(c,540,370,330,390,10); c.clip(); c.rectangle(540,370,330,390); rgba(c,hexc("CFE3DC")); c.fill(); person(c,"niko",705,1120,.86,mood="smile",look=(0,0),t=t); c.restore(); rrect(c,540,370,330,390,10); outline(c,10); c.stroke(); Tt(c,"NIKO, 7",930,480,110,NAV_,"left"); Tt(c,"VOICE",930,610,110,CORAL,"left"); Tt(c,"PAY: BISCUITS",930,720,76,hexc("6B7690"),"left")
@shot("b3",1)
def _(c,t,d): flat(c,t,False); person(c,"mumw",500,990,.86,mood="smile",look=(.4,.2),t=t); person(c,"niko",860,990,.86,mood="grin",look=(.1,-.1),t=t); [envelope(c,1330+i*36,(560-i*78)+0,.62,(-.12,.08,-.05)[i],True,("GAS","BANK","RENT")[i]) for i in range(3)]; rrect(c,1130,640,600,40,8); fillstroke(c,WOOD,9)
@shot("b4",0)
def _(c,t,d): G(c,"D9C7A0","B99A6A"); onphone(c,"niko",960,1400,1.42,t,"flat",(-.2,-.1),talk=True,side=1); 
@shot("b4",1)
def _(c,t,d): split(c,t,lambda c:(G(c,"FFE3A8","F2B45A"),onphone(c,"niko",470,1130,1.0,t,"flat",(.3,0),talk=t<d*.6,side=1),say(c,470,150,"MRS. MARIN",100,h=150)),lambda c:(G(c,"C9D8DD","8FA6B2"),onphone(c,"clerk",470,1420,1.0,t,"flat",(-.3,0),side=-1),say(c,470,120,"YES, MRS. MARIN.",84,h=130)),0,0)
def split(c,t,left,right,a,b):
    for i,(fn,q) in enumerate(((left,0),(right,968))):
        c.save(); c.rectangle(q,0,952,H); c.clip(); c.translate(q,0); fn(c); c.restore()
    c.rectangle(948,0,24,H); rgba(c,INK); c.fill()
@shot("b5")
def _(c,t,d): boy(c,t,"grin",(0,-.1),a="F2B632",b="E88A3A",x=700); ticks(c,1400,500,1.9,1 if t>.3 else 0)
@shot("b6",0)
def _(c,t,d): flat(c,t,True); person(c,"niko",960,1100,.98,mood="flat",look=(0,.6),t=t,pose="hold"); bigtable(c,960,830,1500); y=topy("niko",1100,.98)+190; [envelope(c,420+i*250,800,.5,.04*(i-1),True) for i in(0,3.6)]; sheet(c,960,y+14,250,210,2); [circle(c,960+q*122,y+30,22,SKIN["niko"],INK,6) for q in(-1,1)]; bigtable(c,960,830,1500)
@shot("b6",1)
def _(c,t,d): G(c,"FFF0D0","F2CE94"); Tt(c,"OVERDUE",960,400,280,CORAL); ticks(c,1640,310,.8); u=e(t,d*.35,d*.7); Tt(c,"DINOSOR",930,830,240,mix(hexc("F2CE94"),hexc("5E7C5A"),u)); u>.8 and line(c,520,755,1340,755,CORAL,20)
@shot("b7",0)
def _(c,t,d): wall(c,hexc("C9C2D8"),hexc("D5CFE2")); floor(c,hexc("7A6E8A")); person(c,"clerk",1500,1130,.92,mood="talk",look=(-.5,.3),t=t,talk=True); desk(c,790,hexc("A9744A"),1130,1940); Tt(c,"BANK",1500,980,120,SUN); person(c,"niko",840,1040,.84,mood="flat",look=(.5,-.3),t=t); person(c,"mumc",430,1040,.84,mood="flat",look=(.4,0),t=t); say(c,1000,170,"H E L L O",76,h=120,tail=1)
@shot("b7",1)
def _(c,t,d): G(c,"C9C2D8","8E86A8"); person(c,"mumc",560,1340,1.12,mood="oh",look=(.4,0),t=t); x=1180+6*math.sin(t*30)*(t<d*.6); K2.bubble(c,x+110,380,1010,360,WHITE,1,lw=12); Tt(c,"HELLO!!!",x+110,470,270,CORAL)
@shot("b8",0)
def _(c,t,d): u=e(t,.3,d*.7); boy(c,t,"talk",(0,0),talk=True,a="FFE3A8",b="F2B45A",s=1.3,y=1350); grey(c,360,330,520,180,t,tail=1,n=3); ours(c,1560,330,520,190,t,seed=9) if u>.3 else None
@shot("b8",1)
def _(c,t,d): u=e(t,d*.25,d*.55); boy(c,t,"grin",(.05,0),a="F2B632",b="E88A3A",s=1.3,y=1350,x=640); K2.bubble(c,1370,370,760,300,WHITE,-1,lw=11); squig(c,1080,380,560,t,CORAL,6) if u<.5 else Tt(c,"ENGLISH NOW",1370,430,150,NAV_)
# ------------------------------------------------------------------------------------------------ c
def pevening(c,t,tm="flat",nm="flat",mm="smile",tl=(.5,.1),nl=(0,0),ml=(-.4,.1),talk=None):
    classroom(c,t,"PARENTS' EVENING"); person(c,"teach",430,1160,.88,mood=tm,look=tl,t=t,talk=talk==0); desk(c,820,hexc("B98A5A"),-20,740); [ (rrect(c,560,806-i*22,130,22,4),fillstroke(c,hexc(k),6)) for i,k in enumerate(("7FA6D9","E88A5B","7CC6A4"))]
    person(c,"niko",1020,1040,.86,mood=nm,look=nl,t=t,talk=talk==1); person(c,"mumc",1480,1060,.88,mood=mm,look=ml,t=t,talk=talk==2)
@shot("c0")
def _(c,t,d): G(c,"141B3A","33406E"); stars(c,t,40,7,380); c.rectangle(0,880,W,220); fillstroke(c,hexc("3A3F55"),9); rrect(c,300,330,1320,560,8); fillstroke(c,hexc("B5654A"),12); rrect(c,260,280,1400,64,8); fillstroke(c,hexc("8A4A38"),10); [ (rrect(c,370+i*250,430,170,180,6),fillstroke(c,SUN,9),line(c,455+i*250,430,455+i*250,610,INK,7)) for i in range(5)]; rrect(c,860,680,200,210,6); fillstroke(c,hexc("4A6E7A"),10); x=1330-110*clamp(t/d); person(c,"mumc",x+130,1010,.40,mood="smile",look=(-.4,0),t=t); person(c,"niko",x-20,1010,.40,mood="worried",look=(-.3,0),t=t); chap(t,d,2,"PARENTS' EVENING",CORAL)
@shot("c1",0)
def _(c,t,d): pevening(c,t,"flat","worried","smile",tl=(.5,.2),nl=(-.4,-.2))
@shot("c1",1)
def _(c,t,d): boy(c,t,"grin" if t>d*.45 else "oh",(0,-.05),a="A9D8C4",b="5E9E8A",x=960)
@shot("c2")
def _(c,t,d): G(c,"F3DFB0","D9B870"); person(c,"teach",640,1360,1.14,mood="flat",look=(.4,.1),t=t,talk=True); [say(c,1380+(i%2)*120,170+i*170,"BLA BLA BLA",80+i*8,h=130,tail=-1) for i in range(1+int(3*clamp(t/d)))]
@shot("c3")
def _(c,t,d): mother(c,t,"smile",(-.4,.3),talk=t<d*.6,a="F3DFB0",b="D9A860",x=1180); ours(c,560,330,520,170,t,tail=1,seed=7)
@shot("c4")
def _(c,t,d): pevening(c,t,"smile","grin","smile",tl=(.4,.2),nl=(.5,-.3),ml=(-.5,.2),talk=1)
@shot("c5")
def _(c,t,d):
    G(c,"F3DFB0","D9B870"); y=1330; person(c,"teach",560,y,1.08,mood="oh",look=(.5,0),t=t,arms=(True,False)); person(c,"mumc",1360,y,1.08,mood="grin",look=(-.5,0),t=t,arms=(False,True)); q=26*math.sin(t*13); hy_=760+q
    P8.arm(c,560+118,topy("teach",y,1.08)+36,930,hy_,hexc("7A5A8A"),50,1,SKIN["teach"],hand=False,elbow=(760,hy_+60),ol=6.5); P8.arm(c,1360-118,topy("mumc",y,1.08)+36,990,hy_,hexc("C2453A"),50,-1,SKIN["mumc"],hand=False,elbow=(1160,hy_+60),ol=6.5); rrect(c,905,hy_-40,110,84,38); fillstroke(c,SKIN["mumc"],8); [line(c,934+i*24,hy_-34,934+i*24,hy_+6,INK,5) for i in range(3)]
@shot("c6")
def _(c,t,d): G(c,"F3DFB0","D9B870"); u=e(t,.1,d*.6); sheet(c,1330,560,620,760,0,.03); Tt(c,"MATHS",1330,340,110,NAV_); [Tt(c,s,1130,460+i*104,84,INK,"left") for i,s in enumerate(("7 x 8 = 56","6 x 9 = 54","9 x 9 = ...","")) if u>i*.25]; person(c,"teach",520,1360,1.1,mood="flat",look=(.5,.2),t=t,talk=True)
@shot("c7")
def _(c,t,d): G(c,"A9D8C4","5E9E8A"); person(c,"niko",620,1330,1.25,mood="smile",look=(.4,-.3),t=t,talk=True); person(c,"mumc",1370,1370,1.12,mood="grin",look=(-.4,.2),t=t); ours(c,960,150,560,150,t,seed=11)
@shot("c8",0)
def _(c,t,d): three(c,t,"teach","niko","mumc",a="3A4468",b="1A2140",md=("flat","oh","smile"),y=1160); grey(c,420,120,430,130,t,n=4); ours(c,1500,120,430,130,t,tail=-1,seed=5)
@shot("c8",1)
def _(c,t,d):
    G(c,"3A4468","1A2140"); rrect(c,760,120,400,860,30); fillstroke(c,hexc("F2B632"),14); person(c,"niko",960,1010,.80,mood="flat",look=(-.4,0),t=t); u=(t*.55)%1
    for i in range(6):
        k=(u+i/6)%1; bad=i%3==1; x=60+k*1800
        if x<700: rrect(c,x-60,500,120,64,14); fillstroke(c,CORAL if bad else MINT,8)
        elif x>1220 and not bad: rrect(c,x-60,500,120,64,14); fillstroke(c,MINT,8)
@shot("c9",0)
def _(c,t,d): flat(c,t,True); person(c,"mum",640,1080,.90,mood="grin",look=(.4,.2),t=t); person(c,"niko",1330,1080,.92,mood="worried",look=(-.4,.3),t=t); bigtable(c,960,820,1500); cake(c,960,814,.95,1.,t)
@shot("c9",1)
def _(c,t,d): flat(c,t,True); person(c,"niko",960,1130,1.10,mood="sad",look=(0,.4),t=t); [ellipse(c,960+q*44,1130+(-840+111+60)*1.10+(q*8),11,8,hexc("FFF1DC"),INK,3) for q in(-1,1)]; table(c,850); cake(c,960,930,1.0,.16,t); line(c,1290,930,1450,930,INK,22); line(c,1290,930,1450,930,hexc("C9D1E0"),12); ellipse(c,1476,930,34,18,hexc("C9D1E0"),INK,6)
# ------------------------------------------------------------------------------------------------ d
@shot("d0")
def _(c,t,d): G(c,"8FC7E8","5E92C4"); rrect(c,430,280,1060,470,26); fillstroke(c,WHITE,14); rrect(c,430,280,1060,110,26); fillstroke(c,CORAL,12); Tt(c,"HELLO, I'M A",960,365,84); Tt(c,"CHILD LANGUAGE",960,540,150,NAV_); Tt(c,"BROKER",960,690,150,NAV_); chap(t,d,3,"IT HAS A NAME",CORAL)
@shot("d1",0)
def _(c,t,d): G(c,"FFE3A8","F2B45A"); [person(c,k,330+i*420,1080,.92,mood=("smile","flat","smile","flat")[i],look=(0,-.1),t=t+i) for i,k in enumerate(("kidb","niko","kidc","ben11"))]
@shot("d1",1)
def _(c,t,d):
    G(c,"FFE3A8","F2B45A"); u=e(t,.1,d*.6); line(c,220,760,1700,760,INK,14)
    for i in range(7): a=5+i; x=300+i*220; hot=a in(8,9); circle(c,x,760,(66 if hot else 34)*(u if hot else 1),CORAL if hot else WHITE,INK,11); Tt(c,str(a),x,700-(60 if hot else 0),180 if hot else 96,CORAL if hot else hexc("8A6A3A"))
    Tt(c,"YEARS OLD",960,950,110,NAV_)
@shot("d2",0)
def _(c,t,d): G(c,"FFC93C","F2913A"); [person(c,k,560+i*800,1290,1.22,mood="grin",look=(0,-.2),t=t+i,pose="wave" if i else "stand") for i,k in enumerate(("kidc","kidb"))]
@shot("d2",1)
def _(c,t,d): boy(c,t,"smile" if t<d*.6 else "flat",(.05,-.1),a="F2B632",b="E88A3A",x=960); k=1+.05*math.sin(t*4); y=topy("niko",1440,1.55)+130; c.save(); c.translate(880,y); c.scale(k,k); circle(c,0,0,56,SUN,INK,9); Tt(c,"1",0,34,90,NAV_); c.restore()
@shot("d3",0)
def _(c,t,d): G(c,"9FB4CC","E3EBF3"); skyline(c,t,860,seed=3,col=hexc("7F92AC"),lit=.0); c.rectangle(0,860,W,220); fillstroke(c,hexc("8A93A8"),9); rrect(c,820,250,280,620,6); fillstroke(c,hexc("C9A878"),12); c.new_path(); c.move_to(800,254); c.line_to(960,60); c.line_to(1120,254); c.close_path(); fillstroke(c,hexc("8A7050"),12); clockw(c,960,400,104,10,8+t); Tt(c,"LONDON",960,1010,130,WHITE)
@shot("d3",1)
def _(c,t,d): G(c,"FFF0D0","F2CE94"); rrect(c,330,150,1260,740,14); fillstroke(c,WHITE,14); line(c,960,156,960,884,INK,9); c.save(); c.rectangle(337,157,616,726); c.clip(); person(c,"whisp",650,1080,.82,mood="talk",look=(.4,0),t=t,talk=True); c.restore(); c.save(); c.rectangle(967,157,616,726); c.clip(); G(c,"CFE3DC","CFE3DC"); person(c,"doc",1270,1140,.82,mood="flat",look=(-.4,0),t=t); c.restore(); rrect(c,330,150,1260,740,14); outline(c,14); c.stroke()
@shot("d4")
def _(c,t,d): G(c,"5E92C4","2F5E8E"); Tt(c,"TRANSLATE IT",960,460,250); Tt(c,"EXACTLY?",960,740,320,SUN)
@shot("d5",0)
def _(c,t,d): G(c,"22304E","14213D"); n=int(22.01*e(t,.1,d*.7)); people_grid(c,26,13,300,330,110,330,46,lambda i: CORAL if i<n else (hexc("55648A") if i<22 else MINT)); Tt(c,f"{n} OF 26",960,950,200,CORAL)
@shot("d5",1)
def _(c,t,d): G(c,"22304E","14213D"); [ (rrect(c,300+i*690,300,630,340,20),fillstroke(c,WHITE,13)) for i in range(2)]; Tt(c,"CHANGE IT",615,520,150,CORAL); u=e(t,d*.4,d*.7); u>0 and Tt(c,"LEAVE IT OUT",1305,520,140,CORAL); person(c,"kidb",960,1430,.86,mood="flat",look=(0,-.4),t=t)
@shot("d6",0)
def _(c,t,d): dictionary(c,t,0,False)
@shot("d6",1)
def _(c,t,d): G(c,"F6C9B8","D98A78"); person(c,"mumc",1330,1450,1.24,mood="smile",look=(-.4,.2),t=t); person(c,"niko",560,1420,1.30,mood="worried",look=(.6,-.3),t=t)
@shot("d7",0)
def _(c,t,d): G(c,"8FC7E8","D9EEF8"); c.rectangle(0,880,W,220); fillstroke(c,hexc("7CBF6A"),9); rrect(c,420,300,1080,590,8); fillstroke(c,WHITE,12); [ (rrect(c,500+i*170,560,110,120,4),fillstroke(c,hexc("8FB0C4"),8)) for i in(0,1,4,5)]; rrect(c,860,620,200,270,6); fillstroke(c,hexc("6B7690"),10); line(c,960,620,960,888,INK,7); rrect(c,820,340,280,170,12); fillstroke(c,WHITE,9); rrect(c,930,358,60,134,4); fillstroke(c,CORAL,7); rrect(c,893,395,134,60,4); fillstroke(c,CORAL,7); c.rectangle(934,392,52,66); rgba(c,CORAL); c.fill(); Tt(c,"UNITED STATES",960,1010,110,WHITE)
@shot("d7",1)
def _(c,t,d): G(c,"8FC7E8","5E92C4"); sheet(c,960,520,960,820,0); Tt(c,"INTERPRETER:",960,270,130,NAV_); Tt(c,"A CHILD?",960,430,150,NAV_); Tt(c,"NO.",960,640,230,CORAL); Tt(c,"(EXCEPT IN AN EMERGENCY)",960,790,74,hexc("6B7690"))
@shot("d8")
def _(c,t,d): waiting(c,t,5); person(c,"niko",1400,1010,.84,mood="flat",look=(-.2,0),t=t); lanyard0(c,1400,1010,.84)
def lanyard0(c,x,feet,s): y=topy("niko",feet,s); [line(c,x+q*40*s,y+4,x,y+120*s,INK,12*s) or line(c,x+q*40*s,y+4,x,y+120*s,SUN,7*s) for q in(-1,1)]; rrect(c,x-44*s,y+114*s,88*s,64*s,6); fillstroke(c,WHITE,7*s); T(c,"STAFF",x,y+158*s,34*s,NAV_,**BN)
# ------------------------------------------------------------------------------------------------ e
@shot("e0")
def _(c,t,d): snowtown(c,t,860); person(c,"mumc",820,1050,.72,mood="flat",look=(.2,.2),t=t,arms=(True,False)); y=heady("mumc",1050,.72)+66*.72; cough(c,"mumc",820,1050,.72,t); person(c,"niko",1120,1050,.72,mood="worried",look=(-.5,-.2),t=t); chap(t,d,4,"TWO CHAIRS",CORAL)
def cough(c,key,x,feet,s,t):
    """a fist in front of the mouth, small puffs"""
    y=heady(key,feet,s)+84*s; q=5*abs(math.sin(t*9)); P8.arm(c,x+112*s,topy(key,feet,s)+34*s,x+26*s,y+q,hexc(D[key].get("coat") or D[key]["shirt"]),46*s,1,SKIN[key],hand=False,elbow=(x+190*s,topy(key,feet,s)+190*s),ol=6*s); circle(c,x+26*s,y+q,33*s,SKIN[key],INK,7*s); [line(c,x+(8+i*17)*s,y+q-14*s,x+(8+i*17)*s,y+q+8*s,INK,4*s) for i in range(3)]; [line(c,x+(84+i*4)*s,y+(-26+i*30)*s,x+(126+i*8)*s,y+(-40+i*36)*s,INK,8*s) for i in range(3) if math.sin(t*9)>0]
@shot("e1")
def _(c,t,d): G(c,"C9D8DD","8FA6B2"); person(c,"mumw",760,1380,1.14,mood="smile",look=(.3,.1),t=t,talk=t<d*.7); c.save(); c.translate(1380,960); rrect(c,-120,-330,240,330,30); fillstroke(c,hexc("5E92C4"),12); rrect(c,-50,-410,100,90,12); fillstroke(c,CORAL,11); rrect(c,-120,-230,240,120,0); fillstroke(c,WHITE,8); Tt(c,"BLEACH",0,-140,84,NAV_); c.restore(); c.rectangle(1130,960,900,40); fillstroke(c,WOOD,10); c.rectangle(1130,1000,900,100); fillstroke(c,mix(WOOD,INK,.2),9)
@shot("e2",0)
def _(c,t,d): G(c,"F2CE94","E08A4A"); cal(c,"OCTOBER","E88A5B",t); [ellipse(c,(250+i*230+40*math.sin(t+i)),(t*150+i*190)%1100,28,14,hexc(("C2453A","E9A23A","8A5A3A")[i%3]),INK,5) for i in range(7) if not 2<=i<=4]
def cal(c,s,col,t): rrect(c,590,190,740,700,24); fillstroke(c,WHITE,14); rrect(c,590,190,740,190,24); fillstroke(c,hexc(col),13); Tt(c,s,960,340,150); [ (rrect(c,q-16,140,32,96,12),fillstroke(c,hexc("8A93A8"),8)) for q in(760,1160)]; [ (rrect(c,650+(i%7)*90,430+(i//7)*86,66,62,8),fillstroke(c,hexc("F1ECE0"),5)) for i in range(35)]; n=int(6+t*7); [line(c,656+(i%7)*90,486+(i//7)*86,710+(i%7)*90,436+(i//7)*86,CORAL,9) for i in range(min(35,n))]
@shot("e2",1)
def _(c,t,d): snowback(c,t,"7F95B4","C9D8E8",90); cal(c,"JANUARY","5E92C4",t+1)
def snowback(c,t,a,b,n): G(c,a,b); snowwin(c,t,n)
@shot("e3")
def _(c,t,d): flat(c,t,True); onphone(c,"niko",960,1230,1.16,t,"flat",(-.3,-.1),talk=t<d*.55,side=1); line(c,1118,560,1240,1060,INK,9) if 0 else None
@shot("e4",0)
def _(c,t,d): G(c,"24385A","0F1A30"); f=1 if .7<t<.85 else 0; xray(c,1330,500,1.35,t,shadow=0,on=t>.8); person(c,"mumg",560,1240,1.0,mood="flat",look=(.4,-.1),t=t); f and (c.rectangle(0,0,W,H),rgba(c,WHITE,.7),c.fill())
@shot("e4",1)
def _(c,t,d): flat(c,t,False); holding(c,"niko",960,1080,1.02,lambda c,x,y:(sheet(c,x,y-70,250,230,0),Tt(c,"MRS. MARIN:",x,y-120,44,NAV_),Tt(c,"PLEASE COME IN",x,y-60,42,CORAL)),"flat",(0,.4),t,dx=112); person(c,"mumw",1460,1080,.98,mood="flat",look=(-.5,.1),t=t); person(c,"niko",960,1080,1.02) if 0 else None
@shot("e5")
def _(c,t,d): G(c,"FFC93C","F2913A"); j=-60*abs(math.sin(t*6)); person(c,"niko",620,1160+j,1.05,mood="grin",look=(.2,-.3),t=t,pose="wave"); rrect(c,1060,330,640,380,16); fillstroke(c,hexc("2F6B55"),14); Tt(c,"7 x 8 = ?",1380,570,150); line(c,1040,350,1720,690,CORAL,26); ellipse(c,620,1000,170,18,mix(hexc("F2913A"),INK,.3)) if 0 else None
@shot("e6",0)
def _(c,t,d): clinic(c,t,box=1,clk=1); seat(c,960,900,1.15,hexc("F2B632")); seat(c,1440,900,1.15); 
@shot("e6",1)
def _(c,t,d): clinic(c,t,box=0,chart=0,clk=0); seat(c,960,900,1.5,hexc("F2B632")); seated(c,"niko",960,880,1.35,mood="flat",look=(0,-.05),t=t); y=880+840*.36*1.35; lanyard0(c,960,880+(840*.40)*1.35,1.35)
@shot("e7")
def _(c,t,d): doctor(c,t,"worried",(.4,.4),talk=t<d*.75)
@shot("e8")
def _(c,t,d): boy(c,t,"flat",(-.35,-.35),talk=t<d*.6,a="CFE3DC",b="8FB5AA")
@shot("e9",0)
def _(c,t,d): waiting(c,t,11)
@shot("e9",1)
def _(c,t,d): clinic(c,t,box=1,clk=1,chart=0); person(c,"doc",820,1200,.92,mood="sad",look=(.5,.35),t=t); person(c,"niko",1390,1100,.96,mood="flat",look=(-.5,-.4),t=t)
# ------------------------------------------------------------------------------------------------ f
@shot("f0",0)
def _(c,t,d): G(c,"1E2E4A","0F1A30"); xray(c,600,600,1.4,t); person(c,"doc",1380,1430,1.12,mood="worried",look=(-.3,.2),t=t,talk=True); chap(t,d,5,"THREE SECONDS",CORAL)
@shot("f0",1)
def _(c,t,d): G(c,"CFE3DC","A9CBBF"); person(c,"niko",620,1330,1.22,mood="worried",look=(.4,-.3),t=t); cx=1340; rrect(c,cx-250,220,500,540,24); fillstroke(c,WHITE,13); rrect(c,cx-250,220,500,130,24); fillstroke(c,CORAL,12); Tt(c,"THURSDAY",cx,318,110); Tt(c,"BIOPSY",cx,600,170,NAV_)
@shot("f1",0)
def _(c,t,d): G(c,"22304E","14213D"); [ (rrect(c,250+i*490,340,440,240,18),fillstroke(c,(WHITE,WHITE,STONE)[i],12),Tt(c,("SHADOW","LUNG","BIOPSY")[i],470+i*490,505,130,(NAV_,NAV_,hexc("6B6E92"))[i]),(ticks(c,470+i*490,700,.62) if i<2 else Tt(c,"?",470+i*490,790,230,SUN))) for i in range(3) if t>i*.45]
@shot("f1",1)
def _(c,t,d): doctor(c,t,"sad",(.15,.3),a="8FA6B2",b="4F6478")
@shot("f2")
def _(c,t,d): mother(c,t,"smile" if t<d*.6 else "flat",(-.4,.25),talk=t<d*.7,a="CFE3DC",b="A9CBBF",x=1200); ours(c,540,300,520,170,t,tail=1,seed=7)
@shot("f3")
def _(c,t,d): G(c,"1A2140","0B1024"); holding(c,"niko",960,1180,1.22,st(1.05),"worried",(.05,.1),t,dx=86)
@shot("f5",0)
def _(c,t,d): clinic(c,t,box=0,chart=0,clk=0); person(c,"mumc",1330,1120,.96,mood="flat",look=(-.5,.2),t=t); person(c,"niko",760,1080,.96,mood="smile",look=(.5,-.3),t=t,talk=True); stone(c,560,1010,.62); ours(c,800,130,480,150,t,seed=12)
@shot("f5",1)
def _(c,t,d): G(c,"FFE3A8","F2B45A"); person(c,"niko",560,1330,1.22,mood="smile",look=(.3,-.2),t=t,talk=t<d*.7); rrect(c,1010,250,640,480,20); fillstroke(c,WHITE,14); c.save(); c.rectangle(1024,264,612,452); c.clip(); G(c,"8FD3FF","E8F7FF"); person(c,"mumc",1330,1130,.76,mood="grin",look=(0,0),t=t); c.restore(); rrect(c,1010,250,640,480,20); outline(c,14); c.stroke()
@shot("f6")
def _(c,t,d): mother(c,t,"grin",(-.2,.1),a="FFE3A8",b="F2B45A"); [say(c,q,230+z,"HA",110,h=150,tail=0 or -1) for q,z in((400,0),(1520,60)) if math.sin(t*5+q)>-.6]
@shot("f7")
def _(c,t,d): three(c,t,"doc","niko","mumc",md=("worried","flat","smile"),lk=((.5,.2),(-.5,-.3),(-.3,.2)),talk=0 if t<d*.7 else None); grey(c,470,90,430,110,t,n=4)
@shot("f8")
def _(c,t,d): boy(c,t,"flat",(-.4,-.3),talk=t<d*.75,a="8FA6B2",b="5E7890"); say(c,1530,300,"THANK YOU",110,h=160,tail=-1)
@shot("f9",0)
def _(c,t,d): snowtown(c,t,860); person(c,"mumc",800,1050,.76,mood="smile",look=(.3,.2),t=t); person(c,"niko",1100,1050,.76,mood="flat",look=(-.1,.3),t=t,pose="hold"); y=topy("niko",1050,.76)+200*.76; mug(c,1100,y+22,.72,CORAL,True,t); [circle(c,1100+q*34,y-6,17,SKIN["niko"],INK,5) for q in(-1,1)]
@shot("f9",1)
def _(c,t,d): G(c,"6B4A3A","3E2A22"); mug(c,960,900,5.2,CORAL,True,t); [ (rrect(c,960+(i-1.)*74-30,404-10*math.sin(t*2+i),60,48,12),fillstroke(c,WHITE,7)) for i in range(3)]
# ------------------------------------------------------------------------------------------------ g
@shot("g0",0)
def _(c,t,d): classroom(c,t,"",0); person(c,"niko",960,1090,.96,mood="flat",look=(0,.5),t=t); [person(c,k,x,1090,.86,mood="grin",look=(q,.1),t=t) for k,x,q in(("kidb",330,.3),("kidc",1600,-.3))]; desk(c,830,hexc("C08A5A"),620,1300); book2(c,960,840,t); chap(t,d,6,"WHO DO YOU TELL?",CORAL)
def book2(c,x,y,t): c.new_path(); c.move_to(x,y); c.curve_to(x-90,y-46,x-200,y-40,x-250,y-10); c.line_to(x-262,y+52); c.curve_to(x-200,y+20,x-90,y+16,x,y+60); c.curve_to(x+90,y+16,x+200,y+20,x+262,y+52); c.line_to(x+250,y-10); c.curve_to(x+200,y-40,x+90,y-46,x,y); c.close_path(); fillstroke(c,hexc("FFFBEA"),10); line(c,x,y,x,y+58,INK,7)
@shot("g0",1)
def _(c,t,d): dictionary(c,t,e(t,.3,1.2))
@shot("g1")
def _(c,t,d): G(c,"F3DFB0","C9A860"); z=1+.35*clamp(t/d); c.save(); c.translate(960,540); c.scale(z,z); Tt(c,"BIOPSY",0,20,330,CORAL); [line(c,-470,110+i*66,470-(i*113)%300,110+i*66,hexc("8A7A50"),17) for i in range(4)]; c.restore()
@shot("g2",0)
def _(c,t,d): wall(c,hexc("F3DFB0"),hexc("F7E7C2")); floor(c,hexc("B98A5A")); holding(c,"niko",960,1010,.96,st(.72),"sad",(0,.3),t,dx=70); person(c,"kidb",430,1010,.92,mood="grin",look=(-.4,0),t=t); person(c,"kidc",1500,1010,.92,mood="grin",look=(.4,0),t=t)
@shot("g2",1)
def _(c,t,d): G(c,"22304E","0F1830"); person(c,"niko",960,960,.62,mood="sad",look=(0,-.3),t=t); [ (c.save(),c.translate(960+560*math.cos(a),470+300*math.sin(a)),Tt(c,"?",0,50,150,SUN if int(t*2+i)%6 else WHITE),c.restore()) for i,a in enumerate([math.pi+i*math.pi/5 for i in range(6)])]
def sums(c,t,rows): G(c,"2F6B55","1E4A3A"); [ (Tt(c,a,420,400+i*260,150,WHITE,"left"),Tt(c,b,1120,400+i*260,150,SUN,"left")) for i,(a,b) in enumerate(rows)]
@shot("g3",0)
def _(c,t,d): sums(c,t,(("MONDAY","=  3 DAYS"),)); [ (circle(c,560+i*400,730,110,hexc("F6C9B8"),INK,11),[circle(c,560+i*400+q*36,710,11,INK) for q in(-1,1)],c.new_path(),c.arc(560+i*400,800,44,math.pi*1.15,math.pi*1.85),outline(c,11),c.stroke()) for i in range(3) if t>i*.6+.4]
@shot("g3",1)
def _(c,t,d): sums(c,t,(("MONDAY","=  3 DAYS"),("WEDNESDAY","=  1 DAY"))); u=e(t,.3,1.); rrect(c,370,520,1230*u,190,20); rgba(c,SUN); c.set_line_width(14); c.stroke(); Tt(c,"SCARED FOR",960,190,110,hexc("9FCDB8"))
@shot("g4")
def _(c,t,d): flat(c,t,True); person(c,"mum",560,1010,.86,mood="flat",look=(.2,.3),t=t); holding(c,"niko",1240,1010,.90,st(.72),"flat",(-.5,-.2),t,dx=70)
@shot("g5")
def _(c,t,d): flat(c,t,False); person(c,"mum",800,1010,.92,mood="grin",look=(.1,-.1),t=t,talk=True); [ (c.save(),c.translate(1040+i*130,300-i*50+18*math.sin(t*4+i)),ellipse(c,0,40,30,21,CORAL,INK,7),line(c,27,40,27,-56,INK,9),line(c,27,-56,64,-36,INK,9),c.restore()) for i in range(3)]; person(c,"niko",1560,1010,.88,mood="sad",look=(-.5,-.1),t=t)
@shot("g6")
def _(c,t,d): G(c,"2F6B55","1E4A3A"); Tt(c,"WEDNESDAY",960,430,210,hexc("9FCDB8")); u=e(t,.1,.6); line(c,560,360,560+800*u,360,CORAL,24); u>=.9 and Tt(c,"THURSDAY",960,760,280,SUN)
@shot("g7",0)
def _(c,t,d): G(c,"10183A","26336A"); rrect(c,400,560,1240,200,30); fillstroke(c,hexc("5E4A6E"),12); rrect(c,330,330,120,640,20); fillstroke(c,hexc("8A5A3A"),12); rrect(c,450,520,330,160,40); fillstroke(c,WHITE,11); c.save(); c.translate(610,560); c.scale(1.0,1.0); P.head(c,D["nikop"],mood="worried",look=(.2,-.4),t=t); c.restore(); rrect(c,690,600,1000,330,40); fillstroke(c,hexc("6E8FD0"),12); [line(c,840+i*200,612,820+i*200,918,hexc("5E7CBC"),12) for i in range(4)]; rrect(c,1640,480,110,490,20); fillstroke(c,hexc("8A5A3A"),12); window(c,t,1120,90,420,300,sky="night")
@shot("g7",1)
def _(c,t,d): G(c,"10183A","26336A"); c.rectangle(900,0,120,H); fillstroke(c,hexc("4A4468"),12); person(c,"nikop",470,1010,.84,mood="sad",look=(.6,0),t=t); c.save(); c.rectangle(1020,0,900,H); c.clip(); G(c,"3A3F70","5A4E78"); person(c,"mum",1450,1040,.88,mood="flat",look=(0,.3),t=t,arms=(True,False)); cough(c,"mum",1450,1040,.88,t); c.restore(); [ (c.new_path(),c.arc(1080,480,70+i*58+(t*60)%58,math.pi*.82,math.pi*1.18),rgba(c,CORAL,.9-i*.25),c.set_line_width(13),c.stroke()) for i in range(3)]
# ------------------------------------------------------------------------------------------------ h
@shot("h0",0)
def _(c,t,d): corridor(c,t); person(c,"mumg",960,1040,.88,mood="flat",look=(.3,0),t=t); chap(t,d,7,"THURSDAY",CORAL)
@shot("h0",1)
def _(c,t,d): corridor(c,t); seat(c,960,860,1.2,hexc("F2B632")); seated(c,"niko",960,842,1.12,mood="flat",look=(0,.4),t=t,pose="sit_hold"); y=763; cbook(c,960,y-84,.95); [circle(c,960+q*67,y,24,SKIN["niko"],INK,6) for q in(-1,1)]
def cbook(c,x,y,s): c.save(); c.translate(x,y); c.scale(s,s); rrect(c,-140,-110,280,220,8); fillstroke(c,hexc("8FD3FF"),10); circle(c,0,20,52,WHITE,INK,8); [ (c.new_path(),c.move_to(q*36,-20),c.line_to(q*46,-66),c.line_to(q*8,-34),c.close_path(),fillstroke(c,WHITE,7)) for q in(-1,1)]; [circle(c,q*18,14,6,INK) for q in(-1,1)]; T(c,"COLOUR ME",0,-76,40,NAV_,**BN) ; c.restore()
@shot("h1",0)
def _(c,t,d): G(c,"C9A878","8A6A4B"); paperform(c,t)
@shot("h1",1)
def _(c,t,d): G(c,"C9A878","8A6A4B"); paperform(c,t); penfist(c,1010+8*math.sin(t*5),700+5*math.sin(t*7),1.15)
@shot("h2")
def _(c,t,d): G(c,"FFFBEA","E9DCC0"); z=1+.12*clamp(t/d); c.save(); c.translate(960,500); c.scale(z,z); rrect(c,-230,-230,460,460,26); fillstroke(c,WHITE,24); c.restore(); penfist(c,1210+6*math.sin(t*8),730+5*math.sin(t*9),1.35)
@shot("h3",0)
def _(c,t,d): corridor(c,t); x=300+900*clamp(t/d); person(c,"niko",x,1010-26*abs(math.sin(t*9)),.90,mood="oh",look=(.6,0),t=t*1.8,pose="hold_walk"); y=topy("niko",1010,.9)+180-26*abs(math.sin(t*9)); stone(c,x,y-12,.66); [circle(c,x+q*64,y+6,19,SKIN["niko"],INK,6) for q in(-1,1)]; person(c,"mumg",1640,1010,.90,mood="flat",look=(-.5,0),t=t)
@shot("h3",1)
def _(c,t,d): boy(c,t,"cry" if 0 else "worried",(.3,-.4),talk=True,a="D6E4EC",b="8FB0C4",x=620); [ (c.save(),c.translate(1330+(i%2)*170-80,210+i*160),c.rotate((-.09,.07,-.05,.1)[i]),Tt(c,s,0,0,120,(CORAL,NAV_,NAV_,CORAL)[i]),c.restore()) for i,s in enumerate(("THURSDAY","SHADOW","SORRY","BIOLOGY")) if t>i*.5]
@shot("h4",0)
def _(c,t,d): corridor(c,t); person(c,"mumg",1220,1090,.98,mood="oh",look=(-.4,.4),t=t); person(c,"niko",720,1060,.98,mood="worried",look=(.5,-.4),t=t,talk=True); stone(c,960,1010,.72)
@shot("h4",1)
def _(c,t,d): boy(c,t,"sad",(.2,-.35),talk=True,a="8FB0C4",b="5E7890"); hy0=1440+(-840+111)*1.55; [ellipse(c,960+q*62,hy0+34+((t*95+q*30)%120),9,14,hexc("BFE6FF"),INK,4) for q in(-1,1)]
@shot("h5",0)
def _(c,t,d): corridor(c,t); u=e(t,.2,1.1); kneel(c,1160,1000,.96,t,"sad",(-.5,-.05)); person(c,"niko",760,1010,.96,mood="sad",look=(.5,0),t=t)
def kneel(c,x,y,s,t,mood,look,arms=(True,True),talk=False):
    """she kneels: the body is lower and the gown spreads on the floor"""
    p=D["mumg"]; dy=300*s; c.save(); c.rectangle(0,0,W,y+12); c.clip(); P.person(c,"mumg",x,y+dy,s,mood=mood,look=look,t=t,arms=arms,talk=talk); c.restore(); c.new_path(); c.move_to(x-122*s,y-200*s); c.curve_to(x-190*s,y-90*s,x-230*s,y-30*s,x-236*s,y+10); c.line_to(x+236*s,y+10); c.curve_to(x+230*s,y-30*s,x+190*s,y-90*s,x+122*s,y-200*s); c.close_path(); fillstroke(c,hexc("BFDDE8"),8*s); [circle(c,x+q*158*s,y-120*s,25*s,SKIN["mumg"],INK,6*s) for q in(-1,1) if arms[0 if q<0 else 1]]
@shot("h5",1)
def _(c,t,d): G(c,"D6E4EC","A9C4D4"); x=960; p=D["mumg"]; c.save(); c.translate(x,1400); c.scale(1.3,1.3); rrect(c,-150,-800,300,820,60); fillstroke(c,hexc("BFDDE8"),10); [ (c.new_path(),c.move_to(-10,-760+i*210),c.curve_to(-50,-800+i*210,-60,-730+i*210,0,-750+i*210),c.curve_to(60,-730+i*210,50,-800+i*210,10,-760+i*210),outline(c,14),c.stroke()) for i in range(3)]; line(c,0,-790,0,0,hexc("8FB8C8"),12); [ (rrect(c,q-46,-780,92,500,44),fillstroke(c,hexc("BFDDE8"),10)) for q in(-160,160)]; c.translate(0,-915); P.hair(c,"bob",hx("3A241C"),back=True,t=t); c.restore()
@shot("h6")
def _(c,t,d): mother(c,t,"sad" if t<d*.4 else "smile",(-.3,.2),talk=t<d*.5,key="mumg",a="D6E4EC",b="A9C4D4")
@shot("h7")
def _(c,t,d): corridor(c,t); kneel(c,1130,1000,1.06,t,"smile",(-.5,-.05),talk=t<d*.8); person(c,"niko",690,1010,1.02,mood="oh",look=(.5,0),t=t)
@shot("h8",0)
def _(c,t,d): G(c,"2E3A66","1A2140"); holding(c,"mumw",620,1330,1.04,lambda c,x,y:(sheet(c,x,y-60,260,210,0),Tt(c,"BIOPSY",x,y-40,84,CORAL)),"worried",(.4,.1),t,dx=112); person(c,"whisp",1330,1330,1.04,mood="sad",look=(-.4,.1),t=t)
@shot("h8",1)
def _(c,t,d): flat(c,t,True); x,f=620,1050; holding(c,"mum",x,f,.90,st(.86),"flat",(.4,.2),t,dx=74); person(c,"niko",1370,1020,.86,mood="smile",look=(.4,0),t=t)
@shot("h9")
def _(c,t,d): boy(c,t,"sad",(.35,-.2),talk=t<d*.7,a="D6E4EC",b="8FB0C4",x=820)
@shot("h10")
def _(c,t,d): mother(c,t,"smile",(-.3,.25),talk=t<d*.75,key="mumg",a="F6C9B8",b="D98A78")
@shot("h11",0)
def _(c,t,d): G(c,"F2B45A","D9785A"); holding(c,"mumg",1330,1130,.98,st(.90),"smile",(-.4,.2),t,dx=80); holding(c,"niko",620,1100,1.0,st(.80),"oh",(.5,-.2),t,dx=76)
@shot("h11",1)
def _(c,t,d): G(c,"F2B45A","D9785A"); [stone(c,960+q*330,900,.95) for q in(-1,1)]; c.rectangle(0,985,W,120); fillstroke(c,hexc("A9583E"),9); person(c,"mumg",1050,1030,.90,mood="smile",look=(-.3,.2),t=t,arms=(False,True)); person(c,"niko",850,1030,.88,mood="smile",look=(.3,-.2),t=t); y=topy("niko",1030,.88)+34; [ (rrect(c,756+k*4,y-26+k*20,62,27,13),fillstroke(c,SKIN["mumg"],6)) for k in range(3)]
# ------------------------------------------------------------------------------------------------ i
@shot("i0",0)
def _(c,t,d): G(c,"1E2E4A","2F5E8E"); xray(c,1100,540,1.6,t,shadow=1-e(t,d*.4,d*.8)); chap(t,d,8,"EVENING CLASS",CORAL)
@shot("i0",1)
def _(c,t,d): yard0(c,t); person(c,"mumc",820,1010,.86,mood="grin",look=(.3,.1),t=t); person(c,"niko",1160,1010,.86,mood="grin",look=(-.3,-.2),t=t)
def yard0(c,t): G(c,"8FD3FF","E8F7FF"); circle(c,1720,170,80,SUN); c.rectangle(0,840,W,300); fillstroke(c,hexc("8FC76A"),9); tree(c,330,860,.9,"leaf",t); [flowers(c,1420+i*150,930+(i%2)*40,.42,False,t,wrap=False) for i in range(3)]
@shot("i1",0)
def _(c,t,d): G(c,"22304E","0F1830"); person(c,"nikom",960,1420,1.16,mood="flat",look=(0,0),t=t)
@shot("i1",1)
def _(c,t,d): clinic(c,t,clk=0,chart=0); [stone(c,760+i*230,(990,1000,994)[i],(.62,.8,.5)[i]) for i in range(3)]; seat(c,1130+300,860,.95)
@shot("i2",0)
def _(c,t,d): G(c,"141B3A","33406E"); stars(c,t,40,7,300); rrect(c,560,180,800,560,16); fillstroke(c,WHITE,14); rrect(c,560,180,800,130,16); fillstroke(c,hexc("2F6B55"),13); Tt(c,"EVENING CLASS",960,282,120); Tt(c,"TUESDAY",960,450,130,NAV_); Tt(c,"AND THURSDAY",960,590,130,CORAL); line(c,960,740,960,1100,INK,40); line(c,960,740,960,1100,WOOD,26)
@shot("i2",1)
def _(c,t,d): classroom(c,t,"I  AM  /  YOU  ARE"); [person(c,k,x,1010,.60,mood="flat",look=(0,-.1),t=t+x) for k,x in(("frank",330),("sam24",700),("whisp",1220),("quarry",1600))]; person(c,"mumc",960,1260,.98,mood="grin",look=(0,-.3),t=t); desk(c,900,hexc("C08A5A"),560,1360); sheet(c,960,920,240,40,0)
@shot("i3")
def _(c,t,d): G(c,"FFE3A8","F2B45A"); person(c,"mum",600,1360,1.12,mood="talk",look=(.3,.1),t=t,talk=True); [say(c,1330+(i%2)*90,190+i*190,s,96,h=140,tail=-1) for i,s in enumerate(("I IS HAPPY","YOU IS HAPPY","THE GAS IS HAPPY")) if t>i*.7]
@shot("i4")
def _(c,t,d): flat(c,t,False); onphone(c,"mum",960,1240,1.02,t,"flat",(-.2,-.1),talk=True,side=1); 
@shot("i5")
def _(c,t,d): sink(c,t); person(c,"mum",700,1130,.96,mood="smile",look=(.5,.1),t=t); person(c,"niko",1240,1080,.96,mood="flat",look=(-.4,-.2),t=t); sinkfront(c,t)
def sink(c,t): kitchen(c,t,night=True)
def sinkfront(c,t): c.rectangle(0,800,W,50); fillstroke(c,hexc("EFE6D6"),9); c.rectangle(0,850,W,240); fillstroke(c,hexc("5E8A90"),9); rrect(c,420,770,560,90,20); fillstroke(c,hexc("C9D1E0"),10); [circle(c,460+i*58,772-8*math.sin(t*2+i),26+(i%3)*8,WHITE,INK,5) for i in range(9)]; [ellipse(c,1240+i*4,790-i*14,120,16,WHITE,INK,7) for i in range(4)]
@shot("i6",0)
def _(c,t,d): mother(c,t,"grin",(.35,.1),talk=True,key="mum",a="F6C9B8",b="D98A78",x=780); 
@shot("i6",1)
def _(c,t,d): dictionaryt(c,t)
def dictionaryt(c,t): G(c,"D98A78","A8583E"); notebook(c,960,540,1.55,0,True,"1",lines=0,t=t); Tt(c,"1. TALKING",640,330,130,CORAL); u=e(t,.6,1.6); squig(c,390,420,430,t,NAV_,4); [Tt(c,s,640,560+i*120,90,NAV_) for i,s in enumerate(("2. THURSDAY","3. GAS")) if u>i*.5]; Tt(c,"NEVER STOPS",1290,400,120,CORAL); squig(c,1080,500,400,t,NAV_,8)
@shot("i7")
def _(c,t,d): boy(c,t,"oh",(-.3,-.3),talk=t<d*.75,a="A9D8C4",b="5E9E8A")
@shot("i8")
def _(c,t,d): sink(c,t); person(c,"mum",760,1130,1.0,mood="grin",look=(.4,.2),t=t,talk=t<d*.6); person(c,"niko",1240,1090,1.0,mood="grin",look=(-.4,-.2),t=t); sinkfront(c,t)
# ------------------------------------------------------------------------------------------------ j
@shot("j0",0)
def _(c,t,d): corridor(c,t); person(c,"nikow",960,1080,.88,mood="smile",look=(0,0),t=t); lanyard(c,"nikow",960,1080,.88); chap(t,d,9,"OFF DUTY",CORAL)
@shot("j0",1)
def _(c,t,d): clinic(c,t,box=0,clk=0,chart=0); person(c,"doc2",420,1110,.90,mood="flat",look=(.4,.1),t=t); person(c,"nikow",960,1110,.90,mood="talk",look=(.4,.1),t=t,talk=True); lanyard(c,"nikow",960,1110,.90); person(c,"pell",1490,1110,.90,mood="flat",look=(-.4,.1),t=t)
@shot("j1",0)
def _(c,t,d): G(c,"2F6B55","1E4A3A"); [ (Tt(c,s,330,350+i*230,150,WHITE,"left")) for i,s in enumerate(("1. SAY ALL OF IT",)) ]; u=e(t,.8,1.8); [ (rrect(c,330+i*210,520,170,110,16),fillstroke(c,MINT if u>i/6 else hexc("3E7C64"),9)) for i in range(6)]
@shot("j1",1)
def _(c,t,d): G(c,"2F6B55","1E4A3A"); [Tt(c,s,330,350+i*230,150,(WHITE,WHITE,WHITE)[i],"left") for i,s in enumerate(("1. SAY ALL OF IT","2. ADD NOTHING","3. LEAVE NOTHING OUT")) if t>(i-1)*d*.4]
@shot("j2")
def _(c,t,d): G(c,"2F6B55","1E4A3A"); Tt(c,"4. NEVER YOUR OWN",960,440,200); Tt(c,"FAMILY",960,740,300,SUN)
def lastroom(c,t,dm="flat",im="flat",nm="flat",mm="smile",dl=(.5,.1),il=(.5,.1),nl=(-.4,0),ml=(-.5,0),talk=None):
    clinic(c,t,box=0,clk=0,chart=0); person(c,"doc2",250,1130,.86,mood=dm,look=dl,t=t,talk=talk==0); person(c,"interp",670,1130,.86,mood=im,look=il,t=t,talk=talk==1); lanyard(c,"interp",670,1130,.86); seat(c,1110,880,1.1,hexc("F2B632")); seated(c,"nikom",1110,866,.80,mood=nm,look=nl,t=t); seat(c,1530,880,1.1); seated(c,"mumo",1530,866,.86,mood=mm,look=ml,t=t,talk=talk==2)
@shot("j3",0)
def _(c,t,d): lastroom(c,t,talk=1)
@shot("j3",1)
def _(c,t,d): G(c,"CFE3DC","A9CBBF"); seat(c,960,980,1.5,hexc("F2B632")); seated(c,"nikom",960,962,1.10,mood="flat",look=(-.3,.05),t=t)
@shot("j4")
def _(c,t,d): G(c,"CFE3DC","8FB5AA"); person(c,"doc2",960,1430,1.22,mood="smile",look=(.4,.1),t=t)
@shot("j5")
def _(c,t,d): lastroom(c,t,"smile","flat","worried","flat",dl=(.6,.1),il=(.5,0),nl=(-.6,0),talk=0 if t<d*.8 else None)
@shot("j6")
def _(c,t,d):
    G(c,"F6C9B8","D98A78"); s=2.5; P8.arm(c,520,-160,820,1200,hexc("2F5E7E"),150,1,SKIN["nikom"],hand=False,elbow=(700,520),ol=13); u=e(t,.1,.9); x=1290-330*u; y=560; rrect(c,x+60,y-62,900,150,70); fillstroke(c,hexc("C2453A"),13); rrect(c,x-90,y-66,230,150,64); fillstroke(c,SKIN["mumo"],12); [ (rrect(c,x-190,y-70+i*38,170,46,22),fillstroke(c,SKIN["mumo"],10)) for i in range(4)]
@shot("j7")
def _(c,t,d): mother(c,t,"flat" if t<d*.35 else "smile",(-.4,0),talk=t<d*.75,key="mumo",a="CFE3DC",b="A9CBBF",y=1400,s=1.26)
@shot("j8")
def _(c,t,d): lastroom(c,t,"smile","smile","smile","grin",il=(.6,0),nl=(.5,.1),ml=(-.2,-.1))
@shot("j9",0)
def _(c,t,d): G(c,"F6D9A8","E8A86A"); person(c,"nikom",760,1400,1.14,mood="smile",look=(.3,.05),t=t); person(c,"mumo",1330,1400,1.14,mood="smile",look=(-.3,0),t=t)
@shot("j9",1)
def _(c,t,d): yard0(c,t); person(c,"nikom",820,1010,.82,mood="smile",look=(.3,.1),t=t); person(c,"mumo",1130,1010,.82,mood="grin",look=(-.3,-.1),t=t); K2.bubble(c,1470,330,420,140,WHITE,-1,lw=9); squig(c,1310,330,310,t,CORAL,7)
@shot("j10",0)
def _(c,t,d): G(c,"F2B45A","D9785A"); [person(c,k,x,1080,.86,mood="flat",look=(0,-.05),t=t+x) for k,x in(("kidc",330),("kidb",760),("ben11",1190),("mag5",1600))]
@shot("j10",1)
def _(c,t,d): boy(c,t,"smile",(0,0),a="FFC93C",b="F2913A",x=960)
@shot("d8",1)
def _(c,t,d): clinic(c,t,box=0,chart=1,clk=1); person(c,"niko",960,1060,.94,mood="smile",look=(0,-.1),t=t); lanyard0(c,960,1060,.94); [person(c,k,x,1130,.86,mood="flat",look=(q,.3),t=t) for k,x,q in(("doc",430,.5),("mumc",1450,-.5))]
@shot("h7",1)
def _(c,t,d): G(c,"1E2E4A","0F1A30"); xray(c,1240,520,1.5,t); P8.arm(c,-60,760,960,520,hexc("FFFFFF"),110,1,SKIN["doc"],hand=False,elbow=(440,840),ol=11); rrect(c,945,470,190,110,50); fillstroke(c,SKIN["doc"],11); rrect(c,1090,486,210,48,24); fillstroke(c,SKIN["doc"],10)
@shot("h10",1)
def _(c,t,d): G(c,"F6C9B8","D98A78"); person(c,"niko",660,1330,1.22,mood="smile",look=(.4,-.3),t=t); person(c,"mumg",1330,1390,1.14,mood="smile",look=(-.4,.25),t=t)
@shot("i4",1)
def _(c,t,d): split(c,t,lambda c:(G(c,"F6C9B8","D98A78"),onphone(c,"mum",470,1330,1.0,t,"grin",(.3,0),side=1)),lambda c:(G(c,"C9D8DD","8FA6B2"),onphone(c,"clerk",470,1420,1.0,t,"oh",(-.3,0),side=-1),say(c,470,120,"MRS. MARIN?",92,h=130)),0,0)
@shot("i8",1)
def _(c,t,d): flat(c,t,True); person(c,"mum",690,1080,.92,mood="grin",look=(.4,.2),t=t); person(c,"niko",1270,1080,.94,mood="grin",look=(-.4,-.2),t=t); bigtable(c,960,820,1500); cake(c,960,814,.95,1.,t)
@shot("j7",1)
def _(c,t,d): G(c,"FFE3A8","F2B45A"); person(c,"nikom",1240,1400,1.12,mood="smile",look=(-.4,.05),t=t); person(c,"mumo",660,1400,1.14,mood="smile",look=(.4,-.05),t=t)
@shot("b6b")
def _(c,t,d): G(c,"5E7890","33465E"); holding(c,"niko",960,1330,1.35,lambda c,x,y:(sheet(c,x,y-86,330,300,0),Tt(c,"FINAL",x,y-130,80,CORAL),Tt(c,"NOTICE",x,y-56,80,CORAL)),"worried",(.05,.5),t,dx=112)
@shot("b6b",1)
def _(c,t,d): flat(c,t,True); person(c,"mumw",1360,1040,.88,mood="smile",look=(-.4,.2),t=t); person(c,"niko",640,1040,.90,mood="smile",look=(.5,-.3),t=t,talk=True); ours(c,960,150,520,150,t,seed=14)
@shot("g5b")
def _(c,t,d): flat(c,t,False); person(c,"mum",1300,1050,.90,mood="smile",look=(-.5,.1),t=t,arms=(False,True)); line(c,-20,150,930,150,INK,16); line(c,926,150,926,40,INK,16); line(c,926,44,926,0,INK,16); coat(c,730,420,1.25); q=60*math.sin(t*5); y=470+q; P8.arm(c,1300-100,topy("mum",1050,.90)+32,930,y,hexc("6FA08E"),42,-1,SKIN["mum"],hand=False,elbow=(1060,topy("mum",1050,.90)+190),ol=6); rrect(c,836,y-28,130,34,10); fillstroke(c,hexc("8A5A3A"),8); [line(c,848+i*18,y+8,848+i*18,y+24,INK,5) for i in range(6)]; circle(c,930,y-8,26,SKIN["mum"],INK,6)
@shot("g7b")
def _(c,t,d): G(c,"10183A","26336A"); boyhead(c,t); u=(1.9,1.2,.62)[min(2,int(3*clamp(t/d)))]; [circle(c,x,y,r,hexc("DCE5F4"),INK,9) for x,y,r in((900,600,24),(990,540,40))]; K2.bubble(c,1430,400,760,540,hexc("DCE5F4"),None,lw=11) if 0 else (rrect(c,1060,130,760,540,200),fillstroke(c,hexc("DCE5F4"),11)); stone(c,1440,410,u)
def boyhead(c,t): rrect(c,180,640,760,360,90); fillstroke(c,WHITE,13); c.save(); c.translate(560,650); c.scale(2.1,2.1); P.head(c,D["nikop"],mood="worried",look=(.5,-.4),t=t); c.restore(); rrect(c,-60,940,2060,260,60); fillstroke(c,hexc("6E8FD0"),13)
@shot("g7b",1)
def _(c,t,d): G(c,"10183A","1A2550"); [Tt(c,s,960,y,z,WHITE if i<2 else SUN) for i,(s,y,z) in enumerate((("A SHADOW",400,280),("A SMALL SHADOW",640,190),("A VERY SMALL ONE",820,110))) if t>i*d*.3]
@shot("h8b")
def _(c,t,d): flat(c,t,True); person(c,"mum",620,1050,.90,mood="flat",look=(.4,.4),t=t); bigtable(c,1200,800,1000); rrect(c,1010,600,400,204,26); fillstroke(c,hexc("8E6BBF"),12); c.new_path(); c.arc(1210,600,84,math.pi,TAU); outline(c,30); c.stroke(); c.new_path(); c.arc(1210,600,84,math.pi,TAU); rgba(c,hexc("6A4E99")); c.set_line_width(16); c.stroke(); line(c,1024,664,1396,664,INK,7); Tt(c,"HOSPITAL",1210,756,72,WHITE)
@shot("h8b",1)
def _(c,t,d): G(c,"2E3A66","1A2140"); c.rectangle(0,900,W,200); fillstroke(c,hexc("6A4E3A"),10); rrect(c,300,330,1320,190,40); fillstroke(c,hexc("6E8FD0"),13); [ (rrect(c,q,300,70,620,16),fillstroke(c,hexc("8A5A3A"),12)) for q in(240,1610)]; rrect(c,300,500,1320,60,8); fillstroke(c,hexc("8A5A3A"),11); glowc(c,960,800,420,SUN,.25); rrect(c,780,690,360,204,26); fillstroke(c,hexc("8E6BBF"),12); line(c,792,752,1128,752,INK,7); rrect(c,880,650,160,50,22); outline(c,22); c.stroke(); rrect(c,780,690,360,204,26); fillstroke(c,hexc("8E6BBF"),12); line(c,792,752,1128,752,INK,7); Tt(c,"HOSPITAL",960,846,66,WHITE)
@shot("i3b")
def _(c,t,d): G(c,"FFE3A8","F2B45A"); person(c,"mum",600,1360,1.12,mood="grin",look=(.3,.05),t=t); say(c,1370,360,"I AM HAPPY!",130,h=190,tail=-1); ticks(c,1370,700,1.2,1)
@shot("j1b")
def _(c,t,d): G(c,"3A4468","1A2140"); y=1400; person(c,"nikow",960,y,1.14,mood="smile" if t<d*.4 else "flat",look=(0,.05),t=t); lanyard(c,"nikow",960,y,1.14)
@shot("j4b")
def _(c,t,d): clinic(c,t,box=0,chart=0,clk=0); seat(c,960,900,1.5,hexc("F2B632")); u=e(t,d*.15,d*.35); (seated(c,"nikom",960,880,1.0,mood="worried",look=(-.3,.05),t=t) if u<.5 else seated(c,"niko",960,880,1.30,mood="worried",look=(-.3,-.15),t=t))
@shot("end")
def _(c,t,d):
    grad(c,hexc("22304E"),hexc("14213D"),0,H); Tt(c,"WATCH THIS ONE NEXT",960,190,110); rrect(c,560,560,800,450,20); fillstroke(c,hexc("1B2338"),8); T(c,"SUBSCRIBE",300,850,64,LUCK2); circle(c,300,640,130,hexc("1B2338"),INK,8); b=10*math.sin(t*4); K.line(c,[(960,260+b),(960,470+b)],26,LUCK2); K.line(c,[(890,400+b),(960,480+b),(1030,400+b)],26,LUCK2)
