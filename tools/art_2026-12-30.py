import math
import base64, asyncio, os, html, sys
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
    return reel(bg,acc,fg,title(tt,fg,240,76,900)+body(txt,fg,by,42)+full(art,800,ay))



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
    return reel(bg,acc,fg,title(tt,fg,240,76,900)+body(txt,fg,by,42)+full(art,800,ay))


def docico(x,y,s,c,acc=None,fold=IV):
    return rr(x,y,s,P('M-30 -40H12L30 -22V40H-30Z',c)+P('M12 -40V-22H30Z',acc or c,extra='opacity=".55"')+P('M-18 -4H18M-18 12H18M-18 28H4',st=fold,w=5))

def tl(x,y,t,fs,c,w=900,ls=3): return T(x,y,t,fs,c,'Inter',w,ls)
def tL(x,y,t,fs,c,w=900,ls=3): return T(x,y,t,fs,c,'Inter',w,ls,'start')
def bill(x,y,s,rot,main,txtc,label,sub=None):
    inner=R(-190,-105,380,210,main,18,G,7)+R(-166,-82,332,164,'none',10,txtc,3)+C(-120,0,34,txtc)+tl(-120,12,'€',40,main,900,0)+serif(40,22,label,64,txtc)
    if sub: inner+=tl(40,60,sub,20,txtc,800,3)
    return rr(x,y,s,inner,rot)
def arrow_up(x,y,s,c): return rr(x,y,s,P('M0 60V-50M-34 -16L0 -56L34 -16',st=c,w=14))
# ================= 30/12/2026 =================
def tL(x,y,t,fs,c,w=900,ls=3): return T(x,y,t,fs,c,'Inter',w,ls,'start')
def bulb(x,y,s,c,acc,bg=None):
    return rr(x,y,s,P('M0 -62C-40 -62 -62 -34 -62 -4C-62 22 -44 36 -34 56H34C44 36 62 22 62 -4C62 -34 40 -62 0 -62Z',c,G,6)+R(-30,60,60,14,acc,5,G,4)+R(-22,78,44,12,acc,5,G,4)+P('M-16 26V4C-16 -12 0 -12 0 4C0 20 16 20 16 4V26',st=acc,w=6))
def drop(x,y,s,c):
    return rr(x,y,s,P('M0 -78C34 -32 52 -6 52 22A52 52 0 0 1 -52 22C-52 -6 -34 -32 0 -78Z',c,G,6)+P('M-24 22A26 26 0 0 0 -2 46',st=IV,w=7))
def pump(x,y,s,c):
    return rr(x,y,s,R(-50,-90,100,170,c,10,G,6)+R(-34,-72,68,52,IV,6,G,4)+R(-62,80,124,18,c,6,G,5)+P('M50 -50H80Q100 -50 100 -26V30Q100 56 80 56',st=G,w=9)+P('M100 30L116 54',st=G,w=9))
# ---------- NOTÍCIA: escudo social ----------
def n_cover():
    g=R(0,455,1080,12,GOLD,6)
    g+=P('M340 250L540 100L740 250Z',TERRA,G,6)+R(370,250,340,205,IV,0,G,6)+R(500,330,80,125,G)+R(402,284,66,66,GOLD,6,G,4)+R(612,284,66,66,GOLD,6,G,4)+P('M435 284V350M402 317H468',st=G,w=4)+P('M645 284V350M612 317H678',st=G,w=4)
    g+=R(615,150,36,70,SAND,0,G,5)+P('M633 130C610 112 650 96 628 76',st=IV,w=6)
    g+=P('M200 240Q330 170 400 220',st=GOLD,w=5,extra='stroke-dasharray="3 14"')+P('M880 200Q760 130 700 190',st=GOLD,w=5,extra='stroke-dasharray="3 14"')+P('M900 380Q790 400 710 360',st=GOLD,w=5,extra='stroke-dasharray="3 14"')
    g+=C(170,260,92,G2,GOLD,6)+bulb(170,262,.8,GOLD,IV)
    g+=C(905,215,86,G2,GOLD,6)+drop(905,222,.82,IV)
    g+=C(915,390,70,G2,GOLD,6)+flame(915,402,.42)
    g+=rr(540,492,1,R(-250,-28,500,56,TERRA,28,GOLD,5)+tl(0,8,'VÁLIDO ATÉ 31 DE JANEIRO DE 2027',22,IV,900,3))
    return g
