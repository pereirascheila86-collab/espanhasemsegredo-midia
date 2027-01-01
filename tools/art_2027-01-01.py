import math
import base64, asyncio, os, html, sys, subprocess
from playwright.async_api import async_playwright
B=os.path.dirname(os.path.abspath(__file__))+'/../'
OUT=os.environ.get('ART_OUT',B+'saida/')+'/'; os.makedirs(OUT,exist_ok=True)
LOGO='data:image/png;base64,'+base64.b64encode(open(B+'marca/logo-espanha-sem-segredo.png','rb').read()).decode()
G='#0F3D3A'; G2='#1E5550'; GOLD='#C9A24A'; TERRA='#B8573A'; IV='#F5F1E8'; INK='#24292C'; SAND='#E9DFC9'

CSS=f'''
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:1080px;overflow:hidden;font-family:Inter,Arial,sans-serif;position:relative}}
.serif{{font-family:Lora,Georgia,serif}}
.abs{{position:absolute}}
.foot{{position:absolute;left:80px;right:80px;bottom:56px;display:flex;align-items:center;justify-content:space-between}}
.foot .l{{display:flex;align-items:center;gap:18px}}
.foot img{{width:68px;height:68px}}
.foot .n{{font-family:Lora,serif;font-style:italic;font-size:30px;letter-spacing:.12em}}
.foot .c{{font-size:26px;letter-spacing:.16em;font-weight:600}}
.kick{{font-size:28px;letter-spacing:.2em;font-weight:700;text-transform:uppercase}}
'''

def bracket(col):
    return f'<svg class=abs style="right:56px;top:56px" width="230" height="230" viewBox="0 0 230 230"><path d="M0 2H228V230" fill="none" stroke="{col}" stroke-width="3"/></svg>'

def arches(col, w=1080, n=9, op=1):
    aw=w/n; s=''
    for i in range(n):
        x=i*aw
        s+=f'<path d="M{x+aw*.12:.1f} 150 V70 C{x+aw*.12:.1f} 25 {x+aw*.88:.1f} 25 {x+aw*.88:.1f} 70 V150 Z" fill="none" stroke="{col}" stroke-width="3"/>'
    return f'<svg class=abs style="left:0;bottom:146px;opacity:{op}" width="{w}" height="96" viewBox="0 0 {w} 150" preserveAspectRatio="none">{s}</svg>'

def foot(col, n=None, tot=None):
    c=f'<span class=c style="color:{col}">{n} / {tot}</span>' if n else ''
    return f'<div class=foot><div class=l><img src="{LOGO}"><span class=n style="color:{col}">Espanha Sem Segredo</span></div>{c}</div>'

def page(h,bg,inner):
    return f'<html><head><meta charset=utf8><style>{CSS} body{{height:{h}px;background:{bg}}}</style></head><body>{inner}</body></html>'

def badge(inner,col_bg,col_fg,size=300,rot=0):
    return f'<div style="width:{size}px;height:{size}px;border-radius:50%;background:{col_bg};color:{col_fg};display:flex;align-items:center;justify-content:center;transform:rotate({rot}deg)"><div style="width:{int(size*.62)}px;height:{int(size*.62)}px">{inner}</div></div>'



def svg(vb,inner,w,h,style=''):
    return f'<svg class=abs style="{style}" width="{w}" height="{h}" viewBox="{vb}">{inner}</svg>'
def at(x,y,h,w=920,extra=''):
    return f'<div class=abs style="left:{x}px;top:{y}px;width:{w}px;{extra}">{h}</div>'
def kick(t,c): return at(80,96,f'<span class=kick style="color:{c}">{t}</span>')

def closing(h,bg,fg,acc,srcs,logo=360,serif_sz=70,top=.12):
    y=int(h*top)
    inner=f"""{bracket(acc)}
    <div class=abs style="left:0;right:0;top:{y}px;display:flex;justify-content:center"><img src="{LOGO}" width="{logo}" height="{logo}"></div>
    <div class=abs style="left:80px;right:80px;top:{y+logo+60}px;text-align:center">
      <div class=serif style="font-size:{serif_sz}px;line-height:1.14;font-weight:700;color:{fg}">Aqui você fica por dentro de tudo sobre a Espanha</div>
      <div style="width:130px;height:5px;background:{acc};margin:44px auto 40px"></div>
      <div class=serif style="font-size:56px;font-weight:700;color:{acc}">Espanha Sem Segredo</div>
      <div style="font-size:40px;color:{fg};margin-top:26px">Siga <b>@espanhasemsegredo</b></div></div>
    <div class=abs style="left:90px;right:90px;bottom:70px;text-align:center;font-size:25px;line-height:1.5;color:{fg}">{srcs}<br>Conteúdo informativo, não é assessoria jurídica.</div>"""
    return page(h,bg,inner)


def T(x,y,t,fs,c,fam='Inter',w=700,ls=0,anchor='middle'):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{fam}" font-weight="{w}" font-size="{fs}" letter-spacing="{ls}" fill="{c}">{t}</text>'
def title(t,c,y=170,sz=96,w=920): return at(80,y,f'<div class=serif style="font-size:{sz}px;line-height:1.08;font-weight:700;color:{c}">{t}</div>',w)
def body(t,c,y,sz=44,w=920,x=80): return at(x,y,f'<div style="font-size:{sz}px;line-height:1.42;color:{c}">{t}</div>',w)
def rule(y,c,x=80): return at(x,y,'',130,f'height:5px;background:{c}')


