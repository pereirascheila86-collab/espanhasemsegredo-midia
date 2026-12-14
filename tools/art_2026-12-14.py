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



# ===== 14/12 =====
def tx(x,y,t,fs,c,w=800,ls=3): return T(x,y,t,fs,c,'Inter',w,ls)
def serif(x,y,t,fs,c,ls=0): return T(x,y,t,fs,c,'Lora',700,ls)
def full(art,h,y=0,w=1080): return svg(f'0 0 {w} {h}',art,w,h,f'left:0;top:{y}px')
def rr(x,y,s,inner,rot=0): return g_(x,y,s,inner,rot)
def swipe(c,y=1262): return at(790,y,f'<span class=kick style="color:{c};font-size:25px">Deslize →</span>',240)
def E_(x,y,rx,ry,fill,st=None,w=0,rot=0):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" transform="rotate({rot} {x} {y})" fill="{fill}"'+(f' stroke="{st}" stroke-width="{w}"' if st else '')+'/>'
def hl(t,c): return f'<span style="color:{c};font-style:italic">{t}</span>'

# ---------- NOTÍCIA: mesa de negociação ----------
def chair(x,y,c,flip=1):
    return f'<g transform="translate({x} {y}) scale({flip} 1)">'+R(-90,-230,44,300,c,20,G,7)+R(-90,40,190,44,c,14,G,7)+P('M-72 84L-90 190M80 84L98 190',st=G,w=18)+'</g>'
def ncover():
    g=E_(540,470,520,120,G)
    g+=chair(150,330,TERRA,1)+chair(930,330,GOLD,-1)
    g+=E_(540,380,330,84,SAND,GOLD,9)+R(510,450,60,120,GOLD,6,G,6)+E_(540,575,160,30,GOLD,G,6)
    g+=rr(540,330,1,R(-120,-70,240,140,IV,10,G,6)+P('M-90 -30H90M-90 5H90M-90 40H20',st=G,w=9,extra='opacity=".4"'),-5)
    g+=rr(360,350,1,R(-26,-40,52,60,IV,8,G,5)+P('M26 -26q34 0 24 30-8 14-24 10',st=G,w=6))+rr(730,350,1,R(-26,-40,52,60,IV,8,G,5)+P('M26 -26q34 0 24 30-8 14-24 10',st=G,w=6))
    g+=C(540,110,92,IV,GOLD,8)+serif(540,146,'?',110,TERRA)
    return g
def n_hoje():
    g=C(290,260,190,IV,GOLD,12)+''.join(P(f'M{290+math.sin(i*math.pi/6)*150:.0f} {260-math.cos(i*math.pi/6)*150:.0f}L{290+math.sin(i*math.pi/6)*168:.0f} {260-math.cos(i*math.pi/6)*168:.0f}',st=G,w=8) for i in range(12))
    g+=P('M290 260L211 214',st=TERRA,w=20)+P('M290 260V120',st=G,w=14)+C(290,260,18,GOLD,G,6)
    g+=serif(290,540,'10h',84,GOLD)
    g+=rr(770,250,1,R(-170,-120,340,250,GOLD,18,G,8)+P('M-170 -120V-160H-30L10 -120Z',GOLD,G,8)+R(-130,-80,260,170,IV,8,G,5)+tx(0,-20,'REPASSE',40,G,900,4)+tx(0,32,'DE PODERES',28,TERRA,800,3),4)
    g+=P('M590 470H930M890 440L932 470L890 500',st=IV,w=14)
    return g
def n_com():
    g=rr(540,280,1,R(-300,-260,600,520,IV,16,G,8)+tx(0,-180,'COMUNICADO',46,G,900,8)+tx(0,-130,'10 DE DEZEMBRO',26,TERRA,800,4)
      +''.join(P(f'M-230 {-70+i*48}H{230-(i%3)*70}',st=G,w=12,extra='opacity=".28"') for i in range(4))
      +R(-230,140,460,50,SAND,25,G,5)+R(-224,146,250,38,G2,19)+tx(0,235,'EM ANDAMENTO',26,G,800,4))
    g+=rr(880,90,1,C(0,0,62,GOLD,G,7)+P('M-28 0H28M0 -28V28',st=G,w=10))
    return g