def n_aprov():
    g=P('M160 250H920',st=G,w=8)
    items=[(210,'21','DEZ','APROVADO'),(540,'22','DEZ','NO BOE'),(870,'23','DEZ','EM VIGOR')]
    for x,d,m,l in items:
        g+=C(x,250,92,IV,G,7)+serif(x,262,d,86,G)+tl(x,298,m,22,TERRA,900,5)+R(x-100,372,200,52,G,26)+tl(x,406,l,22,IV,900,3)
    g+=P('M302 250H448M632 250H778',st=TERRA,w=8)+P('M434 232L456 250L434 268M764 232L786 250L764 268',st=TERRA,w=8)
    g+=rr(210,110,1,R(-34,-44,68,88,SAND,6,G,5)+P('M-18 -22H18M-18 -4H18M-18 14H4',st=G,w=5))
    g+=rr(540,110,1,R(-34,-44,68,88,SAND,6,G,5)+tl(0,8,'BOE',24,G,900,1))
    g+=rr(870,110,1,R(-36,-40,72,80,SAND,6,G,5)+R(-36,-40,72,22,TERRA,6)+check(0,12,18,G,IV))
    return g
def n_cortes():
    g=''
    for x,fn,lab in [(190,'b','LUZ'),(540,'d','ÁGUA'),(890,'f','GÁS')]:
        g+=C(x,190,118,G2,GOLD,7)
        if fn=='b': g+=bulb(x,196,1.0,GOLD,IV)
        elif fn=='d': g+=drop(x,200,1.2,IV)
        else: g+=flame(x,214,.55)
        g+=tl(x,376,lab,28,IV,900,5)
    g+=''.join(sh(x) for x in (190,540,890))
    return g
def sh(x):
    return rr(x+86,118,1,P('M0 -44L40 -30V8C40 32 22 46 0 56C-22 46 -40 32 -40 8V-30Z',TERRA,IV,5)+P('M-16 4L-4 18L18 -10',st=IV,w=8))
def n_bono():
    g=bulb(190,230,1.3,GOLD,IV)
    g+=R(360,110,600,100,IV,50,G,6)+R(360,110,600*.425*1.0,100,GOLD,50,G,6)+serif(470,178,'42,5%',54,G)+tL(640,150,'VULNERÁVEIS',22,G,900,3)+tL(640,182,'DESCONTO NO BONO',17,G,800,2)
    g+=R(360,280,600,100,IV,50,G,6)+R(360,280,600*.575,100,TERRA,50,G,6)+serif(500,348,'57,5%',54,IV)+tL(735,320,'VULNERÁVEIS',22,G,900,3)+tL(735,352,'SEVEROS',22,G,900,3)
    return g
def n_comb():
    g=pump(250,230,1.5,TERRA)+P('M60 450H1020',st=GOLD,w=6)
    g+=rr(640,170,1,R(-190,-70,380,140,IV,70,GOLD,6)+serif(-100,18,'20',72,G)+tL(-52,-16,'CÊNTIMOS/L',22,G,900,2)+tL(-52,18,'DIESEL',22,TERRA,900,3))
    g+=rr(640,350,1,R(-190,-70,380,140,G2,70,GOLD,6)+serif(-100,18,'15',72,GOLD)+tL(-52,-16,'CÊNTIMOS/L',22,IV,900,2)+tL(-52,18,'GASOLINA',22,GOLD,900,3))
    return g
def n_orc():
    g=R(120,70,360,430,IV,14,G,7)+R(120,70,360,70,G,14)+R(120,110,360,30,G)+tl(300,120,'2026',44,GOLD,900,8)
    g+=''.join(R(160,180+i*62,280,16,SAND,8,G,3) for i in range(4))+C(380,440,40,GOLD,G,5)+serif(380,452,'€',44,G)
    g+=rr(540,290,1,P('M-30 0H30M10 -26L36 0L10 26',st=TERRA,w=12))
    g+=R(600,70,360,430,G,14,GOLD,7)+R(600,70,360,70,GOLD,14)+R(600,110,360,30,GOLD)+tl(780,120,'2027',44,G,900,8)
    g+=''.join(R(640,180+i*62,280,16,G2,8,GOLD,3) for i in range(4))+tl(780,452,'ARTIGO 134',24,GOLD,900,4)
    return g