def P(d,fill='none',st=None,w=0,extra=''):
    return f'<path d="{d}" fill="{fill}" '+(f'stroke="{st}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" ' if st else '')+extra+'/>'
def C(x,y,r,fill,st=None,w=0): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}"'+(f' stroke="{st}" stroke-width="{w}"' if st else '')+'/>'
def R(x,y,w,h,fill,rx=0,st=None,sw=0): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"'+(f' stroke="{st}" stroke-width="{sw}"' if st else '')+'/>'
def person(x,y,c,s=1): return f'<g transform="translate({x} {y}) scale({s})">'+C(0,-44,26,c)+P('M-42 48C-42 -30 42 -30 42 48Z',c)+'</g>'


def sv(art,x,y,w,h,vb): return svg(vb,art,w,h,f'left:{x}px;top:{y}px')
def check(x,y,r,bg=G,fg=IV): return C(x,y,r,bg)+P(f'M{x-r*.45} {y}L{x-r*.1} {y+r*.35}L{x+r*.5} {y-r*.35}',st=fg,w=r*.22)
def cross(x,y,r,bg=TERRA,fg=IV): return C(x,y,r,bg)+P(f'M{x-r*.38} {y-r*.38}L{x+r*.38} {y+r*.38}M{x+r*.38} {y-r*.38}L{x-r*.38} {y+r*.38}',st=fg,w=r*.22)


def star(x,y,r,c): 
    pts=[]
    for i in range(10):
        a=-math.pi/2+i*math.pi/5; rr=r if i%2==0 else r*.42
        pts.append(f'{x+rr*math.cos(a):.1f},{y+rr*math.sin(a):.1f}')
    return f'<polygon points="{" ".join(pts)}" fill="{c}"/>'


def g_(x,y,s,inner,rot=0): return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{inner}</g>'
def reel(bg,acc,fg,inner):
    return page(1920,bg,f"""{bracket(acc)}{at(80,110,f'<span class=kick style="color:{acc}">VOCÊ SABIA? | ESPANHA</span>')}{inner}
    <div class=foot style="bottom:90px"><div class=l><img src="{LOGO}"><span class=n style="color:{fg}">Espanha Sem Segredo</span></div></div>""")

def deslize(c): return at(780,1240,f'<span class=kick style="color:{c};font-size:26px">Deslize →</span>',240)

def E_(x,y,rx,ry,fill,st=None,w=0,rot=0):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" transform="rotate({rot} {x} {y})" fill="{fill}"'+(f' stroke="{st}" stroke-width="{w}"' if st else '')+'/>'
def waves(y,c,n=3,gap=34,w=6,x0=0,x1=920):
    g=''
    for i in range(n):
        yy=y+i*gap; d=f'M{x0} {yy}'; x=x0
        while x<x1: d+=f'q23 -18 46 0t46 0'; x+=92
        g+=P(d,st=c,w=w)
    return g

def sun_(x,y,r):
    g=C(x,y,r,GOLD)
    for i in range(10):
        a=i*math.pi/5
        g+=P(f'M{x+math.cos(a)*r*1.3:.0f} {y+math.sin(a)*r*1.3:.0f}L{x+math.cos(a)*r*1.65:.0f} {y+math.sin(a)*r*1.65:.0f}',st=GOLD,w=7)
    return g
def g2(x,y,s,inner,rot=0): return g_(x,y,s,inner,rot)
def note_(x,y,c,s=1): return g_(x,y,s,C(0,0,12,c)+P('M12 0V-60l22 12',st=c,w=6))
def flame(x,y,s=1):
    return g_(x,y,s,P('M0 -130C34 -80 76 -48 66 18C60 62 22 84 0 84C-22 84 -60 62 -66 18C-76 -48 -22 -66 0 -130Z',TERRA,G,6)+P('M0 -78C22 -44 46 -24 40 14C36 42 14 56 0 56C-14 56 -36 42 -40 14C-46 -24 -12 -40 0 -78Z',GOLD)+P('M0 -20C12 -4 22 6 18 24C14 38 6 42 0 42C-6 42 -14 38 -18 24C-22 6 -8 -4 0 -20Z',IV))
def sheet2(bg,fg,acc,k,tt,art,tx):
    inner=f"""{bracket(acc)}{kick(k,acc)}
    {title(tt,fg,170,72,860)}
    {sv(art,80,400,920,440,'0 0 920 440')}
    {rule(872,acc)}
    {body(tx,fg,908,38,920)}
    {foot(fg)}"""
    return page(1350,bg,inner)
def lab(x,y,t,fs,c,w=800,ls=3): return T(x,y,t,fs,c,'Inter',w,ls)



# ===== 16/12 =====
def tx(x,y,t,fs,c,w=800,ls=3): return T(x,y,t,fs,c,'Inter',w,ls)
def serif(x,y,t,fs,c,ls=0): return T(x,y,t,fs,c,'Lora',700,ls)
def full(art,h,y=0,w=1080): return svg(f'0 0 {w} {h}',art,w,h,f'left:0;top:{y}px')
def rr(x,y,s,inner,rot=0): return g_(x,y,s,inner,rot)
def swipe(c,y=1180): return at(790,y,f'<span class=kick style="color:{c};font-size:25px">Deslize →</span>',240)
def hl(t,c): return f'<span style="color:{c};font-style:italic">{t}</span>'
def E_(x,y,rx,ry,fill,st=None,w=0,rot=0):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" transform="rotate({rot} {x} {y})" fill="{fill}"'+(f' stroke="{st}" stroke-width="{w}"' if st else '')+'/>'
def coin(x,y,r=44): return C(x,y,r,GOLD,G,6)+serif(x,y+r*.36,'€',r*1.05,G)
def stack(x,base,n,w=58): return ''.join(E_(x,base-i*26,w,20,GOLD,G,6) for i in range(n))


