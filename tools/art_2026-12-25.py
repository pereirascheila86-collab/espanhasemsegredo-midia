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

# ============ 25/12: REEL Alcalá de Henares ============
def arcada(x,y,n,aw,h,fill,hole):
    g=''
    for i in range(n):
        cx=x+i*aw
        g+=P(f'M{cx+8} {y+h} V{y+h*.45} Q{cx+aw/2} {y-h*.1} {cx+aw-8} {y+h*.45} V{y+h}Z',hole,G,4)
    return g
def livroA(x,y,s,c=IV,rot=0):
    return rr(x,y,s,P('M-90 -50Q-45 -70 0 -40Q45 -70 90 -50V50Q45 30 0 60Q-45 30 -90 50Z',c,G,6)+P('M0 -40V60',st=G,w=6)+''.join(P(f'M{-70+k*0} {-26+k*22}H-20',st=G,w=4,extra='opacity=".4"') for k in range(3)))
def c1():
    g=R(0,0,1080,800,G2)+sun_(880,170,70)
    g+=R(0,640,1080,160,G)+P('M0 640H1080',st=GOLD,w=6)
    g+=R(210,330,660,310,IV,6,G,7)+R(150,420,100,220,SAND,4,G,6)+R(830,420,100,220,SAND,4,G,6)
    g+=P('M210 330H870L540 200Z',TERRA,G,7)+C(540,290,26,GOLD,G,5)
    g+=arcada(235,470,6,100,170,IV,G)
    g+=''.join(R(x,440,26,60,G2,3) for x in (170,206,850,886))
    g+=''.join(R(250+k*110,360,50,64,G2,25) for k in range(6))
    g+=livroA(540,720,1.0,IV)
    g+=tx(540,60,'ALCALÁ DE HENARES',30,GOLD,900,6)
    return g
def c2():
    g=R(0,0,1080,800,SAND)
    g+=R(140,60,800,600,IV,16,G,8)
    for k in range(1,6): g+=P(f'M{140+k*133} 60V660',st=G,w=4,extra='opacity=".35"')
    for k in range(1,4): g+=P(f'M140 {60+k*150}H940',st=G,w=4,extra='opacity=".35"')
    blocks=[(0,0),(1,0),(3,0),(4,0),(0,1),(4,1),(0,3),(2,3),(5,3),(5,0),(1,3),(3,3)]
    for (i,j) in blocks: g+=R(150+i*133,70+j*150,113,130,TERRA if (i+j)%2==0 else G2,6)
    g+=R(150+2*133,70+1*150,133*2-20,130+150-20,GOLD,10,G,6)+tx(150+3*133-10,70+190,'PLAZA',28,G,900,4)+tx(150+3*133-10,70+232,'E COLÉGIOS',22,G,900,3)
    g+=rr(960,120,.8,C(0,0,50,'none',TERRA,6)+P('M0 -44L12 0L0 44L-12 0Z',TERRA)+tx(0,-62,'N',22,TERRA,900,0))
    g+=tx(500,742,'PRIMEIRA CIDADE PROJETADA SÓ PARA UMA UNIVERSIDADE',23,TERRA,900,3)
    return g
def c3():
    g=R(0,0,1080,800,TERRA)
    g+=C(540,380,300,G,IV,8)
    g+=P('M420 250Q470 200 520 230Q540 270 500 300Q450 310 420 290Z',G2)+P('M560 210Q620 190 660 240Q650 290 600 280Q570 260 560 210Z',G2)
    g+=P('M330 400Q380 360 420 420Q430 500 390 560Q340 520 330 400Z',G2)+P('M440 470Q490 450 520 520Q510 600 470 640Q430 590 440 470Z',G2)
    g+=P('M610 420Q690 400 740 460Q720 540 660 560Q610 520 610 420Z',G2)
    g+=P('M470 250Q540 90 760 230',st=GOLD,w=8,extra='stroke-dasharray="4 18"')+P('M430 540Q300 700 190 600',st=GOLD,w=8,extra='stroke-dasharray="4 18"')
    g+=C(470,255,16,GOLD,G,4)+C(390,470,16,GOLD,G,4)+C(750,235,14,SAND,G,4)+C(190,600,14,SAND,G,4)
    g+=livroA(900,640,.8,IV,10)+livroA(170,150,.7,IV,-12)
    g+=tx(540,60,'EUROPA E AMÉRICAS',30,SAND,900,6)
    return g
def moinho(x,y,s,c=IV):
    pa=''.join(rr(0,0,1,P('M-16 -8H16L12 -210H-12Z',c,G,5)+P('M-4 -30V-190M4 -30V-190',st=G,w=2),a) for a in (30,120,210,300))
    return rr(x,y,s,P('M-70 150L-46 -60H46L70 150Z',SAND,G,7)+P('M-60 -60Q0 -130 60 -60Z',TERRA,G,7)+R(-18,80,36,70,G,18)+rr(0,-70,1,pa)+C(0,-70,14,GOLD,G,5))