NT=[
 page(1350,G,f"""{bracket(GOLD)}{kick('Notícia · Escudo social',GOLD)}
 {title(f'Escudo social prorrogado até {hl("31 de janeiro de 2027",GOLD)}',IV,165,72,920)}
 {body('O que o Governo aprovou em 21 de dezembro para consumidores vulneráveis. Consulta em 30/12/2026.',IV,445,34,900)}
 <div class=abs style="left:0;top:690px;width:1080px;height:660px;background:{SAND};clip-path:polygon(0 0,100% 7%,100% 100%,0 100%)"></div>{rr(0,0,1,'')+svg('0 0 1080 560',f'<g transform="translate(0 -40)">{n_cover()}</g>',1080,560,'left:0;top:730px')}{foot(G)}{swipe(G,1262)}"""),
 sl2(1,7,SAND,G,TERRA,'O que foi aprovado','Decreto-ley de 21 de dezembro','Em 21/12, o Conselho de Ministros, em funções, aprovou um real decreto-ley que prorroga medidas que venceriam em 31/12. Publicado no BOE em 22/12, vigora desde 23/12.',n_aprov(),G,60),
 slB(IV,G,TERRA,'Cortes de suministros','Luz, água e gás','Segue a proibição de cortar luz, água e gás a consumidores vulneráveis, prevista desde 2021 e prorrogada até 31 de janeiro de 2027.',n_cortes(),G,70,470),
 sl2(3,7,TERRA,IV,'#F3D79A','Bono social elétrico','Descontos mantidos em janeiro','O bono social elétrico mantém, até 31 de janeiro, descontos de 42,5% para consumidores vulneráveis e de 57,5% para vulneráveis severos.',n_bono(),G,60),
 slB(G,IV,GOLD,'Combustíveis','Rebaixa no imposto','Em janeiro, a redução do imposto sobre hidrocarbonetos segue em 20 cêntimos por litro no diesel e 15 cêntimos na gasolina. Há também ajudas para agricultura, pesca e transporte.',n_comb(),G2,70,470),
 sl2(5,7,IV,G,TERRA,'Orçamentos','Orçamentos de 2026 seguem em 2027','No mesmo Conselho, o Governo aprovou critérios para aplicar em 2027 os orçamentos de 2026, prorrogados pelo artigo 134 da Constituição, por falta de nova lei.',n_orc(),SAND,58),
 closing(1350,TERRA,IV,'#F3D79A','Fontes: La Moncloa, Referência do Conselho de Ministros (21/12/2026); BOE de 22/12/2026, segundo a Europa Press (Infobae). Consulta em 30/12/2026.',top=.09)]

# ---------- CULTURA: Dólmenes de Antequera ----------
def slab(x,y,w,h,c=SAND,st=G,rot=0): return rr(x,y,1,R(-w/2,-h/2,w,h,c,6,st,5),rot)
def c_cover():
    g=P('M0 520L180 400L330 470L470 330L620 470L760 380L920 470L1080 410V800H0Z',G2)
    g+=P('M0 560Q300 470 540 540T1080 520V800H0Z',G)
    g+=C(880,160,64,GOLD)
    # dolmen Menga: two uprights + capstone
    g+=R(250,430,90,260,SAND,8,G,6)+R(740,430,90,260,SAND,8,G,6)+R(390,470,70,220,IV,8,G,6)+R(620,470,70,220,IV,8,G,6)
    g+=P('M200 440L330 380L760 380L890 440L850 480H240Z',IV,G,6)
    g+=P('M470 690V560C470 520 610 520 610 560V690Z',G)
    g+=R(80,690,920,14,GOLD,5)
    g+=tl(540,770,'ANTEQUERA · MÁLAGA · ANDALUZIA',26,G,900,5)
    return g
def c_unesco():
    g=P('M0 680H1080',st=GOLD,w=5)
    for x,h,rm,lab in [(240,420,'I',('GÊNIO','CRIATIVO')),(540,520,'III',('PRÁTICAS FUNERÁRIAS','E RITUAIS')),(840,380,'IV',('CONJUNTO','MEGALÍTICO'))]:
        g+=P(f'M{x-90} 680V{680-h+60}Q{x-90} {680-h} {x} {680-h}Q{x+90} {680-h} {x+90} {680-h+60}V680Z',G2,GOLD,7)+serif(x,680-h+120,rm,84,GOLD)+P(f'M{x-40} {680-h+160}H{x+40}',st=IV,w=4)
        g+=tl(x,724,lab[0],21,IV,900,2)+tl(x,752,lab[1],21,IV,900,2)
    g+=C(540,90,0,GOLD)+serif(540,100,'2016',100,TERRA)
    g+=tl(540,150,'INSCRIÇÃO NA LISTA DO PATRIMÔNIO MUNDIAL',22,G,900,5)
    return g
