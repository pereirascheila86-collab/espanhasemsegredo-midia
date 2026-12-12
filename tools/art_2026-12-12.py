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


# ===== 12/12 =====
def tx(x,y,t,fs,c,w=800,ls=3): return T(x,y,t,fs,c,'Inter',w,ls)
def serif(x,y,t,fs,c): return T(x,y,t,fs,c,'Lora')
def env(x,y,s,rot=0,f=IV): return g_(x,y,s,R(-70,-46,140,92,f,8,G,5)+P('M-68 -42L0 10L68 -42',st=G,w=5)+R(34,8,22,24,TERRA,3)+P('M-52 26H-8',st=G,w=5),rot)
def urn(x,y,s,c=G2): return g_(x,y,s,R(-130,-20,260,190,c,16,GOLD,6)+R(-150,-52,300,40,G,10,GOLD,6)+R(-56,-40,112,12,IV,6)+env(0,-96,.9,-8)+C(0,76,42,'none',GOLD,6)+P('M-18 76L-4 92L22 60',st=IV,w=10))
def globe(x,y,r,fill,line): return C(x,y,r,fill,line,6)+E_(x,y,r*.45,r,'none',line,4)+P(f'M{x-r} {y}H{x+r}M{x-r*.86} {y-r*.5}H{x+r*.86}M{x-r*.86} {y+r*.5}H{x+r*.86}',st=line,w=4)
def pin(x,y,s,c): return g_(x,y,s,P('M0 0C-34 -36 -34 -76 0 -80C34 -76 34 -36 0 0Z',c,G,4)+C(0,-52,11,IV))
def band(art,y,h): return svg(f'0 0 1080 {h}',art,1080,h,f'left:0;top:{y}px')

def n_cover():
    g=R(0,0,1080,690,G)+globe(190,250,130,G2,GOLD)+pin(160,250,.9,TERRA)
    g+=P('M230 200C420 40 640 60 790 270',st=SAND,w=7,extra='stroke-dasharray="4 20"')
    g+=env(400,132,.95,-14)+env(580,158,.75,12,SAND)+urn(800,440,1.1)
    for i in range(8): g+=star(60+i*137,610+(i%3)*14,9,GOLD)
    return g+R(0,668,1080,22,GOLD)+tx(300,530,'VOTO NO EXTERIOR',30,SAND,800,6)
def n_melilla():
    g=R(0,0,1080,470,SAND)+sun_(930,90,42)
    g+=P('M80 400V250H120V220H160V250H200V220H240V250H300V400Z',TERRA,G,6)+P('M300 400V290H340V265H380V290H420V265H460V290H500V400Z',GOLD,G,6)
    g+=R(150,120,56,100,IV,4,G,6)+P('M140 120L178 82L216 120Z',G2,G,5)+C(178,156,13,GOLD)
    g+=P('M150 400C150 340 230 340 230 400Z',G)+waves(420,G2,2,26,8,0,1080)
    g+=g_(760,230,1,R(-190,-110,380,220,IV,18,G,7)+cross(0,-34,46)+tx(0,54,'RECURSOS',32,G,800,4)+tx(0,92,'REJEITADOS',32,TERRA,800,4),-5)
    return g+tx(350,80,'MELILLA',52,G,800,10)
def n_prazo():
    g=R(0,0,1080,470,G2)+globe(200,235,150,G,GOLD)
    for x,y,r in [(420,130,-12),(470,320,10),(580,215,-4)]: g+=env(x,y,.95,r)
    g+=C(830,215,160,IV,GOLD,12)+C(830,215,132,'none',G,3)
    for i in range(12):
        a=i*math.pi/6
        g+=P(f'M{830+112*math.cos(a):.0f} {215+112*math.sin(a):.0f}L{830+128*math.cos(a):.0f} {215+128*math.sin(a):.0f}',st=G,w=6)
    g+=P('M830 215V120M830 215L898 242',st=TERRA,w=12)+C(830,215,12,G)
    return g+R(670,382,320,66,TERRA,33,GOLD,5)+tx(830,426,'FORA DO PRAZO',26,IV,800,3)