def pena(x,y,s,rot=0):
    return rr(x,y,s,P('M0 0C60 -90 150 -150 230 -190C190 -120 140 -50 60 10Z',IV,G,6)+P('M0 0L-44 44',st=G,w=8)+P('M30 -30C90 -80 140 -120 200 -170',st=G,w=3,extra='opacity=".5"'),rot)
def c4():
    g=R(0,0,1080,800,SAND)+sun_(220,160,60)
    g+=R(0,660,1080,140,G2)+P('M0 660H1080',st=GOLD,w=6)
    g+=moinho(690,650,1.6)
    g+=livroA(300,700,1.1,IV)+pena(130,560,1.0,-10)
    g+=tx(540,60,'CERVANTES · DOM QUIXOTE',30,TERRA,900,5)
    return g
CC=[
 jr(G,GOLD,IV,f'A primeira cidade pensada como {hl("universidade",GOLD)}','Segundo a UNESCO, Alcalá de Henares foi a primeira cidade projetada e construída apenas para sediar uma universidade.',c1(),600,900),
 jr(IV,TERRA,G,f'Perto de Madri, {hl("Patrimônio Mundial",TERRA)}','A UNESCO inscreveu a Universidade e o Recinto Histórico de Alcalá de Henares em 1998. O sítio fica a cerca de 30 km de Madri.',c2(),590,880),
 jr(TERRA,SAND,IV,f'Um modelo para {hl("Europa e Américas",SAND)}','Segundo a UNESCO, a cidade universitária planejada de Alcalá serviu de modelo na Europa e nas Américas. Foi fundada pelo cardeal Cisneros, no início do século XVI.',c3(),620,900),
 jr(SAND,TERRA,G,f'Uma ligação com {hl("Cervantes",TERRA)}','Um dos critérios da UNESCO liga o sítio aos avanços da linguística e a Miguel de Cervantes e ao Dom Quixote.',c4(),560,900),
 closing(1920,G,IV,GOLD,'Fonte: UNESCO, Centro do Patrimônio Mundial,<br>Alcalá de Henares. Consulta em 25/12/2026.',logo=460,serif_sz=88,top=.17)]

# ============ 25/12: IMIGRAÇÃO custo de vida (INE) ============
def etiqueta(x,y,s,t,c,fg=IV,rot=-8):
    return rr(x,y,s,P('M-120 -60H70L130 0L70 60H-120Z',c,G,7)+C(88,0,12,G2)+tx(-20,18,t,56,fg,900,0),rot)
def cesta(x,y,s):
    return rr(x,y,s,P('M-90 -20H90L70 90H-70Z',GOLD,G,7)+P('M-60 -20Q0 -120 60 -20',st=G,w=9)+''.join(P(f'M{k} -10V80',st=G,w=5,extra='opacity=".4"') for k in (-40,0,40))+E_(-30,-40,20,26,TERRA,G,4)+E_(34,-44,18,24,IV,G,4))
def i_c():
    g=R(0,0,1080,560,G2)+star(100,70,14,GOLD)+star(990,90,12,GOLD)+star(540,50,10,GOLD)
    g+=R(0,470,1080,90,G)+P('M0 470H1080',st=GOLD,w=6)
    g+=etiqueta(300,320,1.7,'€',TERRA)+cesta(760,360,1.9)+coin(560,150,52)+coin(930,170,40)
    return g
def termo(x,y,s,v):
    return rr(x,y,s,R(-30,-150,60,250,IV,30,G,7)+C(0,100,52,TERRA,G,7)+R(-12,-60,24,160,TERRA,12)+''.join(P(f'M42 {-120+k*40}H70',st=IV,w=6) for k in range(5)))
def i_2():
    g=R(0,0,1080,470,TERRA)+termo(250,260,1.25,1)
    g+=tx(700,250,'4,0%',170,IV,900,0)+tx(700,320,'TAXA ANUAL · IPC GERAL',26,SAND,900,4)+tx(700,375,'NOVEMBRO DE 2026',24,IV,900,4)
    return g
def seta_baixo(x,y,s,c):
    return rr(x,y,s,P('M-40 -90H40V0H90L0 100L-90 0H-40Z',c,G,7))
def i_3():
    g=R(0,0,1080,470,G2)+seta_baixo(250,240,1.5,GOLD)
    g+=tx(700,250,'−0,6%',150,IV,900,0)+tx(700,320,'TAXA MENSAL · IPC GERAL',26,SAND,900,4)+tx(700,375,'NOVEMBRO DE 2026',24,GOLD,900,4)
    return g
def carro(x,y,s):
    return rr(x,y,s,P('M-150 40V-10Q-140 -30 -100 -34L-60 -90Q-50 -104 -30 -104H70Q90 -104 100 -90L130 -34Q160 -30 160 -4V40Z',TERRA,G,7)+P('M-46 -86H62L88 -36H-78Z',SAND,G,5)+C(-80,44,30,G,IV,7)+C(100,44,30,G,IV,7))