def c_tres():
    g=''
    def circ(x,inner,lab):
        return C(x,300,150,IV,G,7)+inner+tl(x,540,lab,28,G,900,4)
    # Menga: capstone dolmen
    g+=circ(190,R(100,300,36,110,SAND,4,G,5)+R(224,300,36,110,SAND,4,G,5)+P('M82 308L112 262H268L298 308L270 322H110Z',IV,G,5)+P('M140 410V350C140 330 220 330 220 350V410Z',G),'MENGA')
    # Viera: corridor with lintels
    cor=''.join(R(430+i*52,330-i*10,18,80,SAND,3,G,4)+R(560-i*0,0,0,0,G) for i in range(0))
    cor=''.join(R(414+i*50,292+i*0,16,110,SAND,3,G,4)+R(414+i*50,292,52,16,IV,3,G,4) for i in range(4))
    cor+=R(414,402,200,10,GOLD,3)
    g+=circ(540,cor,'VIERA')
    # Romeral: tholos mound
    g+=circ(890,P('M790 400C790 300 990 300 990 400Z',SAND,G,6)+P('M870 400V360C870 340 910 340 910 360V400Z',G)+P('M890 304V270M876 280H904',st=GOLD,w=6),'EL ROMERAL')
    g+=tl(190,590,'DÓLMEN',20,TERRA,900,3)+tl(540,590,'DÓLMEN',20,TERRA,900,3)+tl(890,590,'TOLO (THOLOS)',20,TERRA,900,3)
    g+=R(120,660,840,60,G,30,GOLD,5)+tl(540,699,'NEOLÍTICO E IDADE DO BRONZE',22,GOLD,900,4)
    return g
def c_nat():
    g=R(60,120,460,520,G2,24,GOLD,6)+R(560,120,460,520,G2,24,GOLD,6)
    g+=P('M80 560V430L150 360L190 300L240 280L280 330L330 300L400 380L500 430V560Z',SAND,G,6)+P('M80 560H500',st=GOLD,w=6)+C(440,235,30,GOLD)
    g+=tl(290,690,'PEÑA DE LOS ENAMORADOS',22,G,900,3)
    for x,y,w,h in [(660,520,150,90),(690,430,110,100),(715,350,80,90),(850,520,140,80),(870,440,90,90)]:
        g+=R(x,y,w,h,SAND,22,G,5)
    g+=P('M580 600H1000',st=GOLD,w=6)+R(640,280,60,0,IV)
    g+=tl(790,690,'EL TORCAL DE ANTEQUERA',22,G,900,3)
    g+=tl(290,175,'MONUMENTO NATURAL',22,IV,900,4)+tl(790,175,'MONUMENTO NATURAL',22,IV,900,4)
    return g
def big(a): return a
CC=[
 reel(SAND,TERRA,G,title(f'Em Antequera, pedras da {hl("pré-história",TERRA)} são Patrimônio Mundial',G,230,88,900)+body('Os Dólmenes de Antequera, na Andaluzia, foram reconhecidos pela UNESCO.',G,640,44,900)+full(big(c_cover()),800,900)),
 jr(G,GOLD,IV,'Inscritos em 2016','O Sítio dos Dólmenes de Antequera foi inscrito pela UNESCO em 2016, pelos critérios (i), (iii) e (iv).',big(c_unesco()),by=480,ay=900),
 jr(TERRA,'#F3D79A',IV,'Três monumentos megalíticos','Menga, Viera e El Romeral foram construídos no Neolítico e na Idade do Bronze. Para a UNESCO, o conjunto está entre as obras mais notáveis da pré-história europeia.',big(c_tres()),by=480,ay=900),
 jr(IV,TERRA,G,'Dois monumentos naturais','Também fazem parte do sítio a Peña de los Enamorados e El Torcal de Antequera, dois monumentos naturais da paisagem andaluza.',big(c_nat()),by=480,ay=900),
 closing(1920,G2,IV,GOLD,'Fonte: UNESCO, Centro do Patrimônio Mundial, Antequera Dolmens Site (ref. 1501). Consulta em 30/12/2026.',logo=460,serif_sz=88,top=.2)]