def n_falta():
    g=R(0,0,1080,470,G)
    for i in range(7):
        y=370-i*44; dx=(i%3)*16-16
        g+=R(110+dx,y,360,52,[IV,SAND][i%2],6,G2,5)+R(140+dx,y-14,100,16,GOLD,5)
    g+=serif(760,220,'+40',180,IV)+tx(760,286,'RECURSOS DO VOX',30,SAND,800,4)+tx(760,326,'SOBRE O VOTO EXTERIOR',24,SAND,800,3)
    return g+R(600,362,320,70,TERRA,35,GOLD,5)+tx(760,408,'ATÉ 11/12',28,IV,800,4)
def n_cortes():
    g=R(0,0,1080,470,SAND)
    g+=P('M70 150L320 50L570 150Z',IV,G,7)+C(320,112,20,GOLD,G,5)+R(80,150,480,32,IV,0,G,6)
    for i in range(6): g+=R(104+i*84,182,34,200,IV,6,G,5)
    g+=R(276,270,88,112,G,4)+P('M50 382H590V408H50Z',G2)+P('M24 408H616V436H24Z',G)
    g+=R(680,70,310,330,IV,24,G,7)+R(680,70,310,86,TERRA,24)+R(680,126,310,30,TERRA)
    return g+tx(835,128,'DEZEMBRO',34,IV,800,4)+serif(835,298,'23',140,G)+tx(835,366,'10 HORAS',32,TERRA,800,4)
def n_cera():
    g=R(0,0,1080,470,TERRA)
    g+=g_(280,235,1,R(-150,-180,300,360,G,22,GOLD,8)+globe(0,-40,72,G,IV)+tx(0,86,'CERA',62,IV,800,8)+tx(0,132,'CENSO NO EXTERIOR',19,SAND,800,2),-6)
    pts=[(600,170),(760,290),(880,130),(980,330)]
    g+=P('M600 170L760 290L880 130L980 330',st=SAND,w=6,extra='stroke-dasharray="4 18"')
    for i,(x,y) in enumerate(pts): g+=C(x,y+44,54,G2)+person(x,y+40,[IV,SAND,GOLD,IV][i],.8)+pin(x+44,y-12,.6,GOLD)
    return g
def nsheet(bg,fg,acc,k,tt,art,txt):
    return page(1350,bg,f"""{bracket(acc)}{kick(k,acc)}{title(tt,fg,166,68,880)}{band(art,390,470)}
    {rule(900,acc)}{body(txt,fg,936,42,920)}{foot(fg)}""")
NT=[
 page(1350,IV,f"""{band(n_cover(),0,690)}{at(80,738,f'<span class=kick style="color:{TERRA}">Notícia · Eleições 29N</span>')}
 {title(f'Junta Electoral rejeita recursos sobre <span style="color:{TERRA};font-style:italic">Melilla</span> e parte do voto exterior',G,796,66,920)}
 {body('Decisões de sexta-feira, 11 de dezembro.',INK,1120,34,660)}{foot(G)}{at(780,1140,f'<span class=kick style="color:{TERRA};font-size:26px">Deslize →</span>',240)}"""),
 nsheet(IV,G,TERRA,'Melilla','Sem provas das anomalias',n_melilla(),'A Junta Electoral Central rejeitou os recursos do PP e do Vox: não foram apresentadas provas das anomalias alegadas.'),
 nsheet(G,IV,GOLD,'Voto exterior','Doze recursos fora do prazo',n_prazo(),'Também rejeitou 12 recursos do Vox sobre o voto de residentes no exterior, apresentados fora do prazo.'),
 nsheet(TERRA,IV,SAND,'O que falta','Ainda não terminou',n_falta(),'Na sexta, restavam mais de 40 recursos do Vox sobre o voto exterior, com nova reunião marcada para sábado, 12.'),
 nsheet(IV,G,TERRA,'Calendário','Novas Cortes em 23/12',n_cortes(),'O Congresso e o Senado têm sessão constitutiva marcada para 23 de dezembro, às 10h.'),
 nsheet(SAND,G,TERRA,'Entenda','O que é o voto CERA',n_cera(),'É o voto dos espanhóis que residem no exterior. Nas eleições gerais, votam cidadãos espanhóis.'),
 closing(1350,G,IV,GOLD,'Fontes: Público, Diario de Pontevedra e Demócrata (11/12/2026);<br>El Debate (09/12/2026). Consulta em 12/12/2026.')]