def n_dif():
    g=R(524,90,32,450,GOLD,8,G,6)+E_(540,545,220,30,G)
    g+=rr(370,170,1,P('M180 -62H-170L-250 0L-170 62H180Z',TERRA,G,8)+tx(-20,-4,'VOX',42,IV,900,6)+tx(-20,38,'suprimir o arraigo',28,IV,700,0))
    g+=rr(710,340,1,P('M-180 -62H170L250 0L170 62H-180Z',G2,G,8)+tx(20,-4,'PP',42,IV,900,6)+tx(20,38,'arraigo excepcional',28,IV,700,0))
    g+=C(540,70,30,TERRA,G,6)
    return g
def n_lei():
    g=rr(390,290,1,R(-220,-270,440,540,IV,14,G,8)+R(-220,-270,440,90,G,14)+tx(0,-210,'NORMA VIGENTE',34,GOLD,900,3)
      +''.join(P(f'M-160 {-120+i*56}H{160-(i%2)*90}',st=G,w=12,extra='opacity=".28"') for i in range(5)),-3)
    g+=rr(560,440,1,R(-190,-58,380,116,IV,14,G2,11)+tx(0,20,'EM VIGOR',54,G2,900,5),-10)
    g+=rr(870,250,1,R(-100,-130,200,260,SAND,12,G,6)+tx(0,-70,'PROPOSTA',27,TERRA,900,2)+P('M-64 -20H64M-64 20H64M-64 60H10',st=TERRA,w=9,extra='stroke-dasharray="14 16"'),10)
    return g
def n_cal():
    g=rr(320,290,1,R(-220,-210,440,440,IV,26,G,8)+R(-220,-210,440,110,TERRA,26)+tx(0,-136,'DEZEMBRO',42,IV,900,6)+serif(0,110,'23',200,G)+tx(0,180,'NOVAS CORTES',28,TERRA,800,4)+C(-120,-210,20,GOLD,G,6)+C(120,-210,20,GOLD,G,6))
    g+=rr(800,330,1,R(-170,-170,340,340,SAND,26,G,8)+tx(0,-100,'INVESTIDURA',31,G,900,3)+serif(0,80,'?',190,TERRA)+tx(0,138,'SEM DATA',28,G,800,4))
    return g
def nslide(bg,fg,acc,k,tt,txt,art,band):
    return page(1350,bg,f"""{bracket(acc)}{kick(k,acc)}{title(tt,fg,166,70,880)}{rule(372,acc)}{body(txt,fg,404,40,900)}
    <div class=abs style="left:40px;top:610px;width:1000px;height:580px;border-radius:500px 500px 24px 24px;background:{band}"></div>{full(art,580,620)}{foot(fg)}""")
NT=[
 page(1350,G2,f"""{bracket(GOLD)}{kick('Notícia · Novo governo',GOLD)}
 {title(f'PP e Vox negociam o governo. {hl("E a imigração?",GOLD)}',IV,190,86,900)}
 {body('O que há de concreto em 14 de dezembro de 2026.',SAND,530,36,860)}{full(ncover(),600,622)}{foot(IV)}{swipe(GOLD,1190)}"""),
 nslide(G,IV,GOLD,'Hoje na Moncloa','Começa o repasse de poderes','Pedro Sánchez e Alberto Núñez Feijóo marcaram reunião para as 10h desta segunda, 14/12.',n_hoje(),G2),
 nslide(IV,G,TERRA,'O que PP e Vox disseram','Avanço, sem acordo fechado','Em comunicado de 10/12, os partidos disseram avançar no programa. A forma de governar juntos ainda não foi tratada.',n_com(),SAND),
 nslide(SAND,G,TERRA,'Imigração','Há diferenças entre os dois','Segundo a imprensa, o Vox defende suprimir o arraigo; o PP quer mantê-lo apenas como via excepcional.',n_dif(),IV),
 nslide(TERRA,IV,SAND,'Para quem é estrangeiro','Proposta não é lei','O que se negocia não altera, por si, a sua situação. Mudanças precisam ser aprovadas e publicadas oficialmente.',n_lei(),G),
 nslide(G2,IV,GOLD,'Calendário','O que vem agora','Congresso e Senado têm sessão constitutiva em 23 de dezembro. A investidura ainda não tem data oficial.',n_cal(),G),
 closing(1350,IV,G,TERRA,'Fontes: El Debate (11/12), El Independiente (10/12),<br>Infomigrante (9/12) e Infobae (9/12). Consulta em 14/12/2026.',top=.09)]

