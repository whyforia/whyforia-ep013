"""Props and places for ep. 012 (TEN DAYS): the heating company's phone room, Joan, Sunny the trainee, the callers and their kitchens."""
import math, random
import people08 as P8
from home import *
from home import P, K, D, TAU, hx, line, circle, ellipse, outline
D.update({
 "joan": dict(D["mom"], age=58, hair_style="bob", skin="EFC7A9", hair="B06A48", brow="8A5236", shirt="F3EBDD", coat="2F6E86", pants="3A4468", shoes="2E2A3A", lips="B5545E"),
 "joanw": dict(D["mom"], age=58, hair_style="bob", skin="EFC7A9", hair="B06A48", brow="8A5236", shirt="F3EBDD", coat="A8483C", pants="3A4468", shoes="2E2A3A", lips="B5545E"),
 "dano": dict(D["dan24"], age=24, shirt="4F7CAC", hood=None, coat=None),
 "danoc": dict(D["dan24"], age=24, shirt="4F7CAC", hood=None, coat="3A4A5E"),
 "greg": dict(D["dan40"], age=43, hair="2B2420", brow="2B2420", hair_style="mid", shirt="FFFFFF", hood=None, coat="4E5D8A", pants="2F3A56", shoes="1E2230", stubble=False),
 "pell": dict(D["mom"], age=84, hair_style="bun", hair="F1F1F4", brow="DADAE0", shirt="C98AA8", pants="5A4E6E", shoes="6A4A5A"),
 "pellc": dict(D["mom"], age=84, hair_style="bun", hair="F1F1F4", brow="DADAE0", shirt="C98AA8", coat="4B5A6E", pants="5A4E6E", shoes="6A4A5A"),
 "quarry": dict(D["dad"], age=70, hair="CFCFD2", brow="8A8A90", hair_style="old", shirt="B5653A", pants="4A5468", shoes="3A2E28", stubble=True),
 "whisp": dict(D["maya24"], age=26, skin="8D5A3B", hair="1E1410", brow="1E1410", shirt="B9A6E8", coat=None, pants="3A3A5E"),
 "teller": dict(D["maya40"], age=49, skin="E8B994", hair="2E2A2E", brow="2E2A2E", shirt="FFFFFF", coat="3E4A5E", pants="3E4A5E", shoes="1E2230"),
 "boss": dict(D["mom"], age=60, hair="8A8F98", shirt="FFFFFF", coat="3A3F55", pants="3A3F55")})