def sl2(i,n,bg,fg,acc,k,tt,txt,art,band,tsz=66,h=580):
    dots=''.join(R(80+j*58,1196,46 if j==i else 30,10,acc if j==i else fg,5) for j in range(n))
    return page(1350,bg,f"""{bracket(acc)}{kick(k,acc)}
    <div class=abs style="left:0;top:160px;width:1080px;height:610px;background:{band};clip-path:polygon(0 0,100% 9%,100% 100%,0 91%)"></div>{full(art,580,148)}
    {title(tt,fg,812,tsz,920)}{rule(tsz>60 and 990 or 960,acc)}{body(txt,fg,1020,35,920)}{foot(fg)}""")

def slB(bg,fg,acc,k,tt,txt,art,band,tsz=70,ah=470):
    top=1210-ah
    return page(1350,bg,f"""{bracket(acc)}{kick(k,acc)}
    {title(tt,fg,165,tsz,920)}{body(txt,fg,150+tsz*2+72,38,920)}
    <div class=abs style="left:0;top:{top-20}px;width:1080px;height:{ah+40}px;background:{band};clip-path:polygon(0 8%,100% 0,100% 92%,0 100%)"></div>{full(art,ah,top)}{foot(fg)}""")

def jr(bg,acc,fg,tt,txt,art,by=470,ay=880):
    return reel(bg,acc,fg,title(tt,fg,240,76,900)+body(txt,fg,by,50)+full(art,800,ay))



def tx(x,y,t,fs,c,w=800,ls=3): return T(x,y,t,fs,c,'Inter',w,ls)
def serif(x,y,t,fs,c,ls=0): return T(x,y,t,fs,c,'Lora',700,ls)
def full(art,h,y=0,w=1080): return svg(f'0 0 {w} {h}',art,w,h,f'left:0;top:{y}px')
def rr(x,y,s,inner,rot=0): return g_(x,y,s,inner,rot)
def swipe(c,y=1262): return at(790,y,f'<span class=kick style="color:{c};font-size:25px">Deslize →</span>',240)
def hl(t,c): return f'<span style="color:{c};font-style:italic">{t}</span>'
def E_(x,y,rx,ry,fill,st=None,w=0,rot=0):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" transform="rotate({rot} {x} {y})" fill="{fill}"'+(f' stroke="{st}" stroke-width="{w}"' if st else '')+'/>'
def sun_(x,y,r):
    g=C(x,y,r,GOLD)
    for i in range(10):
        a=i*math.pi/5
        g+=P(f'M{x+math.cos(a)*r*1.3:.0f} {y+math.sin(a)*r*1.3:.0f}L{x+math.cos(a)*r*1.65:.0f} {y+math.sin(a)*r*1.65:.0f}',st=GOLD,w=7)
    return g
def sl2(i,n,bg,fg,acc,k,tt,txt,art,band,tsz=66):
    dots=''.join(R(80+j*58,1196,46 if j==i else 30,10,acc if j==i else fg,5) for j in range(n))
    return page(1350,bg,f"""{bracket(acc)}{kick(k,acc)}
    <div class=abs style="left:0;top:160px;width:1080px;height:610px;background:{band};clip-path:polygon(0 0,100% 9%,100% 100%,0 91%)"></div>{full(art,580,148)}
    {title(tt,fg,812,tsz,920)}{rule(990,acc)}{body(txt,fg,1020,35,920)}{foot(fg)}""")
def slB(bg,fg,acc,k,tt,txt,art,band,tsz=70,ah=470):
    top=1210-ah
    return page(1350,bg,f"""{bracket(acc)}{kick(k,acc)}
    {title(tt,fg,165,tsz,920)}{body(txt,fg,150+tsz*2+72,36,920)}
    <div class=abs style="left:0;top:{top-20}px;width:1080px;height:{ah+40}px;background:{band};clip-path:polygon(0 8%,100% 0,100% 92%,0 100%)"></div>{full(art,ah,top)}{foot(fg)}""")
def jr(bg,acc,fg,tt,txt,art,by=470,ay=880):
    return reel(bg,acc,fg,title(tt,fg,240,76,900)+body(txt,fg,by,50)+full(art,800,ay))


def docico(x,y,s,c,acc=None,fold=IV):
    return rr(x,y,s,P('M-30 -40H12L30 -22V40H-30Z',c)+P('M12 -40V-22H30Z',acc or c,extra='opacity=".55"')+P('M-18 -4H18M-18 12H18M-18 28H4',st=fold,w=5))

def tl(x,y,t,fs,c,w=900,ls=3): return T(x,y,t,fs,c,'Inter',w,ls)
def tL(x,y,t,fs,c,w=900,ls=3): return T(x,y,t,fs,c,'Inter',w,ls,'start')
def bill(x,y,s,rot,main,txtc,label,sub=None):
    inner=R(-190,-105,380,210,main,18,G,7)+R(-166,-82,332,164,'none',10,txtc,3)+C(-120,0,34,txtc)+tl(-120,12,'€',40,main,900,0)+serif(40,22,label,64,txtc)
    if sub: inner+=tl(40,60,sub,20,txtc,800,3)
    return rr(x,y,s,inner,rot)
