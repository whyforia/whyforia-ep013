"""Props and places for ep. 013 (OFF DUTY): Niko, his mother, the clinic, the school, and the stone (the word he doesn't pass on)."""
import math, random
import people08 as P8, kit02 as K2
from office import *
from office import P, K, D, TAU, hx, line, circle, ellipse, outline
_mum=dict(D["maya40"], age=30, skin="E9BF9B", hair="3A241C", brow="3A241C", hair_style="bob", hair_back=True, lips="B4505A", shoes="4A3036", h=1060)
_nm=dict(D["dan40"], age=41, skin="E9BF9B", hair="2E1E18", brow="2E1E18", hair_style="mid", hood=None, pants="33405E", shoes="3A2E28", stubble=True)
D.update({
 "niko": dict(D["leo7"], age=9, skin="E9BF9B", hair="2E1E18", brow="2E1E18", shirt="F2B632", pants="3E5C8A", shoes="C2453A", h=840),
 "niko6": dict(D["leo5"], age=6, skin="E9BF9B", hair="2E1E18", brow="2E1E18", shirt="F2B632", pants="3E5C8A", shoes="C2453A", h=700),
 "nikop": dict(D["leo7"], age=9, skin="E9BF9B", hair="2E1E18", brow="2E1E18", shirt="7FA6D9", pants="7FA6D9", shoes="E9BF9B", h=840),
 "mum": dict(_mum, shirt="6FA08E", coat=None, pants="4A5468"),
 "mumw": dict(_mum, shirt="F3EBDD", coat="4F8F8A", pants="4A5468"),
 "mumc": dict(_mum, shirt="F3EBDD", coat="C2453A", pants="3A3F55"),
 "mumg": dict(_mum, shirt="BFDDE8", coat=None, pants="E9BF9B", shoes="F3EBDD"),
 "mumo": dict(D["mom"], age=73, skin="E9C3A4", hair="D3D3D8", brow="BDBDC4", hair_style="bob", shirt="F3EBDD", coat="C2453A", pants="3A3F55", shoes="4A3036", h=1010),
 "nikom": dict(_nm, shirt="2F5E7E", coat=None),
 "nikow": dict(_nm, shirt="F3EBDD", coat="2F4A66"),
 "doc": dict(D["dan50"], age=54, skin="F0CDB2", hair="8A8580", brow="6B655E", hair_style="mid", hood=None, shirt="9CC3DD", coat="FFFFFF", pants="4A5468", shoes="2E2A3A", stubble=False),
 "doc2": dict(D["maya40"], age=39, skin="8D5A3B", hair="1E1410", brow="1E1410", shirt="9CD6C4", coat="FFFFFF", pants="3A4468", lips="8E3E46"),
 "interp": dict(D["maya40"], age=36, skin="F0CDB2", hair="A8642E", brow="7A4A26", hair_style="bob", shirt="F6E3B0", coat="5E7C5A", pants="3A4468"),
 "teach": dict(D["maya40"], age=46, skin="F3D2B8", hair="9A7A4A", brow="7A5A32", hair_style="bun", glasses=True, shirt="F6F1E4", coat="7A5A8A", pants="5A4E6E", h=1070),
 "clerk": dict(D["greg"], age=47, coat="4B5A6E"),
 "kidb": dict(D["leo7"], age=9, skin="8D5A3B", hair="1E1410", brow="1E1410", shirt="7CC6A4", h=830),
 "kidc": dict(D["leo7"], age=9, skin="F3D2B8", hair="C98A3E", brow="8A5A26", shirt="E0607E", h=820)})