ARC='M0 540V210C0 70 200 0 460 0C720 0 920 70 920 210V540Z'
def arch(bg,inner,line=GOLD): return f'<defs><clipPath id="a{bg[1:]}"><path d="{ARC}"/></clipPath></defs><g clip-path="url(#a{bg[1:]})">'+R(0,0,920,540,bg)+inner+'</g>'+P(ARC,st=line,w=8)
def shield(x,y,s,c,f=IV): return g_(x,y,s,P('M0 -60L52 -40V6C52 40 24 60 0 70C-24 60 -52 40 -52 6V-40Z',c,GOLD,5)+P('M-20 2L-4 18L24 -16',st=f,w=10))
def i_cover():
    g=sun_(460,200,80)+P('M0 330C160 260 300 300 460 280C620 260 780 250 920 320V540H0Z',G2)
    g+=P('M300 540C380 440 520 420 500 340C490 310 470 296 462 282H470C500 300 560 320 570 360C590 440 560 490 640 540Z',SAND)
    g+=P('M470 530C500 470 540 440 536 390',st=GOLD,w=8,extra='stroke-dasharray="14 22"')
    g+=g_(210,400,1,R(-12,0,24,110,GOLD,4)+R(-80,-90,160,110,IV,18,GOLD,7)+serif(0,-8,'18',82,G))
    g+=g_(720,420,1.5,R(-32,-22,22,46,TERRA,9)+person(10,0,IV,1)+P('M-8 46V84M28 46V84',st=IV,w=14))
    return arch(G,g)
def i_who():
    g=P('M60 470V240L220 130L380 240V470Z',IV,G,7)+P('M36 252L220 122L404 252',st=TERRA,w=20)+R(184,350,72,120,G,6)+R(96,280,60,56,SAND,6,G,5)+R(284,280,60,56,SAND,6,G,5)
    g+=shield(220,240,.85,G2)+tx(220,516,'PROTEÇÃO DE MENORES',22,G,800,2)
    g+=P('M410 320H530',st=TERRA,w=11)+P('M506 290L540 320L506 350',st=TERRA,w=11)
    g+=C(720,270,140,G)+person(720,290,GOLD,2.0)+R(610,414,220,62,TERRA,31,IV,5)+serif(720,457,'18 anos',36,IV)
    return arch(SAND,g,TERRA)
def i_req():
    g=g_(200,300,1,P('M-100 -60C-100 -170 100 -170 100 -60V140C100 170 -100 170 -100 140Z',TERRA,G,7)+R(-70,20,140,110,GOLD,22,G,6)+P('M-44 -140C-44 -180 44 -180 44 -140',st=G,w=14)+P('M-70 60H70',st=G,w=6))
    g+=g_(470,280,1,R(-105,-135,210,270,IV,12,GOLD,7)+P('M-70 -80H70M-70 -44H70M-70 -8H34',st=G,w=9,extra='opacity=".55"')+P('M24 78L12 150L40 130L62 156L60 80Z',TERRA)+C(40,66,40,GOLD,G,5)+star(40,66,22,IV),-5)
    g+=g_(720,310,1,R(-105,-135,210,270,SAND,12,G,7)+tx(0,-88,'ANTECEDENTES',21,G,800,2)+P('M-70 -52H70M-70 -22H70',st=G,w=8,extra='opacity=".4"')+check(0,58,52,G2,IV))
    return arch(G2,g+tx(460,506,'FORMAÇÃO · PERMANÊNCIA · FICHA LIMPA',22,GOLD,800,3))