def arrow_up(x,y,s,c): return rr(x,y,s,P('M0 60V-50M-34 -16L0 -56L34 -16',st=c,w=14))
# ================= 31/12/2026 =================
def tL(x,y,t,fs,c,w=900,ls=3): return T(x,y,t,fs,c,'Inter',w,ls,'start')
def pill(x,y,w,h,bg,fg,t,fs=22,st=GOLD,ls=3):
    return R(x-w/2,y-h/2,w,h,bg,h/2,st,5)+tl(x,y+fs*.35,t,fs,fg,900,ls)
def card(x,y,w,h,bg=IV,st=G,rx=18): return R(x,y,w,h,bg,rx,st,6)
def case(x,y,s,c,acc):
    return rr(x,y,s,R(-44,-30,88,64,c,10,G,5)+P('M-16 -30V-44H16V-30',st=G,w=6)+R(-44,-6,88,8,acc,0)+R(-8,-12,16,20,acc,3,G,3))
def tower(x,base,w,h,c=SAND,st=G,sw=6,slit=G,flag=None):
    g=R(x-w/2,base-h,w,h,c,0,st,sw)
    n=5; mw=w/(2*n-1)
    for i in range(n): g+=R(x-w/2+i*2*mw,base-h-mw*.9,mw,mw*.9,c,0,st,sw)
    g+=R(x-6,base-h*.7,12,h*.2,slit,4)+R(x-6,base-h*.4,12,h*.2,slit,4)
    if flag: g+=P(f'M{x} {base-h-mw*.9}V{base-h-mw*.9-70}',st=st,w=5)+P(f'M{x} {base-h-mw*.9-70}L{x+54} {base-h-mw*.9-52}L{x} {base-h-mw*.9-34}Z',flag)
    return g

# ================= 01/01/2027 =================
def lattice(x0,x1,ya,yb,n,c,w=4):
    """zigzag between two horizontal lines (ya top, yb bottom) from x0 to x1"""
    d=f'M{x0} {yb}'; step=(x1-x0)/n
    for i in range(n):
        xa=x0+i*step; d+=f'L{xa+step/2:.1f} {ya}L{xa+step:.1f} {yb}'
    return P(d,st=c,w=w)
def vlattice(xl,xr,ytop,ybot,n,c,w=4):
    d=f'M{xl} {ybot}'; step=(ybot-ytop)/n
    for i in range(n):
        ya=ybot-i*step
        d+=f'L{xr} {ya-step/2:.1f}L{xl} {ya-step:.1f}'
    return P(d,st=c,w=w)

# ---------- NOTÍCIA: o que vale a partir de 1/1/2027 ----------
def n_cover():
    g=sun_(830,150,62)
    g+=card(200,60,520,430,IV,GOLD,24)+R(200,60,520,110,TERRA,24)+R(200,130,520,40,TERRA)
    g+=C(290,60,14,G,GOLD,5)+C(630,60,14,G,GOLD,5)
    g+=tl(460,118,'JANEIRO',38,IV,900,12)+serif(460,350,'1',230,G)+tl(460,420,'2027',52,TERRA,900,10)
    g+=''.join(R(236+i*54,196,34,10,SAND,5) for i in range(8))
    # four orbiting badges
    g+=rr(120,420,1,C(0,0,62,GOLD,G,6)+serif(0,22,'€',70,G))
    g+=rr(820,380,1,C(0,0,62,G2,GOLD,6)+P('M0 -38L34 -24V8C34 30 14 42 0 50C-14 42 -34 30 -34 8V-24Z',IV)+P('M-14 6L-3 18L18 -10',st=G,w=7))
    g+=rr(900,170,0.001,'')
    g+=rr(110,170,1,C(0,0,58,TERRA,GOLD,6)+R(-26,-28,52,56,IV,6,G,3)+P('M-14 -10H14M-14 2H14M-14 14H4',st=G,w=5))
    return g
def n_smi():
    g=''
    for i,h in enumerate([120,168,214,262,310]):
        x=60+i*108
        g+=R(x,420-h,92,h,GOLD if i==4 else SAND,10,G,6)
    g+=tl(60+4*108+46,420-310-18,'2027',22,TERRA,900,4)
    g+=tl(60+0*108+46,452,'2023',20,G,900,3)+tl(60+4*108+46,452,'2027',20,G,900,3)
    g+=rr(740,170,1,C(0,0,0,G))
    g+=card(620,40,360,230,G,GOLD,22)+tl(800,112,'POR MÊS',22,GOLD,900,8)+serif(800,196,'1.286 €',82,IV)+tl(800,246,'42,87 € POR DIA',22,SAND,900,4)
    g+=P('M90 380Q300 300 520 250',st=TERRA,w=8,extra='stroke-dasharray="3 16"')+P('M490 226L536 248L500 284',st=TERRA,w=9)
    g+=pill(800,330,340,52,TERRA,IV,'1º JAN – 31 DEZ 2027',22,GOLD,3)
    return g
def n_pen():
    g=''
    g+=person(150,250,IV,1.7)+P('M214 150V320',st=GOLD,w=9)+P('M214 150Q240 140 246 166',st=GOLD,w=9)
    g+=person(330,262,TERRA,1.5)
    for i in range(4):
        g+=R(520+i*110,390-i*60,100,60+i*60+10,GOLD if i==3 else SAND,8,IV,5)
    g+=P('M530 300L640 220L740 240L900 90',st=IV,w=11)+P('M846 84L906 84L902 144',st=IV,w=11)
    g+=C(930,300,90,TERRA,GOLD,7)+serif(930,318,'3,5%',56,IV)+tl(930,348,'GERAL',17,IV,900,5)
    g+=pill(260,420,420,48,IV,G,'PENSÕES CONTRIBUTIVAS',20,GOLD,3)
    return g
