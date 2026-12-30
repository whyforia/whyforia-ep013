"""Miniaturile ep. 013. python3 thumbnails/make_ep013.py -> thumbnails/ep013/*.jpg"""
import sys,os,cairo; os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","graphics","motion")); sys.path.insert(0,'.')
from clinic import *
from clinic import P, K, D, hx, ellipse
def out(n,fn):
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,1920,1080); c=cairo.Context(s); fn(c); s.write_to_png("/tmp/th.png"); d=os.path.abspath("../../thumbnails/ep013"); os.makedirs(d,exist_ok=True); os.system(f"ffmpeg -v error -y -i /tmp/th.png -vf scale=1280:720:flags=lanczos -q:v 2 {d}/{n}.jpg")
def words(c,s,x,y,size,col=WHITE):
    c.select_font_face("Bebas Neue"); c.set_font_size(size); w=c.text_extents(s).width; c.move_to(x-w/2,y); c.text_path(s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(.03,.04,.08); c.set_line_width(size*.17); c.stroke_preserve(); c.set_source_rgb(*col); c.fill()
def room(c): grad(c,hexc("16243E"),hexc("3A5A7A"),0,H)
def tear(c,x,feet,s):
    y=heady("niko",feet,s); [ (c.new_path(),c.move_to(x+q*44*.82*s,y+4*s),c.curve_to(x+q*(44-16)*.82*s,y+44*s,x+q*(44+18)*.82*s,y+60*s,x+q*48*.82*s,y+72*s),c.curve_to(x+q*(44+30)*.82*s,y+60*s,x+q*(44+18)*.82*s,y+30*s,x+q*44*.82*s,y+4*s),fillstroke(c,hexc("BFE6FF"),6)) for q in(-1,1)]
def A(c):
    room(c); xray(c,300,330,1.05,.5); glowc(c,960,560,900,SUN,.30); person(c,"doc",420,1720,1.22,mood="worried",look=(.6,.3),t=.2); person(c,"mumc",1560,1650,1.26,mood="smile",look=(-.6,.3),t=.2); person(c,"niko",980,1760,1.85,mood="sad",look=(.55,-.15),t=.2); tear(c,980,1760,1.85); words(c,"TELL HER.",980,1050,250)
def B(c):
    room(c); glowc(c,760,560,1000,SUN,.35); person(c,"mumc",1500,1600,1.30,mood="smile",look=(-.6,.2),t=.2); holding(c,"niko",640,1560,1.75,lambda c,x,y: stone(c,x,y-30,1.7),"sad",(.6,-.2),.2,dx=100); words(c,"I DIDN'T TELL HER.",960,1050,215,SUN)
out("A_tell_her",A); out("B_didnt_tell",B)