def i_meios():
    g=''
    for i,h in enumerate([3,5,7]):
        x=110+i*110
        for k in range(h): g+=E_(x,430-k*28,48,17,GOLD,G,5)
    g+=g_(600,350,1,R(-130,-80,260,190,G,18,GOLD,7)+P('M-48 -80V-122H48V-80',st=G,w=18)+R(-130,-6,260,20,GOLD)+R(-28,-20,56,50,IV,6,G,5))
    g+=g_(820,290,1,R(-70,-94,140,188,IV,10,G,6)+P('M-44 -60H44M-44 -30H44M-44 0H20',st=G,w=8,extra='opacity=".5"')+P('M-42 56Q-18 28 0 54T44 44',st=TERRA,w=7),7)
    g+=R(150,462,620,56,G,28,GOLD,5)+tx(460,500,'SALÁRIO MÍNIMO · 20 H/SEMANA',24,IV,800,3)
    return arch(IV,g+tx(460,112,'MAIS DE UMA FORMA',28,TERRA,800,6)+tx(460,154,'DE COMPROVAR',28,G,800,6),TERRA)
def i_onde():
    g=P('M100 300H820',st=IV,w=10)
    for x,a,b in [(140,'2 MESES','ANTES'),(780,'3 MESES','DEPOIS')]:
        g+=C(x,300,30,SAND,G,7)+tx(x,366,a,30,IV,800,2)+tx(x,400,b,24,SAND,800,3)
    g+=g_(460,270,1,R(-96,0,192,84,IV,14,G,6)+P('M-96 24C-64 56 -32 0 0 24C32 56 64 0 96 24',st=GOLD,w=11)+R(-8,-62,16,62,GOLD,4)+P('M0 -112C20 -88 16 -68 0 -68C-16 -68 -20 -88 0 -112Z',GOLD))
    g+=serif(460,416,'18 anos',52,IV)+R(110,450,700,62,G,31,GOLD,5)+tx(460,491,'EXCEÇÃO: ATÉ O DIA SEGUINTE AOS 20',23,IV,800,2)
    return arch(TERRA,g+tx(460,104,'JANELA DO PEDIDO',30,SAND,800,6),SAND)
def i_dur():
    g=g_(220,290,1,R(-110,-170,220,28,GOLD,8)+R(-110,142,220,28,GOLD,8)+P('M-84 -142C-84 -50 -12 -34 -12 0C-12 34 -84 50 -84 142H84C84 50 12 34 12 0C12 -34 84 -50 84 -142Z',IV,GOLD,6)+P('M-52 -92H52C34 -54 10 -36 0 -14C-10 -36 -34 -54 -52 -92Z',TERRA)+P('M-70 134C-60 84 -20 70 0 66C20 70 60 84 70 134Z',TERRA))
    g+=serif(610,270,'2 anos',120,IV)+tx(610,330,'RENOVÁVEL',34,GOLD,800,8)
    g+=R(400,380,420,70,TERRA,35,GOLD,5)+tx(610,424,'PERMITE TRABALHAR',27,IV,800,2)
    return arch(G,g+tx(610,496,'CONTA PRÓPRIA E ALHEIA',21,SAND,800,3))
def isheet(bg,fg,acc,k,tt,txt,art):
    return page(1350,bg,f"""{bracket(acc)}{kick(k,acc)}{title(tt,fg,166,70,880)}{body(txt,fg,330,39,920)}{sv(art,80,640,920,540,'-6 -6 932 552')}{foot(fg)}""")