# ---------- IMIGRAÇÃO: do diploma ao trabalho ----------
def cap_(x,y,s,rot=0): return rr(x,y,s,P('M-190 -20L0 -100L190 -20L0 60Z',G,GOLD,8)+P('M-100 25V95C-50 140 50 140 100 95V25L0 68Z',G2,G,8)+P('M150 -3V100',st=GOLD,w=10)+R(134,95,32,54,GOLD,6),rot)
def case_(x,y,s,c=TERRA): return rr(x,y,s,P('M-60 -90V-128H60V-90',st=G,w=18)+R(-180,-90,360,240,c,28,G,9)+P('M-180 10H180',st=G,w=9)+R(-34,-12,68,48,GOLD,8,G,6))
def icov():
    g=C(540,300,290,SAND)
    g+=cap_(290,190,1,-10)+case_(760,390,1)
    g+=P('M290 370C300 520 420 540 540 500',st=G,w=13,extra='stroke-dasharray="4 30"')+P('M512 470L556 496L520 532',st=G,w=13)
    return g
def q_quem():
    g=''
    for i,(c,l) in enumerate([(G2,'SUPERIOR'),(TERRA,'SECUNDÁRIO'),(GOLD,'FORMAÇÃO'),(G,'SAÚDE')]):
        x=190+i*233
        g+=R(x-100,150,200,330,IV,100,GOLD,7)+C(x,270,58,c)+person(x,284,IV,.75)+tx(x,420,l,23,G,900,1)
    g+=cap_(540,75,.45)
    return g
def q_req():
    g=rr(540,290,1,R(-250,-240,500,500,IV,30,G,9)+R(-90,-276,180,70,GOLD,16,G,7)
      +''.join(check(-160,-120+i*120,38,G2,IV)+P(f'M-85 {-132+i*120}H170M-85 {-100+i*120}H90',st=G,w=13,extra='opacity=".35"') for i in range(3)))
    g+=rr(880,420,1,C(0,0,80,TERRA,G,7)+star(0,0,44,IV))
    return g
def q_aj():
    g=rr(350,300,1,R(-220,-250,440,500,IV,18,G,9)+tx(0,-170,'CONTRATO',46,G,900,6)+''.join(P(f'M-160 {-100+i*52}H{160-(i%2)*70}',st=G,w=11,extra='opacity=".3"') for i in range(5))
      +P('M-150 190q30 -50 55 -8t55 -6 60 4',st=TERRA,w=9)+P('M-160 205H50',st=G,w=5),-4)
    g+=rr(800,320,1,R(-130,-190,260,380,G2,8,G,8)+''.join(R(-92+i*68,-150+j*80,46,52,SAND,4) for i in range(3) for j in range(3))+R(-34,110,68,80,GOLD,4,G,5)+P('M-150 -190H150',st=G,w=18))
    g+=rr(600,480,1,C(0,0,66,GOLD,G,8)+serif(0,26,'€',76,G))
    return g
def q_pr():
    g=R(190,250,700,290,IV,8,G,9)+R(240,330,180,210,G2,6,G,7)+R(470,330,370,130,SAND,6,G,7)+P('M655 330V460M470 395H840',st=G,w=5)
    g+=''.join(P(f'M{170+i*123} 160H{293+i*123}V250q-61 56 -123 0Z',TERRA if i%2 else GOLD,G,7) for i in range(6))
    g+=R(330,80,420,80,G,14,GOLD,6)+tx(540,134,'MEU NEGÓCIO',36,IV,900,4)
    g+=case_(940,480,.38,GOLD)
    return g
def q_onde():
    g=rr(300,300,1,R(-210,-170,420,290,G,22,GOLD,8)+R(-180,-142,360,234,IV,8)+tx(0,-60,'MERCURIO',40,G,900,4)+R(-130,-20,260,56,TERRA,28)+tx(0,18,'EX-26',34,IV,900,3)+P('M-270 130H270L230 180H-230Z',GOLD,G,8))
    g+=rr(810,290,1,C(0,0,170,IV,TERRA,12)+serif(0,30,'3',160,G)+tx(0,92,'MESES',34,TERRA,900,5))
    g+=tx(810,530,'PREVISTOS NA FICHA',26,G,800,2)
    return g