# ---------- IMIGRAÇÃO: Hoja 20 ----------
def cap(x,y,s):
    return rr(x,y,s,P('M0 -70L120 -20L0 30L-120 -20Z',G,GOLD,6)+P('M-72 6V60C-72 92 72 92 72 60V6L0 36Z',G2,GOLD,6)+P('M120 -20V62',st=GOLD,w=6)+C(120,70,12,GOLD))
def brief(x,y,s):
    return rr(x,y,s,R(-110,-60,220,150,TERRA,18,G,6)+P('M-40 -60V-90H40V-60',st=G,w=9)+R(-110,0,220,12,G,0)+R(-18,-10,36,36,GOLD,6,G,4))
def i_cover():
    g=P('M400 190Q540 80 690 190',st=GOLD,w=6,extra='stroke-dasharray="3 16"')+P('M660 160L694 192L644 206',st=GOLD,w=8)
    g+=cap(250,230,1.3)+brief(830,260,1.0)
    g+=tl(250,395,'ESTUDOS NA ESPANHA',22,IV,900,3)+tl(830,395,'EMPREGO OU PROJETO',22,GOLD,900,3)
    g+=rr(540,470,1,R(-300,-34,600,68,TERRA,34,GOLD,5)+tl(0,9,'HOJA 20 · MINISTERIO DE INCLUSIÓN',22,IV,900,3))
    return g
def i_quem():
    g=P('M120 520V240L330 130L540 240V520Z',IV,G,6)+R(100,512,460,28,G,6)
    g+=''.join(R(150+i*88,260,36,240,SAND,0,G,4) for i in range(4))
    g+=P('M330 130V70M330 70L380 84L330 98Z',GOLD,G,4)+serif(330,210,'UNIVERSIDADE',24,G,2)
    g+=C(790,270,130,TERRA,GOLD,7)+tl(790,230,'NÍVEL',26,IV,900,6)+serif(790,330,'6',130,IV)
    g+=tl(790,440,'GRAU UNIVERSITÁRIO',20,GOLD,900,3)+tl(790,468,'MARCO EUROPEU DE QUALIFICAÇÕES',16,IV,800,1)
    return g
def i_req():
    g=''
    for x,lab,sub,ic in [(190,'SEM ANTECEDENTES','ESPANHA E PAÍSES DE 5 ANOS',lambda x:P(f'M{x} 120L{x+58} 142V200C{x+58} 238 {x+30} 258 {x} 270C{x-30} 258 {x-58} 238 {x-58} 200V142Z',G,IV,5)+P(f'M{x-22} 196L{x-6} 214L{x+26} 176',st=GOLD,w=10)),
                         (540,'SEGURO DE SAÚDE','COM ENTIDADE AUTORIZADA',lambda x:R(x-62,130,124,124,G,24,IV,5)+R(x-16,148,32,88,GOLD,6)+R(x-44,176,88,32,GOLD,6)),
                         (890,'100% DO IPREM','MEIOS ECONÔMICOS MENSAIS',lambda x:C(x,196,70,G,IV,5)+C(x,196,52,'none',GOLD,4)+serif(x,218,'€',70,GOLD))]:
        g+=C(x,200,118,GOLD if False else G2,IV,5) if False else ''
        g+=R(x-150,60,300,330,G2,24,GOLD,6)+ic(x)+tl(x,332,lab,22,IV,900,2)+tl(x,362,sub,16,SAND,800,1)
    return g
def i_doc():
    g=R(210,40,560,520,IV,20,G,7)+R(210,40,560,66,G,20)+R(210,80,560,26,G)+tl(490,84,'CHECKLIST',24,GOLD,900,6)+R(380,20,220,44,GOLD,12,G,5)
    for i,t in enumerate(['FORMULÁRIO EX-26 ASSINADO','DECLARAÇÃO SOBRE RECURSOS','COMPROVANTE DO GRAU','PASSAPORTE VÁLIDO','SEGURO DE SAÚDE']):
        y=156+i*78
        g+=check(262,y,24,G,IV)+tL(306,y+8,t,23,G,900,1)+P(f'M240 {y+40}H740',st=SAND,w=3)
    g+=rr(900,400,1,C(0,0,98,TERRA,GOLD,7)+tl(0,-18,'TRADUÇÃO',20,IV,900,2)+tl(0,8,'JURAMENTADA',20,IV,900,2)+tl(0,34,'+ APOSTILA',20,GOLD,900,2),-10)
    return g