def n_escudo():
    g=P('M330 40L540 110V270C540 380 450 440 330 490C210 440 120 380 120 270V110Z',IV,GOLD,8)
    g+=P('M330 86L500 140V268C500 352 428 398 330 440C232 398 160 352 160 268V140Z','none',G,4)
    g+=P('M330 150C372 208 402 240 402 284C402 328 372 352 330 352C288 352 258 328 258 284C258 240 288 208 330 150Z',TERRA,G,6)+P('M330 240C350 268 364 282 360 306C356 326 344 332 330 332C316 332 304 326 300 306C296 282 312 268 330 240Z',GOLD)
    # water drop, bulb, flame icons
    g+=rr(680,120,1,C(0,0,74,G2,GOLD,6)+P('M0 -42C22 -10 32 6 32 20C32 40 18 50 0 50C-18 50 -32 40 -32 20C-32 6 -22 -10 0 -42Z',IV))
    g+=rr(860,120,1,C(0,0,74,TERRA,GOLD,6)+C(0,-8,28,GOLD,IV,4)+R(-14,20,28,18,IV,3,G,3)+P('M-8 -10L0 6L8 -10',st=G,w=4))
    g+=rr(770,300,1,C(0,0,74,G,GOLD,6)+flame(0,14,0.34))
    g+=pill(770,420,400,52,G,GOLD,'ATÉ 31 DE JANEIRO DE 2027',21,IV,2)
    g+=tl(770,478,'CONSUMIDORES VULNERÁVEIS',18,G,900,3)
    return g
def n_orc():
    g=R(60,60,400,420,SAND,14,G,7)+R(60,60,60,420,G,14)+R(90,60,30,420,G)
    g+=''.join(P(f'M150 {130+i*56}H430',st=G,w=5) for i in range(6))+tl(290,104,'ORÇAMENTOS 2026',24,G,900,3)
    g+=P('M470 260H640',st=TERRA,w=10,extra='stroke-dasharray="3 18"')+P('M624 218L676 260L624 302',st=TERRA,w=10)
    g+=R(690,60,300,420,IV,14,GOLD,7)+R(690,60,300,76,TERRA,14)+R(690,110,300,26,TERRA)
    g+=tl(840,110,'2027',48,IV,900,8)+''.join(P(f'M730 {180+i*56}H950',st=G,w=5) for i in range(5))
    g+=rr(840,400,1,C(0,0,50,GOLD,G,5)+tl(0,-2,'ART.',15,G,900,2)+serif(0,30,'134',36,G))
    g+=pill(540,530,640,50,G,GOLD,'PRORROGAÇÃO AUTOMÁTICA, SEM NOVA LEI',21,IV,2)
    return g
NT=[
 page(1350,G,f"""{bracket(GOLD)}{kick('Notícia · Ano novo',GOLD)}
 {title(f'Ano novo na Espanha: o que passa a valer em {hl("2027","#F3D79A")}',IV,165,66,920)}
 {body('Salário mínimo, pensões, escudo social e orçamentos prorrogados. Consulta em 01/01/2027.',IV,500,34,900)}
 <div class=abs style="left:0;top:650px;width:1080px;height:700px;background:{IV};clip-path:polygon(0 6%,100% 0,100% 100%,0 100%)"></div>{svg('0 0 1080 540',n_cover(),1080,540,'left:0;top:700px')}{foot(G)}{swipe(G,1262)}"""),
 sl2(1,6,IV,G,TERRA,'Trabalho','Salário mínimo: 1.286 euros por mês','O Real Decreto 1013/2026, publicado no BOE em 19/11/2026, fixa o salário mínimo de 2027 em 1.286 euros mensais (42,87 euros por dia), de 1º de janeiro a 31 de dezembro de 2027.',n_smi(),SAND,62),
 slB(SAND,G,TERRA,'Pensões','Pensões contributivas sobem 3,5%','Segundo La Moncloa, o Real Decreto-ley 46/2026 eleva em 3,5% as pensões contributivas a partir de 1º de janeiro de 2027. As pensões mínimas sobem entre 8,8% e 14,2%.',n_pen(),G,64,470),
 sl2(3,6,TERRA,IV,'#F3D79A','Escudo social','Escudo social prorrogado até 31 de janeiro','Em 21/12, o Conselho de Ministros prorrogou até 31/01/2027 a proibição de cortar luz, água e gás a consumidores vulneráveis e a redução do imposto sobre combustíveis em janeiro.',n_escudo(),G,60),
 slB(G2,IV,GOLD,'Orçamentos','Orçamentos de 2026 seguem em 2027','Sem nova lei de orçamentos, o artigo 134 da Constituição prorroga os do ano anterior. Em 21/12, o Governo aprovou critérios para aplicar essa prorrogação em 2027.',n_orc(),SAND,64,470),
 closing(1350,G,IV,GOLD,'Fontes: BOE, Real Decreto 1013/2026; La Moncloa, 28/12/2026 (pensões) e 21/12/2026 (Conselho de Ministros). Consulta em 01/01/2027.',top=.09)]