for _k in ("niko","niko6","nikop","mum","mumw","mumc","mumg","mumo","nikom","nikow","doc","doc2","interp","teach","clerk","kidb","kidc"): SKIN[_k]=hx(D[_k]["skin"])
STONE=hexc("2A2B3E")
_person=person
def person(c,key,x,y,s,**kw):
    """the hospital gown reaches below the knee: drawn over the legs, never over the hands"""
    _person(c,key,x,y,s,**kw)
    if key=="mumg" and not kw.get("nogown"):
        h=D[key]["h"]; c.save(); c.translate(x,y); c.scale(s,s); a,b=-h*.445,-h*.17; c.new_path(); c.move_to(-112,a); c.line_to(112,a); c.curve_to(118,a+90,134,b-60,140,b); c.curve_to(60,b+16,-60,b+16,-140,b); c.curve_to(-134,b-60,-118,a+90,-112,a); c.close_path(); fillstroke(c,hexc("BFDDE8"),7); c.rectangle(-108,a-8,216,16); rgba(c,hexc("BFDDE8")); c.fill(); [line(c,q,a+40,q*1.12,b-20,hexc("A3C8D6"),6) for q in(-52,52)]; c.restore()
def hs_(key): return .82 if D[key]["age"]<12 else 1.
def heady(key,feet,s): return feet+(-D[key]["h"]+135*hs_(key))*s
def topy(key,feet,s): return feet+(-D[key]["h"]+285*hs_(key))*s
def stone(c,x,y,s=1.,t=0.):
    """the word nobody else has heard: a dark, heavy stone"""
    c.save(); c.translate(x,y); c.scale(s,s); c.new_path(); c.move_to(-104,30); c.curve_to(-120,-40,-70,-92,-6,-90); c.curve_to(64,-96,116,-46,108,22); c.curve_to(104,82,46,92,-10,88); c.curve_to(-64,90,-98,74,-104,30); c.close_path(); fillstroke(c,STONE,10)
    c.new_path(); c.move_to(-60,-34); c.curve_to(-34,-62,2,-66,30,-60); rgba(c,hexc("6B6E92")); c.set_line_width(10); c.stroke(); circle(c,44,30,9,hexc("44466A")); circle(c,-30,44,6,hexc("44466A")); c.restore()
def holding(c,key,x,feet,s,fn,mood="flat",look=(0,0),t=0.,talk=False,dy=0,dx=60,obj=0):
    """both hands closed on something in front of the chest; fn(c,x,y) draws it"""
    person(c,key,x,feet,s,pose="hold",mood=mood,look=look,t=t,talk=talk); y=topy(key,feet,s)+200*s+dy; fn(c,x,y); r=(20 if hs_(key)<1 else 25)*s; [circle(c,x+q*dx*s,topy(key,feet,s)+200*s,r*1.05,SKIN[key],INK,6*s) for q in(-1,1)]
def squig(c,x,y,w,t=0.,col=CORAL,seed=1,rows=1,z=1.):
    """their language: we never name it, so it is drawn as little signs"""
    r=random.Random(seed)
    for j in range(rows):
        xx=x+(j%2)*26*z
        while xx<x+w-(40*z if j<rows-1 else r.random()*w*.35):
            k=r.randrange(6); yy=y+j*64*z+4*math.sin(t*3+xx*.02); q=20*z; lw=8*z
            if k==0: c.new_path(); c.arc(xx,yy,q*.8,0,4.6)
            elif k==1: c.new_path(); c.move_to(xx-q,yy+q); c.line_to(xx,yy-q); c.line_to(xx+q,yy+q)
            elif k==2: c.new_path(); c.move_to(xx-q,yy); c.curve_to(xx-q,yy-2*q,xx+q,yy+2*q,xx+q,yy)
            elif k==3: c.new_path(); c.move_to(xx,yy-q); c.line_to(xx,yy+q); c.move_to(xx-q*.8,yy-q*.2); c.line_to(xx+q*.8,yy-q*.2)
            elif k==4: c.new_path(); c.arc(xx,yy,q*.8,math.pi,TAU); c.move_to(xx,yy-q*.8); c.line_to(xx,yy+q)
            else: c.new_path(); c.move_to(xx-q*.8,yy-q*.8); c.line_to(xx+q*.8,yy-q*.8); c.line_to(xx-q*.8,yy+q*.8); c.line_to(xx+q*.8,yy+q*.8)
            rgba(c,col); c.set_line_width(lw); c.set_line_cap(1); c.set_line_join(1); c.stroke(); xx+=(54+r.random()*14)*z