def i_pedir():
    g=R(110,40,860,10,GOLD,5)
    g+=rr(540,160,1,R(-150,-80,300,160,IV,12,G,6)+R(-130,-62,260,124,G2,6)+tl(0,-6,'MERCURIO',28,GOLD,900,4)+tl(0,28,'PEDIDO TELEMÁTICO',17,IV,800,2)+R(-190,80,380,24,IV,12,G,5))
    g+=R(110,330,430,60,G,30,GOLD,5)+R(540,330,430,60,TERRA,30,GOLD,5)
    g+=tl(325,370,'60 DIAS ANTES',24,GOLD,900,3)+tl(755,370,'ATÉ 90 DIAS DEPOIS',24,IV,900,3)
    g+=C(540,360,28,GOLD,G,6)+tl(540,430,'VENCIMENTO DA ESTÂNCIA POR ESTUDOS',20,G,900,3)
    return g
def i_dur():
    g=C(260,260,170,G,GOLD,8)+serif(260,282,'24',150,GOLD)+tl(260,342,'MESES',30,IV,900,8)+P('M260 100A160 160 0 1 1 259 100',st=TERRA,w=0)
    g+=rr(760,250,1,R(-100,-40,200,170,TERRA,18,G,6)+P('M-60 -40V-90C-60 -150 60 -150 60 -90V-40',st=G,w=18)+C(0,40,20,G)+R(-6,48,12,40,G,4))
    g+=tl(760,470,'NÃO AUTORIZA A TRABALHAR',22,G,900,2)
    g+=rr(760,60,1,R(-150,-30,300,60,G,30,GOLD,5)+tl(0,8,'SEM PRORROGAÇÃO',20,IV,900,2))
    g+=R(110,490,330,50,IV,25,G,5)+tl(275,524,'FICHA: 20 DIAS PARA RESOLVER',17,G,900,1)
    return g
IM=[
 page(1350,IV,f"""{bracket(TERRA)}{kick('Imigração · Hoja 20',TERRA)}
 {title(f'Formou-se na Espanha? Veja a residência para {hl("buscar emprego ou empreender",TERRA)}',G,165,64,920)}
 {body('O que diz a Hoja 20 do Ministério de Inclusão para quem concluiu estudos universitários na Espanha.',G,500,34,900)}
 <div class=abs style="left:0;top:690px;width:1080px;height:660px;background:{G2};clip-path:polygon(0 8%,100% 0,100% 100%,0 100%)"></div>{full(i_cover(),540,740)}{foot(IV)}{swipe(IV,1262)}"""),
 sl2(1,7,G,IV,GOLD,'Quem pode pedir','Quem concluiu estudos superiores','Quem teve autorização de estância por estudos e concluiu, em instituição de ensino superior autorizada na Espanha, estudos de nível 6 do Marco Europeu de Qualificações (grau universitário).',i_quem(),TERRA,60),
 slB(SAND,G,TERRA,'Requisitos','Condições previstas na ficha','Sem antecedentes penais na Espanha e nos países onde viveu nos últimos 5 anos, seguro de saúde com entidade autorizada na Espanha e meios econômicos de 100% do IPREM mensal.',i_req(),G,66,450),
 sl2(3,7,TERRA,IV,'#F3D79A','Documentos','Documentos principais','Formulário EX-26, declaração sobre recursos, comprovante de conclusão do grau, passaporte válido e seguro de saúde. Documentos estrangeiros: tradução juramentada, com apostila ou legalização.',i_doc(),G,62),
 slB(IV,G,TERRA,'Como e quando','Pedido telemático','Pela sede eletrônica Mercurio, nos 60 dias anteriores ao vencimento da estância por estudos ou até 90 dias depois, com risco de sanção. Taxa: modelo 790, código 052.',i_pedir(),SAND,66,470),
 sl2(5,7,G2,IV,GOLD,'Duração','24 meses, sem prorrogação','Vale 24 meses, sem prorrogação, e não autoriza a trabalhar. Ao encontrar emprego ou iniciar o projeto, é preciso pedir a autorização correspondente. A ficha oficial prevê 20 dias para resolver.',i_dur(),TERRA,60),
 closing(1350,G,IV,GOLD,'Fonte: Ministerio de Inclusión, Hoja 20 (atualizada em setembro de 2025). Consulta em 30/12/2026.',top=.09)]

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