# ---------- CULTURA: Ponte de Vizcaya ----------
def tower_v(x,base,top,w=120,c=G):
    g=P(f'M{x-w/2} {base}L{x-w*.22} {top}M{x+w/2} {base}L{x+w*.22} {top}',st=c,w=9)
    n=9
    for i in range(n):
        y0=base-(base-top)*i/n; y1=base-(base-top)*(i+1)/n
        wl0=w/2-(w/2-w*.22)*i/n; wl1=w/2-(w/2-w*.22)*(i+1)/n
        g+=P(f'M{x-wl0:.1f} {y0:.1f}L{x+wl1:.1f} {y1:.1f}M{x+wl0:.1f} {y0:.1f}L{x-wl1:.1f} {y1:.1f}M{x-wl1:.1f} {y1:.1f}H{x+wl1:.1f}',st=c,w=4)
    g+=R(x-w*.3,top-16,w*.6,18,c,3)
    return g
def gondola(x,y,s=1):
    return g_(x,y,s,R(-95,0,190,14,G,3)+P('M-80 0V-26M-40 0V-26M0 0V-26M40 0V-26M80 0V-26M-84 -26H84',st=G,w=5)+''.join(C(-56+i*56,-44,13,TERRA,G,3)+P(f'M{-56+i*56-14} -26C{-56+i*56-14} -32 {-56+i*56+14} -32 {-56+i*56+14} -26',TERRA,G,3) for i in range(3))+R(22,-42,56,22,GOLD,6,G,4))
def c_cover():
    g=R(0,0,1080,800,SAND)+sun_(860,130,54)
    g+=P('M0 560Q200 500 400 545T800 530T1080 550V800H0Z',G2,extra='opacity=".28"')
    # water
    g+=R(0,610,1080,190,G)+waves(630,GOLD,3,30,5,0,1080)
    # towers and beam
    g+=tower_v(210,640,170,130)+tower_v(870,640,170,130)
    g+=R(110,150,860,14,G,3)+R(110,196,860,10,G,3)+lattice(110,970,164,196,34,G,3)
    g+=P('M210 160L350 154M870 160L730 154M210 160L120 166M870 160L960 166',st=G,w=5)
    # cables from tower tops to beam
    for dx in (-60,-130,-200):
        g+=P(f'M210 120L{350-dx*0:.0f} 156',st=G,w=2)
    g+=''.join(P(f'M540 206V{378+i*0}',st=G,w=0) for i in range(0))
    g+=P('M490 206V392M590 206V392',st=G,w=4)
    g+=gondola(540,430,1.0)
    # ship beneath
    g+=P('M240 600H470L430 650H280Z',TERRA,G,6)+R(320,560,80,40,IV,4,G,5)+R(338,528,44,32,SAND,4,G,4)+P('M360 528V490',st=G,w=5)
    g+=pill(540,60,640,52,G,GOLD,'BILBAO · PAÍS BASCO',22,GOLD,4)
    g+=tl(540,752,'GETXO  ⟷  PORTUGALETE',26,IV,900,6)
    return g
def c_unesco():
    g=C(540,220,170,GOLD,IV,8)+C(540,220,140,'none',G,4)+tl(540,150,'PATRIMÔNIO MUNDIAL',15,G,900,2)+serif(540,262,'2006',104,G)+tl(540,312,'UNESCO',26,TERRA,900,8)
    g+=R(0,500,1080,300,G2)+waves(520,GOLD,3,30,5,0,1080)
    g+=tower_v(300,540,400,70,IV)+tower_v(780,540,400,70,IV)+R(240,396,600,10,IV,3)+lattice(240,840,388,406,24,IV,2)
    g+=P('M490 406V470M590 406V470',st=IV,w=3)+R(460,470,160,12,IV,3)
    g+=tl(540,640,'PONTE DE VIZCAYA',32,IV,900,5)+tl(540,684,'CRITÉRIOS (I) E (II)',22,GOLD,900,6)+tl(540,732,'ALBERTO DE PALACIO · 1887–1893',20,SAND,900,4)
    return g
def c_first():
    g=R(0,0,1080,800,IV)
    g+=R(0,540,1080,260,G)+waves(560,GOLD,3,30,5,0,1080)
    g+=R(40,110,1000,22,G,4)+R(40,160,1000,12,G,3)+lattice(40,1040,132,160,42,G,3)
    g+=P('M290 172V300M790 172V300',st=G,w=5)
    g+=R(250,300,580,22,TERRA,6,G,5)+P('M270 300V250M330 300V250M390 300V250M450 300V250M510 300V250M570 300V250M630 300V250M690 300V250M750 300V250M810 300V250M262 250H818',st=G,w=5)
    for i in range(5):
        xx=300+i*120
        g+=C(xx,214,22,TERRA,G,4)+P(f'M{xx-28} 252C{xx-28} 232 {xx+28} 232 {xx+28} 252',TERRA,G,4)
    g+=R(690,226,110,34,GOLD,10,G,5)+C(710,264,9,G)+C(780,264,9,G)
    g+=P('M90 590H350L310 650H130Z',TERRA,G,6)+R(170,548,90,42,IV,4,G,5)+P('M215 548V500',st=G,w=5)
    g+=pill(540,420,700,56,G,GOLD,'PESSOAS E VEÍCULOS NO ALTO',24,GOLD,3)
    g+=pill(540,500,560,48,TERRA,IV,'OS NAVIOS PASSAM POR BAIXO',22,GOLD,3)
    g+=tl(540,746,'INAUGURADA EM 28 DE JULHO DE 1893',26,IV,900,5)
    return g