for _k in ("joan","joanw","dano","danoc","greg","pell","pellc","quarry","whisp","teller","boss"): SKIN[_k]=hx(D[_k]["skin"])
BN=dict(face="Bebas Neue",bold=False)
SUN=hexc("FFC93C"); NAV_=hexc("22304E"); NOTE=hexc("FFD84D")
def e(t,a,b): return ease_in_out(clamp((t-a)/max(.01,b-a)))
def hd(key,feet,s): return feet+(-D[key]["h"]+135)*s
def face(c,key,t,mood,look=(0,0),y=1500,s=1.25,x=960,talk=False,pose="stand",**kw): person(c,key,x,y,s,mood=mood,look=look,t=t,talk=talk,pose=pose,**kw)
def sm(c,t,x,y,s=1.,talk=False,mood="smile",on=1.,rot=0.):
    """Sunny: a round white speaker with a ring of light and two dots for eyes, on a little foot"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); rrect(c,-70,-34,140,34,14); fillstroke(c,hexc("C9D1E0"),8); rrect(c,-22,-70,44,44,8); fillstroke(c,hexc("C9D1E0"),7)
    if on>0: glowc(c,0,-190,260,SUN,.30*on+.10*on*math.sin(t*3))
    circle(c,0,-190,128,hexc("F4F6FA"),INK,11); circle(c,0,-190,96,hexc("1E2A4A"),INK,7); w=9+(5*abs(math.sin(t*11)) if talk else 1.5*math.sin(t*2.5)); K.outline
    c.new_path(); c.arc(0,-190,112,0,TAU); rgba(c,mix(hexc("6E7A9E"),SUN,on)); c.set_line_width(w); c.stroke()
    bl=(t%3.7)<.12; col=mix(hexc("6E7A9E"),hexc("FFE9A8"),on)
    for q in(-1,1): (line(c,q*34-12,-204,q*34+12,-204,col,7) if bl else circle(c,q*34,-204,12,col))
    if talk: ellipse(c,0,-160,20,6+13*abs(math.sin(t*10)),col)
    elif mood=="smile": c.new_path(); c.arc(0,-178,30,.35,math.pi-.35); rgba(c,col); c.set_line_width(8); c.stroke()
    elif mood=="load": [circle(c,(i-1)*24,-158,6+4*max(0,math.sin(t*6-i)),col) for i in range(3)]
    else: line(c,-22,-158,22,-158,col,8)
    c.restore()
def deskphone(c,x,y,s=1.,ring=0.,t=0.,off=False,col=hexc("3A4468")):
    c.save(); c.translate(x,y); c.scale(s,s); j=(4*math.sin(t*46)*ring); c.new_path(); c.move_to(-120,0); c.line_to(-96,-86); c.line_to(96,-86); c.line_to(120,0); c.close_path(); fillstroke(c,col,9); [rrect(c,-44+(i%3)*32,-70+(i//3)*18,22,12,3) or fillstroke(c,hexc("DDE3EA"),3) for i in range(9)]
    if not off: c.translate(j,-abs(j)); rrect(c,-134,-124,268,42,20); fillstroke(c,mix(col,INK,.2),9); [ (rrect(c,q-34,-112,68,46,12),fillstroke(c,mix(col,INK,.2),8)) for q in(-104,104)]
    if ring>0: [ (line(c,q*(160+i*26),-150+i*16,q*(178+i*26),-190+i*6,CORAL,10)) for q in(-1,1) for i in range(2)]
    c.restore()
def handset(c,x,y,s,rot=0.,col=hexc("3A4468")): c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); rrect(c,-24,-120,48,240,22); fillstroke(c,col,9); [ (rrect(c,-54,q-34,76,68,20),fillstroke(c,col,9)) for q in(-104,104)]; c.restore()
def headset(c,key,x,feet,s):
    """band over the hair, one cushion on the ear, the microphone by the cheek"""
    y=hd(key,feet,s); c.save(); c.translate(x,y); c.scale(s,s); c.new_path(); c.arc(0,4,136,math.pi*1.04,math.pi*1.96); outline(c,24); c.stroke(); c.new_path(); c.arc(0,4,136,math.pi*1.04,math.pi*1.96); rgba(c,hexc("4A5578")); c.set_line_width(13); c.stroke()
    [ (rrect(c,q*126-26,-34,52,84,22),fillstroke(c,hexc("2B3350"),8)) for q in(-1,1)]; c.new_path(); c.move_to(124,44); c.curve_to(118,104,86,118,54,110); outline(c,14); c.stroke(); c.new_path(); c.move_to(124,44); c.curve_to(118,104,86,118,54,110); rgba(c,hexc("4A5578")); c.set_line_width(7); c.stroke(); ellipse(c,46,108,17,12,hexc("2B3350"),INK,5); c.restore()
def onphone(c,key,x,feet,s,t,mood="flat",look=(0,0),talk=False,side=1,col=hexc("3A4468")):
    """somebody with a receiver at the ear: the hand closes round its middle"""
    p=D[key]; person(c,key,x,feet,s,mood=mood,look=look,t=t,talk=talk,arms=((side<0) is False,(side>0) is False)); y=hd(key,feet,s); sh=(126 if p.get("female") else 150)-14; top=feet+(-p["h"]+319)*s; hx_,hy_=x+side*150*s,y+42*s
    handset(c,x+side*136*s,y+30*s,.92*s,-side*.14,col); P8.arm(c,x+side*sh*s,top,hx_,hy_,hexc(p.get("coat") or p["shirt"]),46*s,side,SKIN[key],hand=False,elbow=(x+side*(sh+120)*s,top+120*s),ol=6*s); circle(c,hx_,hy_,30*s,SKIN[key],INK,7*s); [line(c,hx_-18*s,hy_+k*s,hx_+18*s,hy_+k*s,INK,4*s) for k in(-9,6)]
def desk(c,y=770,col=hexc("C08A5A"),x0=0,x1=W): c.rectangle(x0-10,y,x1-x0+20,46); fillstroke(c,mix(col,WHITE,.18),9); c.rectangle(x0-10,y+46,x1-x0+20,H-y); fillstroke(c,col,8); [line(c,q,y+54,q,H,mix(col,INK,.2),6) for q in range(int(x0)+240,int(x1),480)]
def monitor(c,x,y,s=1.,draw=None,t=0.):
    """a screen seen from the front, on its stand; (x,y) = desk level"""
    c.save(); c.translate(x,y); c.scale(s,s); rrect(c,-60,-90,120,90,6); fillstroke(c,hexc("8A93A8"),8); rrect(c,-110,-22,220,24,8); fillstroke(c,hexc("8A93A8"),8); rrect(c,-290,-470,580,390,16); fillstroke(c,hexc("22263A"),10); c.save(); c.rectangle(-268,-448,536,346); c.clip(); (draw or crm)(c,-268,-448,536,346,t); c.restore(); c.restore()
def crm(c,x,y,w,h,t,rows=None): c.rectangle(x,y,w,h); rgba(c,hexc("F1F5FA")); c.fill(); c.rectangle(x,y,w,58); rgba(c,hexc("2F6E86")); c.fill(); T(c,"HARBOR HEATING",x+22,y+44,38,WHITE,al="left",**BN); [ (rrect(c,x+20,y+78+i*50,w-40,38,6),rgba(c,hexc("DCE5EE" if (i+int(t*.7))%5 else "FFE3A8")),c.fill(),circle(c,x+44,y+97+i*50,9,CORAL if (i*3)%4==0 else MINT),line(c,x+68,y+97+i*50,x+68+120+(i*53)%170,y+97+i*50,hexc("8A97AE"),10)) for i in range(6)]
def office(c,t,snow=1,cold=False,win=True,posts_=True):
    wall(c,hexc("BFD0D6") if not cold else hexc("8FA0B4"),hexc("C9D8DD") if not cold else hexc("99A9BC"),fy=860); floor(c,hexc("8A7466"))
    if win: window(c,t,1360,130,400,360,sky="grey"); c.save(); c.rectangle(1360,130,400,360); c.clip(); snow and snowwin(c,t,26,1360,1760,490); c.restore(); line(c,1560,130,1560,490,WOOD,11); line(c,1360,310,1760,310,WOOD,11)
    if posts_: rrect(c,150,120,470,290,8); fillstroke(c,hexc("C9A06A"),12); [ (rrect(c,186+(i%4)*104,150+(i//4)*120,80,86,4),fillstroke(c,hexc(q),5),line(c,198+(i%4)*104,180+(i//4)*120,248+(i%4)*104,180+(i//4)*120,INK,4,), line(c,198+(i%4)*104,200+(i//4)*120,236+(i%4)*104,200+(i//4)*120,INK,4)) for i,q in enumerate(("FFE066","FF9F80","9FE0C8","F6F1E4","BFD8FF","FFE066","F6F1E4","FF9F80"))]
def joandesk(c,t,mood="flat",look=(0,0),talk=False,sun=True,st=False,smo="smile",dan=None,dl=(0,0),dt=False,jx=640,plant=True,phone=True,key="joan",hs=True,snow=1):
    """the standard view: Joan behind her desk, the phone, Sunny next to it, Dan at the next desk when he is there"""
    office(c,t,snow)
    if dan: person(c,"dano",1560,1230,.86,mood=dan,look=dl,t=t,talk=dt)
    person(c,key,jx,1210,.92,mood=mood,look=look,t=t,talk=talk); hs and headset(c,key,jx,1210,.92); desk(c); phone and deskphone(c,jx-330,772,.95); mug(c,jx+230,772,1.0,CORAL,True,t)
    if plant: pot(c,130,772,.8,t)
    if sun: sm(c,t,jx+430,772,.86,st,smo)
    if dan: monitor(c,1690,772,.56,t=t)
def pot(c,x,y,s=1.,t=0.): c.save(); c.translate(x,y); c.scale(s,s); [ (c.new_path(),c.move_to(0,-86),c.curve_to(q*30,-150,q*80,-170,q*110+4*math.sin(t+q),-230),c.curve_to(q*40,-210,q*4,-160,0,-86),fillstroke(c,hexc("5E9E5A"),8)) for q in(-1,-.3,.5,1.1)]; c.new_path(); c.move_to(-56,-92); c.line_to(56,-92); c.line_to(42,0); c.line_to(-42,0); c.close_path(); fillstroke(c,CORAL,9); c.restore()
def boiler(c,x,y,s=1.,light=MINT,t=0.,frost=0.,shake=0.,pipes=True):
    """the wall boiler: white box, window with a flame, gauge, one light, two pipes; (x,y) = bottom middle"""
    c.save(); c.translate(x+shake*4*math.sin(t*50),y); c.scale(s,s); pipes and [ (line(c,q,0,q,300,INK,34),line(c,q,0,q,300,hexc("C98A5A"),20)) for q in(-90,90)]; rrect(c,-200,-560,400,560,22); fillstroke(c,hexc("F1F3F6"),12); rrect(c,-110,-230,220,120,14); fillstroke(c,hexc("22263A"),9)
    if light!=CORAL: [ (c.new_path(),c.move_to(q-22,-124),c.curve_to(q-26,-170,q-6,-172,q+3*math.sin(t*9+q),-206),c.curve_to(q+8,-172,q+26,-168,q+22,-124),c.close_path(),rgba(c,hexc("5BC0FF")),c.fill()) for q in(-60,0,60)]
    circle(c,0,-400,76,WHITE,INK,10); a=2.4+(1.9 if light!=CORAL else .2)+.05*math.sin(t*7); line(c,0,-400,56*math.cos(a),-400+56*math.sin(a),CORAL,9); circle(c,0,-400,10,INK); circle(c,140,-60,17,light,INK,7); glowc(c,140,-60,70,light,.5+.3*math.sin(t*6)); line(c,-200,-280,200,-280,hexc("C9D1DC"),8)
    c.restore()
def notebook(c,x,y,s=1.,rot=0.,open_=False,page="",lines=5,t=0.,u=1.):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    if not open_: rrect(c,-150,-200,300,400,14); fillstroke(c,NOTE,12); c.rectangle(-150,-200,44,400); rgba(c,mix(NOTE,INK,.22)); c.fill(); rrect(c,-150,-200,300,400,14); outline(c,12); c.stroke(); rrect(c,-60,-110,170,90,6); fillstroke(c,WHITE,7); line(c,-40,-78,86,-78,INK,6); line(c,-40,-52,50,-52,INK,6)
    else:
        rrect(c,-430,-270,860,540,16); fillstroke(c,mix(NOTE,INK,.12),12); [ (rrect(c,q,-250,405,500,8),fillstroke(c,hexc("FFFBEA"),8)) for q in(-412,7)]
        for q in(0,1):
            for i in range(lines):
                k=clamp(u*2*lines-(q*lines+i)); w=300-(i*67+q*41)%120
                if k>0: K.line(c,[(-380+q*420+w*k*j/14,-180+i*78+7*math.sin(j*1.9+i)) for j in range(15)],7,hexc("2F4A8A"))
        page and T(c,page,372,226,44,hexc("8A8F98"),**BN)
    c.restore()
def say(c,x,y,s,size=70,w=None,h=130,col=WHITE,tail=-1,tc=INK,rot=0.): c.save(); c.translate(x,y); c.rotate(rot); c.select_font_face("Bebas Neue"); c.set_font_size(size); w=w or c.text_extents(s).width+110; K2.bubble(c,0,0,w,h,col,tail,lw=9); T(c,s,0,size*.36,size,tc,**BN); c.restore()
import kit02 as K2
def ticks(c,x,y,s,k=1.,col=MINT): circle(c,x,y,110*s,col,INK,12*s); K.line(c,[(x-46*s,y+4*s),(x-12*s,y+40*s),(x+50*s,y-38*s)],24*s,WHITE) if k>.5 else None
def pellk(c,t,cold=False,boil=True):
    """Mrs. Pell's kitchen: tiles, a small window, the best boiler in the county"""
    kitchen(c,t,night=False); boil and boiler(c,1570,610,.80,MINT,t)