def path_(i,c,done):
    g=P('M150 30H930',st=c,w=6,extra='opacity=".45"')
    for k in range(5):
        x=150+k*195; on=(k==i)
        g+=C(x,30,24 if on else 13,done if on else c)+(C(x,30,9,c) if on else '')
    return full(g,60,1152)
def islide(i,bg,fg,acc,tt,txt,art,panel):
    return page(1350,bg,f"""{bracket(acc)}{kick('Estudos → trabalho',acc)}
    <div class=abs style="left:40px;top:160px;width:1000px;height:580px;border-radius:40px;background:{panel}"></div>{full(art,580,160)}
    {title(tt,fg,772,66,920)}{rule(870,acc)}{body(txt,fg,904,38,920)}{path_(i,fg,acc)}{foot(fg)}""")
IM=[
 page(1350,IV,f"""{bracket(TERRA)}{kick('Imigração · Estudos e trabalho',TERRA)}{full(icov(),620,160)}
 {title(f'Estudou na Espanha e quer ficar para {hl("trabalhar?",TERRA)}',G,815,80,920)}
 {body('A modificação prevista na ficha oficial (Hoja 58).',INK,1115,34,700)}{foot(G)}{swipe(TERRA,1120)}"""),
 islide(0,G,IV,GOLD,'Quem pode mudar','Quem tem estância por estudos superiores, ensino secundário, atividades formativas ou formação sanitária especializada.',q_quem(),G2),
 islide(1,SAND,G,TERRA,'Requisitos gerais','Estudos concluídos, sem antecedentes penais e sem compromisso de não retorno. Há restrição para bolsistas de cooperação.',q_req(),IV),
 islide(2,TERRA,IV,SAND,'Por conta alheia','Contrato assinado, salário que respeite o mínimo legal e empregador inscrito na Seguridad Social, em dia com o Fisco.',q_aj(),G),
 islide(3,IV,G,TERRA,'Por conta própria','Cumprir as exigências legais da atividade, ter qualificação ou experiência e investimento suficiente.',q_pr(),SAND),
 islide(4,G2,IV,GOLD,'Onde e quanto tempo','Formulário EX-26, pelo Mercurio ou na Oficina de Extranjería. A ficha prevê resolução em 3 meses; validade inicial de 1 ano.',q_onde(),SAND),
 closing(1350,G,IV,GOLD,'Fonte: Ministerio de Inclusión, Seguridad Social y Migraciones,<br>Hoja 58 (atualizada em abril de 2026). Consulta em 14/12/2026.')]

# ---------- REEL: Belén de Salzillo ----------
def creel(bg,acc,fg,tt,txt,art,by,ay=850):
    return reel(bg,acc,fg,title(tt,fg,240,82,900)+body(txt,fg,by,46)+full(art,840,ay))
def figure(x,y,s,robe,mantle=None,staff=False,halo=False):
    g=''
    if halo: g+=C(0,-190,66,'none',GOLD,9)
    g+=P('M-34 -150C-80 -60 -100 60 -110 150H110C100 60 80 -60 34 -150Z',robe,G,7)
    if mantle: g+=P('M-34 -150C-90 -90 -112 40 -116 150H-40C-40 40 -20 -60 -6 -148Z',mantle,G,6)
    g+=C(0,-190,42,SAND,G,7)
    if staff: g+=P('M104 -200V150M104 -200q0 -44 -40 -32',st=GOLD,w=13)
    return rr(x,y,s,g)
def sheep(x,y,s=1): return rr(x,y,s,P('M-40 30V70M30 30V70',st=G,w=11)+E_(0,0,72,48,IV,G,7)+E_(76,-24,28,24,TERRA,G,6))
def b1():
    g=P('M130 800V330C130 -10 950 -10 950 330V800Z',G2,GOLD,12)
    g+=star(540,190,66,GOLD)+P('M540 270L470 420H610Z',GOLD,None,0,'opacity=".25"')
    for x,y in [(300,250),(790,240),(380,140),(720,130),(250,390),(840,380)]: g+=C(x,y,7,IV)
    g+=P('M270 460L540 360L810 460',st=GOLD,w=18)+P('M320 450V700M760 450V700',st=GOLD,w=14)
    g+=figure(390,590,1,G,TERRA,halo=True)+figure(700,590,1,TERRA,GOLD,True,True)
    g+=R(470,680,140,70,GOLD,10,G,7)+C(540,662,30,SAND,G,6)+P('M476 668Q540 716 604 668',st=IV,w=18)
    g+=R(130,740,820,60,G,0)
    return g