def i_4():
    g=R(0,0,1080,580,G)+R(0,500,1080,80,G2)+P('M0 500H1080',st=GOLD,w=6)+carro(270,400,1.5)
    g+=tx(740,260,'6,5%',170,GOLD,900,0)+tx(740,330,'TAXA ANUAL · TRANSPORTE',26,IV,900,4)+tx(740,385,'NOVEMBRO DE 2026',24,SAND,900,4)
    return g
def prato(x,y,s):
    return rr(x,y,s,C(0,0,100,IV,G,8)+C(0,0,64,'none',G,4)+R(-150,-90,16,180,GOLD,8)+R(134,-90,16,180,GOLD,8))
def cama(x,y,s):
    return rr(x,y,s,R(-110,-10,220,70,IV,10,G,7)+R(-110,-70,60,130,TERRA,10,G,7)+R(-40,-40,80,40,SAND,12,G,6)+R(-110,60,16,40,G,3)+R(94,60,16,40,G,3))
def i_5():
    g=R(0,0,1080,470,TERRA)+prato(190,150,.9)+cama(250,370,.9)
    g+=tx(740,240,'4,4%',160,IV,900,0)+tx(740,305,'RESTAURANTES E ALOJAMENTO',24,SAND,900,3)+tx(740,355,'TAXA ANUAL · NOV. 2026',24,IV,900,3)
    return g
def i_6():
    g=R(0,0,1080,470,TERRA)
    g+=rr(300,260,1,P('M0 -160V100M-60 112H60',st=IV,w=14)+P('M-170 -80H170',st=IV,w=14)+P('M-170 -80L-210 20M-170 -80L-130 20M170 -80L130 20M170 -80L210 20',st=IV,w=6)+P('M-210 20Q-170 76 -130 20Z',GOLD,IV,6)+P('M130 20Q170 76 210 20Z',GOLD,IV,6)+C(0,-164,16,GOLD,IV,5))
    g+=cesta(110,70,.6)+etiqueta(230,50,.5,'€',G,IV,8)
    g+=tx(780,200,'SEU',60,IV,900,6)+tx(780,280,'ORÇAMENTO',60,GOLD,900,3)+tx(780,350,'DEPENDE DE VOCÊ',24,SAND,900,4)
    return g
IM=[
 page(1350,G,f"""{bracket(GOLD)}{kick('Imigração · Custo de vida',GOLD)}
 {title(f'Custo de vida na Espanha: {hl("o que o INE mostra",GOLD)}',IV,165,66,920)}
 {body('Dados do Instituto Nacional de Estadística sobre os preços em novembro de 2026.',IV,500,34,900)}
 <div class=abs style="left:0;top:650px;width:1080px;height:610px;background:{G2};clip-path:polygon(0 6%,100% 0,100% 94%,0 100%)"></div>{full(i_c(),560,680)}{foot(IV)}{swipe(IV,1262)}"""),
 sl2(1,7,IV,G,TERRA,'Preços','Alta de 4,0% em 12 meses','Segundo o INE, a taxa anual do IPC geral em novembro de 2026 foi de 4,0%, nove décimas abaixo da registrada em outubro.',i_2(),G2,66),
 slB(SAND,G,TERRA,'Preços','No mês, queda de 0,6%','A taxa mensal do IPC geral foi de −0,6% em novembro de 2026, segundo o Instituto Nacional de Estadística.',i_3(),G2,66,470),
 sl2(3,7,TERRA,IV,SAND,'Transporte','Transporte: alta anual de 6,5%','O INE informa que a taxa anual do grupo transporte foi de 6,5% em novembro de 2026.',i_4(),G,62),
 slB(IV,G,TERRA,'Restaurantes','Restaurantes e alojamento: 4,4%','No grupo de restaurantes e serviços de alojamento, o INE registra taxa anual de 4,4% em novembro de 2026.',i_5(),TERRA,62,470),
 slB(G,IV,GOLD,'Atenção','Índice não é orçamento','Os números mostram a variação de preços, não quanto custa viver em cada cidade. Para planejar, consulte as tabelas do INE e os valores do seu local.',i_6(),TERRA,66,470),
 closing(1350,SAND,G,TERRA,'Fonte: Instituto Nacional de Estadística (INE),<br>nota de imprensa do IPC de novembro de 2026. Consulta em 25/12/2026.',top=.09)]
async def main():
    sets={'imigracao':(IM,1350),'cultura':(CC,1920)}
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for k,(lst,h) in sets.items():
            pg=await b.new_page(viewport={'width':1080,'height':h})
            for i,htm in enumerate(lst):
                await pg.set_content(htm); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(400)
                await pg.screenshot(path=OUT+f'{k}-{i+1}.png')
        await b.close()
asyncio.run(main())