def cloudy(c,t,a="2B3A66",b="6E80A8"): grad(c,hexc(a),hexc(b),0,H)
def dayno(c,t,n,x=960,y=560,col=SUN,sub=None):
    k=1+.25*(1-e(t,0,.35)); c.save(); c.translate(x,y); c.scale(k,k); rrect(c,-250,-300,500,560,26); fillstroke(c,WHITE,14); c.rectangle(-243,-293,486,120); rgba(c,CORAL); c.fill(); line(c,-250,-172,250,-172,INK,12); T(c,"DAY",0,-196,110,WHITE,**BN); T(c,str(n),0,190,380,INK,**BN); [ (rrect(c,q-14,-340,28,80,12),fillstroke(c,hexc("8A93A8"),8)) for q in(-140,140)]; c.restore(); sub and T(c,sub,x,y+390,96,WHITE,**BN)
def people_grid(c,n,cols,x,y,dx,dy,r,colf):
    for i in range(n): a,b=x+(i%cols)*dx,y+(i//cols)*dy; col=colf(i); circle(c,a,b-r*.9,r*.62,col); c.new_path(); c.arc(a,b+r*.9,r*1.05,math.pi,0); c.close_path(); rgba(c,col); c.fill()
def snowtown(c,t,y=860,storm=0.):
    grad(c,hexc("1A2444") if storm else hexc("8FA3BE"),hexc("4A5A84") if storm else hexc("D9E3EC"),0,y); r=random.Random(4)
    for i in range(9): casa(c,t,120+i*215,y,.27+.05*((i*37)%3),wins=((.0 if storm else .6),(1 if i%2 else 0),1 if not storm or i%3 else 0,(i%3)/2),night=bool(storm),snow=1,col=hexc(("C9775A","8E9A6A","6E8FB0","B58A5A","9A7AA8")[i%5]),nr="")
    c.rectangle(0,y,W,H-y); rgba(c,hexc("EEF4FB") if not storm else hexc("A9B8D6")); c.fill(); line(c,0,y,W,y,INK,8); snowwin(c,t*(3 if storm else 1),190 if storm else 80)
    if storm: [line(c,(i*173+t*900)%2100-90,(i*97)%860,(i*173+t*900)%2100-190,(i*97)%860+22,WHITE,5) for i in range(26)]
def bank(c,x,y,s=1.): c.save(); c.translate(x,y); c.scale(s,s); rrect(c,-430,-470,860,470,4); fillstroke(c,hexc("E6DCC4"),12); c.new_path(); c.move_to(-480,-470); c.line_to(0,-690); c.line_to(480,-470); c.close_path(); fillstroke(c,hexc("D6C8A8"),12); [ (rrect(c,q-34,-420,68,390,6),fillstroke(c,WHITE,9)) for q in(-340,-180,180,340)]; rrect(c,-90,-300,180,300,6); fillstroke(c,hexc("4B5A6E"),10); T(c,"BANK",0,-510,110,INK,**BN); c.rectangle(-480,-30,960,34); fillstroke(c,hexc("C9BB98"),9); c.restore()
def boilroom(c,t,cold=False):
    """a plain corner with tiles: the boiler hangs here, no window behind it"""
    a=hexc("E3D6B8") if not cold else hexc("9FB0C6"); wall(c,a,mix(a,WHITE,.12)); floor(c,hexc("B98A5A") if not cold else hexc("7A7280")); [ (c.rectangle(i*120,560,120,300),rgba(c,hexc(("CFE0DE","DDEAE8")[(i)%2]) if not cold else hexc(("8FA6BC","9BB0C4")[i%2])),c.fill()) for i in range(17)]; [line(c,0,560+q*100,W,560+q*100,hexc("A9BDBB"),4) for q in range(3)]; line(c,0,558,W,558,INK,7); line(c,0,860,W,860,INK,8)
def flatbook(c,x,y,s,t,u,page=""):
    """the open notebook lying on a table, seen at an angle"""
    c.save(); c.translate(x,y); c.scale(s,s*.30); notebook(c,0,-270,1,0,True,page,t=t,u=u); c.restore()