def ours(c,x,y,w=420,h=140,t=0.,tail=-1,seed=1,rows=1,col=CORAL): K2.bubble(c,x,y,w,h,WHITE,tail,lw=9); squig(c,x-w/2+56,y-(rows-1)*32,w-96,t,col,seed,rows)
def grey(c,x,y,w=420,h=140,t=0.,tail=-1,n=3): K2.bubble(c,x,y,w,h,hexc("E3E8EF"),tail,lw=9); [ (rrect(c,x-w/2+46+i*(w-92)/n,y-14,(w-92)/n-18,28,12),rgba(c,hexc("8A93A8")),c.fill()) for i in range(n)]
def seat(c,x,y,s=1.,col=hexc("4F8F8A")): c.save(); c.translate(x,y); c.scale(s,s); [line(c,q*70,-120,q*70,-10,INK,16) for q in(-1,1)]; rrect(c,-120,-330,240,230,26); fillstroke(c,col,10); rrect(c,-140,-26,280,50,18); fillstroke(c,mix(col,INK,.15),10); [line(c,q*108,24,q*108,300,INK,18) for q in(-1,1)]; c.restore()
def xray(c,x,y,s=1.,t=0.,shadow=1.,on=1.):
    """a light box with a chest picture; the shadow is one pale spot"""
    c.save(); c.translate(x,y); c.scale(s,s); on and glowc(c,0,0,520,hexc("BFE4FF"),.35); rrect(c,-240,-270,480,540,14); fillstroke(c,hexc("DDE7F0"),12); rrect(c,-206,-236,412,472,6); fillstroke(c,hexc("16243E"),8)
    for q in(-1,1): c.new_path(); c.move_to(q*34,-170); c.curve_to(q*120,-200,q*176,-40,q*166,130); c.curve_to(q*120,160,q*60,130,q*40,110); c.close_path(); rgba(c,hexc("2E4A72")); c.fill()
    [ (c.new_path(),c.move_to(q*20,-150+i*52),c.curve_to(q*100,-196+i*52,q*180,-140+i*52,q*172,-84+i*52),rgba(c,hexc("9FC4E2"),.8),c.set_line_width(12),c.stroke()) for q in(-1,1) for i in range(5)]; [ (rrect(c,-18,-200+i*44,36,32,8),rgba(c,hexc("B9D6EC")),c.fill()) for i in range(9)]
    if shadow: k=1+.06*math.sin(t*3); circle(c,96,-10,34*k,hexc("F4FAFF")); circle(c,96,-10,58*k,hexc("F4FAFF")) if 0 else None; c.new_path(); c.arc(96,-10,64,0,TAU); rgba(c,CORAL,shadow); c.set_line_width(9); c.stroke()
    c.restore()
def clockw(c,x,y,r,h,m): circle(c,x,y,r,WHITE,INK,10); a=-math.pi/2+TAU*(h+m/60)/12; b=-math.pi/2+TAU*m/60; line(c,x,y,x+r*.5*math.cos(a),y+r*.5*math.sin(a),INK,11); line(c,x,y,x+r*.74*math.cos(b),y+r*.74*math.sin(b),INK,8); circle(c,x,y,8,CORAL)
def eyechart(c,x,y,s=1.): c.save(); c.translate(x,y); c.scale(s,s); rrect(c,-100,-150,200,300,6); fillstroke(c,WHITE,9); [T(c,a,0,-86+i*62+z*.2,z,INK,**BN) for i,(a,z) in enumerate((("E",90),("F P",62),("T O Z",44),("L P E D",30)))]; c.restore()
def clinic(c,t,box=1,chart=1,clk=1,shadow=1.):
    wall(c,hexc("CFE3DC"),hexc("D9EAE4")); floor(c,hexc("8FA39E")); c.rectangle(0,690,W,18); rgba(c,hexc("6FA08E")); c.fill(); box and xray(c,380,330,.86,t,shadow); chart and eyechart(c,1680,320); clk and clockw(c,1080,150,70,4,10)