def b2():
    g=R(90,620,900,44,GOLD,8,G,7)+P('M160 664V800M920 664V800',st=GOLD,w=26)
    g+=R(330,560,220,60,SAND,10,G,6)+figure(440,410,1.05,TERRA,None)
    g+=rr(690,520,1,P('M-10 100L30 -110L54 -106L20 104Z',SAND,G,6)+P('M30 -110L52 -178L68 -172L54 -106Z',IV,G,6),18)
    g+=rr(830,540,1,R(-60,-30,120,110,G2,14,G,7)+P('M-30 -30L-54 -150M0 -30V-170M30 -30L56 -146',st=GOLD,w=13))
    g+=rr(200,480,1,R(-90,-130,180,260,IV,8,G,7)+tx(0,-70,'1776',40,TERRA,900,2)+P('M-56 -30H56M-56 10H56M-56 50H20',st=G,w=9,extra='opacity=".35"'),-7)
    g+=rr(810,200,1,C(0,0,110,IV,GOLD,10)+serif(0,4,'S',120,G)+tx(0,62,'SALZILLO',24,TERRA,900,3))
    return g
def b3():
    g=R(100,60,880,720,G,30,GOLD,9)
    g+=figure(430,470,1.7,TERRA,G2,True)
    g+=R(740,150,110,580,SAND,10,GOLD,6)+''.join(P(f'M740 {175+i*26}h{50 if i%5==0 else 28}',st=G,w=5) for i in range(21))
    g+=tx(905,450,'30',64,GOLD,900,0)+tx(905,500,'cm',40,IV,800,0)
    return g
def b4():
    g=R(0,520,1080,300,G)+P('M0 560C220 440 380 540 560 500S900 420 1080 500V560Z',G2)
    g+=rr(830,380,1,R(-140,-120,280,260,IV,6,G,8)+P('M-170 -120L0 -240L170 -120Z',TERRA,G,8)+R(-40,30,80,110,G,40)+R(-105,-60,52,56,GOLD,4,G,5)+R(52,-60,52,56,GOLD,4,G,5))
    g+=rr(150,330,1,P('M0 220C10 80 -6 -20 10 -100',st=TERRA,w=26)+''.join(P(f'M10 -100Q{dx*.5} {dy-60} {dx} {dy}',st=GOLD,w=18) for dx,dy in [(-140,-60),(-100,-170),(20,-200),(130,-160),(150,-50)]))
    g+=figure(330,580,.85,TERRA,GOLD,True)+figure(560,600,.75,IV,TERRA)+rr(560,475,1,E_(0,0,54,24,GOLD,G,6))
    g+=sheep(720,660,1)+sheep(900,690,.85)+sheep(180,720,.8)
    for x,y in [(380,80),(640,130),(520,240)]: g+=star(x,y,26,TERRA)
    return g
CC=[
 creel(G,GOLD,IV,f'Em Múrcia, um {hl("presépio",GOLD)} é peça de museu','O Belén de Salzillo é uma das obras do Museu Salzillo.',b1(),590),
 creel(SAND,TERRA,G,f'Uma encomenda de um {hl("nobre murciano",TERRA)}','Jesualdo Riquelme encomendou a obra. Salzillo trabalhou nela entre 1776 e 1783; o discípulo Roque López a completou.',b2(),560),
 creel(TERRA,SAND,IV,f'Figuras de cerca de {hl("30&nbsp;cm",SAND)}','São de barro policromado; há também peças de madeira com linho e tecido colado.',b3(),560),
 creel(IV,TERRA,G,f'O século XVIII {hl("em miniatura",TERRA)}','Ao lado das cenas bíblicas, aparecem tipos populares e cenas do cotidiano da época.',b4(),560),
 closing(1920,G2,IV,GOLD,'Fonte: Museo Salzillo, Murcia (museosalzillo.es).<br>Consulta em 14/12/2026.',logo=460,serif_sz=88,top=.17)]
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