IM=[
 page(1350,G,f"""{bracket(GOLD)}{kick('Imigração · Menores',GOLD)}
 {title(f'Fez 18 sem ter tido autorização como <span style="color:{GOLD};font-style:italic">menor</span>? Há uma via',IV,170,70,880)}
 {body('O que prevê a Hoja 48 do Ministerio de Inclusión.',SAND,500,36,900)}
 {sv(i_cover(),80,590,920,540,'-6 -6 932 552')}{foot(IV)}{at(780,1165,f'<span class=kick style="color:{GOLD};font-size:26px">Deslize →</span>',240)}"""),
 isheet(IV,G,TERRA,'Quem','Para quem é','Quem esteve sob proteção de menores numa comunidade autônoma e fez 18 sem essa autorização. Cidadãos da UE, EEE e Suíça seguem outro regime.',i_who()),
 isheet(SAND,G,TERRA,'Requisitos','O que se exige','Entre outros: formação e integração, permanência na Espanha até o pedido, sem antecedentes penais, relatório quando couber e taxa.',i_req()),
 isheet(G2,IV,GOLD,'Meios econômicos','Como se sustentar','Renda no nível do Ingreso Mínimo Vital, programa de apoio, emprego ou contrato com ao menos salário mínimo e 20 horas semanais.',i_meios()),
 isheet(IV,G,TERRA,'Onde e quando','Atenção ao prazo','Na Extranjería ou pelo Mercurio: de dois meses antes a três meses depois dos 18. A exceção exige motivos alheios comprovados e relatório.',i_onde()),
 isheet(TERRA,IV,SAND,'Resolução','Validade e trabalho','A ficha oficial prevê três meses para resolver. A autorização vale dois anos, renováveis se os requisitos se mantiverem.',i_dur()),
 closing(1350,SAND,G,TERRA,'Fonte: Ministerio de Inclusión, Seguridad Social y Migraciones,<br>Hoja informativa 48 (atualizada em maio de 2025).<br>Consulta em 12/12/2026.')]

def lights(y,n=12,c=GOLD):
    g=P(f'M0 {y}Q270 {y+70} 540 {y}Q810 {y+70} 1080 {y}',st=c,w=4)
    for i in range(n):
        x=45+i*90; t=(x%540)/540; yy=y+140*t*(1-t)
        g+=P(f'M{x} {yy:.0f}v14',st=c,w=4)+C(x,yy+26,11,[GOLD,IV,TERRA][i%3])
    return g
def stall(x,y,s,a=TERRA,b=IV):
    g=R(-130,0,14,200,G)+R(116,0,14,200,G)+R(-140,120,280,80,SAND,6,G,6)+P('M-156 0L-120 -74H120L156 0Z',b,G,6)
    for i in range(6):
        x0=-156+i*52; t0=-120+i*40
        if i%2==0: g+=P(f'M{x0} 0L{t0} -74H{t0+40}L{x0+52} 0Z',a)
        g+=P(f'M{x0} 0Q{x0+26} 40 {x0+52} 0Z',a if i%2==0 else b,G,4)
    for i,c in enumerate([G2,GOLD,TERRA,G2,GOLD]): g+=C(-96+i*48,102,18,c,G,4)
    return g_(x,y,s,g)
def catedral(x,y,s,f=SAND,l=G):
    g=R(-260,-60,520,360,f,0,l,6)
    for dx in (-220,220): g+=R(dx-40,-160,80,250,f,0,l,6)+P(f'M{dx-48} -160L{dx} -300L{dx+48} -160Z',f,l,6)
    g+=R(-78,-200,156,200,f,0,l,6)+P('M-90 -200L0 -420L90 -200Z',f,l,6)+P('M0 -420V-460M-16 -444H16',st=l,w=7)
    g+=C(0,-90,44,IV,l,6)+P('M0 -134V-46M-44 -90H44M-31 -121L31 -59M31 -121L-31 -59',st=l,w=4)
    g+=P('M-80 300V120C-80 60 -30 20 0 0C30 20 80 60 80 120V300Z',l)
    for dx in (-170,-120,120,170): g+=P(f'M{dx-18} 160V80Q{dx-18} 46 {dx} 34Q{dx+18} 46 {dx+18} 80V160Z',l)
    return g_(x,y,s,g)
def c1():
    g=catedral(540,460,1,SAND,G)+lights(20)+stall(160,590,.95)+stall(920,590,.95,G2,IV)+stall(540,630,.8,GOLD,IV)+R(0,780,1080,20,GOLD)
    for x,y in [(110,150),(290,230),(820,200),(980,120)]: g+=star(x,y,13,GOLD)
    return g
def c2():
    g=lights(30,12,G)+stall(280,330,1.4)+stall(800,330,1.4,G2,IV)+R(0,610,1080,14,G)
    for i in range(8): g+=person(120+i*120,690-(i%2)*22,[G,G2,TERRA,G][i%4],1.05)
    return g+R(0,752,1080,30,GOLD)