def c_how():
    g=R(0,0,1080,800,SAND)
    g+=R(100,110,880,18,G,4)+R(100,150,880,10,G,3)+lattice(100,980,128,150,36,G,3)
    g+=R(0,600,1080,200,G)+waves(620,GOLD,3,28,5,0,1080)
    g+=P('M200 126V600M880 126V600',st=G,w=0)
    # 160 m dimension
    g+=P('M100 84H980M100 70V98M980 70V98',st=TERRA,w=6)+pill(540,84,230,48,TERRA,IV,'VIGA DE 160 m',24,GOLD,2)
    # gondola + cables
    g+=P('M470 160V356M610 160V356',st=G,w=5)+gondola(540,388,1.0)
    # 45 m dimension
    g+=P('M950 160V600M934 160H966M934 600H966',st=TERRA,w=6)+R(856,350,190,84,G,14,GOLD,5)+tl(951,396,'~45 m',36,GOLD,900,2)+tl(951,424,'MARÉ ALTA',16,IV,900,3)
    g+=P('M130 590H400L360 650H170Z',TERRA,G,6)+R(210,548,100,42,IV,4,G,5)+P('M260 548V500',st=G,w=5)
    g+=pill(240,250,340,48,G,GOLD,'GÔNDOLA SUSPENSA',24,IV,3)
    return g
CC=[
 reel(TERRA,'#F3D79A',IV,title(f'Uma ponte com gôndola {hl("suspensa","#F3D79A")} no ar',IV,230,92,900)+body('Você conhece a Ponte de Vizcaya? Ela liga Getxo e Portugalete e é Patrimônio Mundial da UNESCO.',IV,640,44,900)+full(c_cover(),800,900)),
 jr(G,GOLD,IV,'Inscrita em 2006','A Ponte de Vizcaya foi inscrita pela UNESCO em 2006, pelos critérios (i) e (ii). Fica na foz da ria, a oeste de Bilbao.',c_unesco(),by=480,ay=900),
 jr(IV,TERRA,G,'A primeira do mundo','Segundo a UNESCO, foi a primeira ponte do mundo a levar pessoas e veículos em uma gôndola suspensa no alto. Foi projetada por Alberto de Palacio.',c_first(),by=480,ay=900),
 jr(SAND,TERRA,G,'Como funciona','Uma gôndola pende de uma viga de 160 metros, a cerca de 45 metros acima do nível do mar na maré alta, e os navios passam por baixo.',c_how(),by=480,ay=900),
 closing(1920,G2,IV,GOLD,'Fonte: UNESCO, Centro do Patrimônio Mundial, Vizcaya Bridge (ref. 1217). Consulta em 01/01/2027.',logo=460,serif_sz=88,top=.2)]

# ---------- IMIGRAÇÃO: prórroga da estância por estudos (Hoja 1) ----------
def i_cover():
    g=card(80,100,380,300,IV,GOLD,18)+R(80,100,380,84,TERRA,18)+R(80,160,380,24,TERRA)
    g+=tl(270,156,'PASSAPORTE',30,IV,900,8)+C(270,290,62,'none',G,5)+P('M208 290H332M270 228V352M222 258C250 278 290 278 318 258M222 322C250 302 290 302 318 322',st=G,w=4)
    g+=rr(700,200,1,P('M-150 0L0 -70L150 0L0 70Z',G,GOLD,7)+P('M-86 30V96C-40 132 40 132 86 96V30',G2,GOLD,6)+P('M150 0V100',st=GOLD,w=7)+C(150,108,14,GOLD))
    g+=tl(700,370,'ESTÂNCIA POR ESTUDOS',24,GOLD,900,5)
    g+=P('M480 270H590',st=GOLD,w=8,extra='stroke-dasharray="3 14"')
    g+=rr(540,190,1,P('M-28 -26L0 -52L28 -26M0 -52V26',st=GOLD,w=8))
    g+=pill(540,452,420,50,G,GOLD,'PRÓRRGA: MAIS UM PERÍODO'.replace('PRÓRRGA','PRÓRROGA'),19,IV,2)
    return g
def i_quando():
    g=R(60,220,960,30,SAND,15,G,5)+R(60,220,480,30,GOLD,15)+R(540,220,480,30,TERRA,15)+R(540,220,40,30,TERRA)
    g+=rr(540,235,1,C(0,0,66,IV,GOLD,7)+tl(0,-6,'VENCE',24,G,900,3)+tl(0,22,'A ESTÂNCIA',14,TERRA,900,2))
    g+=tl(300,176,'ATÉ 2 MESES ANTES',30,GOLD,900,2)+tl(780,176,'ATÉ 3 MESES DEPOIS',30,IV,900,2)
    for i,(t,s2) in enumerate([('COMPROVAR',['QUE OS ESTUDOS','CONTINUAM']),('PEDIDO ELETRÔNICO',['PELA PESSOA OU','REPRESENTANTE']),('EXTRANJERÍA',['DA PROVÍNCIA DA','AUTORIZAÇÃO'])]):
        x=60+i*330
        g+=card(x,320,300,190,IV,GOLD,16)+tl(x+150,382,t,22,TERRA,900,2)+tl(x+150,434,s2[0],21,G,800,1)+tl(x+150,466,s2[1],21,G,800,1)
    return g
def i_docs():
    items=['PASSAPORTE (1 ANO DE VALIDADE)','MEIOS ECONÔMICOS','SEGURO DE SAÚDE','ADMISSÃO E MATRÍCULA PAGA','COMPROVANTE DA TAXA']
    g=card(110,10,860,500,IV,GOLD,22)+R(110,10,860,64,G,22)+R(110,50,860,24,G)+tl(540,56,'DOCUMENTOS DA PRÓRROGA',26,GOLD,900,6)
    for i,t in enumerate(items):
        y=126+i*76
        g+=check(170,y,24,TERRA,IV)+tL(216,y+8,t,24,G,900,1)+P(f'M150 {y+38}H930',st=SAND,w=3)
    return g