def consult(c,t,dm="flat",nm="flat",mm="smile",dl=(.5,.1),nl=(-.5,-.2),ml=(-.4,.2),who=None,shadow=1.,ncol=None):
    """the room: the doctor at his desk, two chairs, the boy in the middle"""
    clinic(c,t,clk=0,chart=0,shadow=shadow); person(c,"doc",640,1230,.88,mood=dm,look=dl,t=t,talk=who=="d"); desk(c,800,hexc("B98A5A"),-20,860); rrect(c,300,770,240,32,6); fillstroke(c,WHITE,8); mug(c,760,802,.8,hexc("9CC3DD"),True,t)
    seat(c,1130,860,.8); seated(c,"niko",1130,846,.82,mood=nm,look=nl,t=t,talk=who=="n"); seat(c,1530,850,.95,hexc("4F8F8A")); seated(c,"mumc",1530,836,.84,mood=mm,look=ml,t=t,talk=who=="m")
def corridor(c,t,a="D6E4EC",stripe="F2B632"):
    wall(c,hexc(a),mix(hexc(a),WHITE,.3)); floor(c,hexc("A9B4BE")); c.rectangle(0,640,W,34); rgba(c,hexc(stripe)); c.fill()
    for x in(120,1420): rrect(c,x,230,330,630,8); fillstroke(c,hexc("8FB0C4"),11); rrect(c,x+90,300,150,190,8); fillstroke(c,hexc("EAF4FA"),8); circle(c,x+290,590,14,hexc("C9D1E0"),INK,6)
    [ (rrect(c,740+i*0,30,440,26,10),fillstroke(c,hexc("FFF7DC"),7)) for i in range(1)]
def classroom(c,t,s="",door=False):
    wall(c,hexc("F3DFB0"),hexc("F7E7C2")); floor(c,hexc("B98A5A")); rrect(c,360,110,1200,430,10); fillstroke(c,hexc("2F6B55"),16); s and T(c,s,960,212,92,WHITE,**BN); [ (rrect(c,q,140,150,180,4),fillstroke(c,hexc(k),7)) for q,k in((110,"FF9F7A"),(1660,"8FC7E8"))]; [circle(c,q,230,34,hexc("FFF6E5"),INK,6) for q in(185,1735)]
def flat(c,t,night=True):
    """their two rooms: small kitchen, one lamp"""
    kitchen(c,t,night=night)