def c3():
    g=''
    for i in range(16):
        a=i*math.pi/8
        g+=P(f'M{540+math.cos(a)*260:.0f} {340+math.sin(a)*260:.0f}L{540+math.cos(a)*320:.0f} {340+math.sin(a)*320:.0f}',st=GOLD,w=7)
    g+=C(540,340,230,IV,GOLD,12)+R(365,190,350,62,TERRA,14)+tx(540,234,'DEZEMBRO',34,IV,800,5)+serif(540,450,'13',200,G)
    for x in (110,970): g+=g_(x,440,1,R(-34,0,68,210,IV,12,G,6)+P('M0 -96C28 -60 28 -14 0 -14C-28 -14 -28 -60 0 -96Z',GOLD,G,4)+R(-58,200,116,28,GOLD,10))
    return g+tx(540,700,'SANTA LLÚCIA',44,IV,800,10)
def figure(x,y,c,s=1): return g_(x,y,s,C(0,-98,26,IV,G,5)+P('M-52 40C-44 -40 -30 -70 0 -70C30 -70 44 -40 52 40Z',c,G,5))
def c4():
    g=star(540,90,56,GOLD)+P('M540 150V205',st=GOLD,w=8,extra='stroke-dasharray="6 14"')
    g+=P('M270 340L540 200L810 340',st=TERRA,w=34)+R(300,334,22,260,TERRA)+R(758,334,22,260,TERRA)
    g+=figure(420,540,G2,1.3)+figure(660,540,TERRA,1.3)+R(486,520,108,50,GOLD,12,G,5)+C(540,506,26,IV,G,5)+P('M486 566L470 596M594 566L610 596',st=G,w=9)
    g+=R(0,590,1080,90,G2)
    for i in range(20): g+=C(20+i*56,594,30+(i%3)*8,G2)
    g+=g_(140,470,1,P('M0 -250L80 -110H38L106 10H54L120 130H-120L-54 10H-106L-38 -110H-80Z',G,G,4)+R(-20,130,40,50,TERRA))
    for x,y,c in [(120,330,GOLD),(160,430,TERRA),(100,540,IV)]: g+=C(x,y,24,c,G,4)
    return g+g_(940,420,1,C(0,0,66,TERRA,G,6)+R(-16,-90,32,26,GOLD,4)+P('M-50 -10Q0 -38 50 -10',st=GOLD,w=9)+P('M0 -90V-190',st=G,w=5))
def creel(bg,acc,fg,tt,txt,art,by):
    return reel(bg,acc,fg,title(tt,fg,240,88)+body(txt,fg,by,48)+band(art,900,800))
CC=[
 creel(G,GOLD,IV,f'Uma feira de Natal com raízes em <span style="color:{GOLD};font-style:italic">1786</span>','Em Barcelona, diante da Catedral: a Fira de Santa Llúcia.',c1(),600),
 creel(IV,TERRA,G,f'Na Avinguda de la <span style="color:{TERRA};font-style:italic">Catedral</span>','Em 2026, a feira acontece de 27 de novembro a 23 de dezembro, no Bairro Gótico.',c2(),560),
 creel(TERRA,SAND,IV,f'O nome vem do dia <span style="color:{SAND};font-style:italic">13</span>','A feira se organiza em torno de 13 de dezembro, dia de Santa Llúcia.',c3(),560),
 creel(SAND,TERRA,G,f'Presépios e <span style="color:{TERRA};font-style:italic">tradição</span>','Há figuras de presépio, musgo, árvores, enfeites e artesanato. São mais de 200 bancas.',c4(),560),
 closing(1920,G,IV,GOLD,'Fontes: Ajuntament de Barcelona (barcelona.cat) e<br>Fira de Santa Llúcia. Consulta em 12/12/2026.',logo=460,serif_sz=88,top=.17)]

async def main():
    sets={'noticia':(NT,1350),'imigracao':(IM,1350),'cultura':(CC,1920)}
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for k,(lst,h) in sets.items():
            pg=await b.new_page(viewport={'width':1080,'height':h})
            for i,htm in enumerate(lst):
                await pg.set_content(htm); await pg.wait_for_timeout(400)
                await pg.screenshot(path=OUT+f'{k}-{i+1}.png')
        await b.close()
asyncio.run(main())