def i_dur():
    g=''
    cards=[('DURAÇÃO','CURSO','DE CADA PRÓRROGA',G),('MÁXIMO','1 ANO','POR PRÓRROGA',TERRA),('LIMITE','2×','POR AUTORIZAÇÃO',G)]
    for i,(h,big_,sub,hc) in enumerate(cards):
        x=60+i*320
        g+=R(x,60,290,270,IV if i==1 else SAND,18,G,6)+R(x,60,290,60,hc,18)+R(x,98,290,22,hc)
        g+=tl(x+145,104,h,24,GOLD if i!=1 else IV,900,5)+serif(x+145,230,big_,64,G if i!=1 else TERRA)+tl(x+145,290,sub,19,G,900,2)
    g+=pill(540,400,860,56,G,GOLD,'GRAU UNIVERSITÁRIO E ENSINO SECUNDÁRIO PÓS-OBRIGATÓRIO',21,IV,1)
    return g
def i_fim():
    g=R(0,0,1080,540,'none')
    g+=R(90,90,420,300,G2,18,GOLD,6)+C(300,240,0,G)
    g+=tl(300,180,'1 MÊS',84,GOLD,900,2)+tl(300,226,'PARA RESOLVER',24,IV,900,5)+tl(300,270,'A FICHA OFICIAL PREVÊ',19,SAND,900,3)
    g+=R(580,90,420,300,IV,18,GOLD,6)
    g+=rr(790,200,1,R(-110,-64,220,128,G,10,GOLD,5)+C(-58,-8,24,IV)+P('M-86 44C-86 16 -30 16 -30 44Z',IV)+P('M-4 -28H82M-4 -4H82M-4 20H58',st=IV,w=6))
    g+=tl(790,330,'TIE EM ATÉ 1 MÊS',22,G,900,2)+tl(790,358,'APÓS A NOTIFICAÇÃO',18,TERRA,900,2)
    g+=P('M520 240H570',st=GOLD,w=8)+P('M554 224L574 240L554 256',st=GOLD,w=8)
    g+=pill(540,436,620,50,G,IV,'A FICHA É ORIENTATIVA',22,GOLD,3)
    return g
IM=[
 page(1350,G2,f"""{bracket(GOLD)}{kick('Imigração · Hoja 1',GOLD)}
 {title(f'Prorrogar a estância por estudos: {hl("prazos e documentos","#F3D79A")}',IV,165,64,920)}
 {body('O que diz a Hoja 1 do Ministério de Inclusão sobre a prórroga da estância por estudos.',IV,500,34,900)}
 <div class=abs style="left:0;top:650px;width:1080px;height:700px;background:{SAND};clip-path:polygon(0 0,100% 7%,100% 100%,0 100%)"></div>{svg('0 0 1080 540',i_cover(),1080,540,'left:0;top:740px')}{foot(G)}{swipe(G,1262)}"""),
 sl2(1,6,SAND,G,TERRA,'Quando pedir','Dois meses antes ou três depois','Pede-se até dois meses antes ou três meses depois do vencimento, comprovando que os estudos continuam. O pedido é eletrônico, pela pessoa ou por representante, à Oficina de Extranjería da província.',i_quando(),G,62),
 slB(IV,G,TERRA,'Documentos','O que apresentar','Passaporte com pelo menos um ano de validade; meios econômicos para o período e o retorno; seguro de saúde; admissão na instituição e matrícula paga; comprovante da taxa.',i_docs(),SAND,64,520),
 sl2(3,6,G,IV,GOLD,'Duração e limite','Um ano no máximo, até duas vezes','A prórroga acompanha a duração do curso, com máximo de um ano. A ficha prevê até duas prórrogas por autorização, em grau universitário e em ensino secundário pós-obrigatório.',i_dur(),TERRA,62),
 slB(TERRA,IV,'#F3D79A','Prazo e TIE','Um mês para resolver','A ficha oficial prevê um mês para resolver. Depois da notificação, a TIE deve ser pedida pessoalmente em até um mês, na delegacia de polícia. Vale a norma vigente na data do pedido.',i_fim(),G,64,470),
 closing(1350,G,IV,GOLD,'Fonte: Ministerio de Inclusión, Hoja 1 (atualizada em novembro de 2025). Consulta em 01/01/2027.',top=.09)]

def reel_mp4(n):
    d=3.5; f=.4
    cmd=['ffmpeg','-y','-loglevel','error']
    for i in range(n): cmd+=['-loop','1','-t',str(d),'-i',OUT+f'cultura-{i+1}.png']
    flt=''.join(f'[{i}:v]format=yuv420p,fade=t=in:st=0:d={f},fade=t=out:st={d-f}:d={f}[v{i}];' for i in range(n))
    flt+=''.join(f'[v{i}]' for i in range(n))+f'concat=n={n}:v=1:a=0[o]'
    cmd+=['-filter_complex',flt,'-map','[o]','-r','30','-pix_fmt','yuv420p',OUT+'cultura-reel.mp4']
    subprocess.run(cmd,check=True)
async def main():
    sets={'noticia':(NT,1350),'imigracao':(IM,1350),'cultura':(CC,1920)}
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for k,(lst,h) in sets.items():
            pg=await b.new_page(viewport={'width':1080,'height':h})
            for i,htm in enumerate(lst):
                await pg.set_content(htm); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(400)
                await pg.screenshot(path=OUT+f'{k}-{i+1}.png')
        await b.close()
asyncio.run(main())
reel_mp4(len(CC))