def kphone(c,x,y,s=1.): c.save(); c.translate(x,y); c.scale(s,s); rrect(c,-70,-120,140,240,18); fillstroke(c,hexc("E9DCC0"),9); [circle(c,-34+(i%3)*34,10+(i//3)*30,9,INK) for i in range(9)]; c.restore()
def envelope(c,x,y,s=1.,rot=0.,red=False,stamp=""): c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); rrect(c,-190,-120,380,240,8); fillstroke(c,WHITE,10); c.new_path(); c.move_to(-186,-114); c.line_to(0,30); c.line_to(186,-114); outline(c,9); c.stroke(); stamp and (rrect(c,-140,20,280,76,8),fillstroke(c,WHITE,6),T(c,stamp,0,80,66,CORAL if red else NAV_,**BN)); c.restore()
def sheet(c,x,y,w,h,lines=5,rot=0.): c.save(); c.translate(x,y); c.rotate(rot); rrect(c,-w/2,-h/2,w,h,8); fillstroke(c,WHITE,11); [line(c,-w/2+50,-h/2+90+i*58,w/2-50-(i*83)%160,-h/2+90+i*58,hexc("B9C4D2"),14) for i in range(lines)]; c.restore()
def dictionary(c,t,u=1.,hot=True):
    """the school dictionary, wide open"""
    grad(c,hexc("C08A5A"),hexc("8A5A3A"),0,H); rrect(c,250,130,1420,830,20); fillstroke(c,hexc("8E3E46"),14); [ (rrect(c,q,160,680,770,8),fillstroke(c,hexc("FFFBEA"),9)) for q in(280,960)]; W_=("BIOGRAPHY","BIOLOGY","BIOPSY","BIRD","BIRTHDAY")
    for i,w in enumerate(W_):
        y=250+i*140; h=hot and i==2
        if h and u>0: rrect(c,300,y-72,640*u,100,8); rgba(c,hexc("FFE066")); c.fill()
        T(c,w,320,y,80 if h else 64,CORAL if h else NAV_,al="left",**BN); [line(c,320,y+38+j*0,880-(i*97)%200,y+38,hexc("B9C4D2"),10) for j in range(1)]
    [line(c,1010,240+i*74,1580-(i*131)%220,240+i*74,hexc("C9D1DC"),12) for i in range(9)]
def coat(c,x,y,s=1.): c.save(); c.translate(x,y); c.scale(s,s); line(c,0,-250,0,-200,INK,12); c.new_path(); c.move_to(-60,-200); c.line_to(60,-200); c.line_to(150,-130); c.line_to(170,120); c.line_to(110,120); c.line_to(100,-40); c.line_to(120,330); c.line_to(-120,330); c.line_to(-100,-40); c.line_to(-110,120); c.line_to(-170,120); c.line_to(-150,-130); c.close_path(); fillstroke(c,hexc("C2453A"),12); line(c,0,-196,0,326,mix(hexc("C2453A"),INK,.3),8); [circle(c,-26,-90+i*110,13,SUN,INK,5) for i in range(4)]; c.restore()
def cake(c,x,y,s=1.,left=1.,t=0.):
    """cake with one candle; `left` = how much of it is still there"""
    c.save(); c.translate(x,y); c.scale(s,s); ellipse(c,0,0,270,34,WHITE,INK,9); w=440*left; c.save(); c.rectangle(-220,-260,w,300); c.clip(); rrect(c,-220,-170,440,170,18); fillstroke(c,hexc("E9A86A"),10); rrect(c,-226,-186,452,70,26); fillstroke(c,hexc("FFF1DC"),10); c.restore(); left<1 and left>0 and line(c,-220+w,-178,-220+w,-6,INK,9)
    if left>.9: line(c,0,-186,0,-246,CORAL,14); ellipse(c,0,-268+2*math.sin(t*9),11,20,SUN,INK,5)
    c.restore()
def paperform(c,t,tick_=0.,pen=True):
    rrect(c,430,70,1060,1100,14); fillstroke(c,WHITE,13); T(c,"DOES THE PATIENT UNDERSTAND",960,250,92,NAV_,**BN); T(c,"WHAT WILL HAPPEN TODAY?",960,350,92,NAV_,**BN); rrect(c,560,450,190,190,12); fillstroke(c,hexc("FFFBEA"),13); T(c,"YES",800,595,130,NAV_,al="left",**BN); [line(c,560,740+i*70,1360-(i*120)%260,740+i*70,hexc("C9D1DC"),13) for i in range(4)]
def penfist(c,x,y,s=1.,key="niko"): c.save(); c.translate(x,y); c.scale(s,s); c.rotate(-.5); rrect(c,-13,-40,26,330,8); fillstroke(c,CORAL,9); c.new_path(); c.move_to(-13,-38); c.line_to(0,-78); c.line_to(13,-38); c.close_path(); fillstroke(c,INK,5); c.restore(); c.save(); c.translate(x,y); c.scale(s,s); rrect(c,130,150,1100,150,60); fillstroke(c,hexc(D[key]["shirt"]),11); rrect(c,40,120,170,150,60); fillstroke(c,SKIN[key],11); [rrect(c,20,120+i*44,104,46,22) or fillstroke(c,SKIN[key],9) for i in range(3)]; c.restore()
def lanyard(c,key,x,feet,s): y=topy(key,feet,s); [line(c,x+q*52*s,y+4*s,x,y+190*s,INK,15*s) or line(c,x+q*52*s,y+4*s,x,y+190*s,SUN,8*s) for q in(-1,1)]; rrect(c,x-58*s,y+184*s,116*s,86*s,8); fillstroke(c,WHITE,8*s); T(c,"INTERPRETER",x,y+240*s,25*s,NAV_,**BN)
def waiting(c,t,n=11):
    corridor(c,t,"E3DCCB","6FA08E"); ks=("quarry","whisp","dano","pell","teach","kidc","clerk","helen","frank","interp","sam24")
    for i,k in enumerate(ks[:n]): x=110+i*170; seat(c,x,820,.62,hexc("4F8F8A")); seated(c,k,x,812,.56,mood=("flat","sad","flat","worried")[i%4],look=(-.1+.1*(i%3),.1),t=t+i)
