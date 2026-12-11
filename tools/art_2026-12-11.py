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


# ===== 11/12 =====
def panel(c): return R(0,0,920,440,c,28)
def kid(x,y,c,s=1): return g_(x,y,s,C(0,-34,20,c)+P('M-30 40C-30 -14 30 -14 30 40Z',c))
def heart(x,y,s,c): return g_(x,y,s,P('M0 40C-70 -10 -60 -60 -28 -60C-10 -60 0 -46 0 -36C0 -46 10 -60 28 -60C60 -60 70 -10 0 40Z',c))
def bldg(x,y,w,h,c,acc):
    g=R(x,y,w,h,c,6,acc,5)+P(f'M{x-14} {y}L{x+w/2} {y-60}L{x+w+14} {y}Z',acc,None)
    for i in range(3):
        ax=x+w*(i+.5)/3
        g+=P(f'M{ax-22:.0f} {y+h}V{y+62}C{ax-22:.0f} {y+30} {ax+22:.0f} {y+30} {ax+22:.0f} {y+62}V{y+h}Z',IV if c!=IV else SAND,None)
    return g
def tx(x,y,t,fs,c,w=800,ls=3): return T(x,y,t,fs,c,'Inter',w,ls)

# --- ilustrações imigração (Hoja 47)
def a_i_cover():
    g=panel(G)
    g+=C(250,220,150,GOLD,IV,8)+C(250,220,124,'none',G,3)+T(250,268,'18',170,G,'Lora')
    g+=P('M560 400V170C560 100 640 60 700 60C760 60 840 100 840 170V400Z',SAND,GOLD,7)
    g+=P('M600 400V176C600 128 650 100 700 100C750 100 800 128 800 176V400Z',G2)
    g+=g_(700,300,1,R(-70,-44,140,88,IV,12,GOLD,5)+C(-34,-6,17,TERRA)+P('M-54 30C-54 6 -14 6 -14 30Z',TERRA)+P('M0 -16H52M0 4H52M0 24H34',st=G,w=7,extra='opacity=".45"'),-6)
    g+=P('M410 220H520',st=GOLD,w=9,extra='stroke-dasharray="4 16"')+P('M498 192L530 220L498 248',st=GOLD,w=9)
    g+=star(120,70,12,SAND)+star(420,60,9,SAND)+star(860,50,9,SAND)
    g+=tx(250,404,'MAIORIDADE',24,GOLD,800,6)
    return g
def a_i_who():
    g=panel(SAND)
    g+=kid(150,250,G,2.0)+tx(150,392,'MENOR NÃO',20,G,800,3)+tx(150,418,'ACOMPANHADO',20,G,800,3)
    g+=P('M250 240H380',st=TERRA,w=10)+P('M356 212L388 240L356 268',st=TERRA,w=10)
    g+=kid(500,236,TERRA,3.1)+tx(500,392,'MAIOR DE IDADE',22,G,800,3)
    g+=R(660,90,230,250,G,18,GOLD,6)+P('M640 96L775 30L910 96Z',TERRA,GOLD,5)
    g+=R(742,250,66,90,SAND,8)+C(775,168,34,IV,GOLD,5)+P('M775 144V168H795',st=G,w=6)
    g+=tx(775,384,'SERVIÇO DE PROTEÇÃO',17,G,800,2)+tx(775,408,'DE MENORES',17,G,800,2)
    return g
def a_i_req():
    g=panel(IV)
    rows=[('AUTORIZAÇÃO ANTERIOR','COMO MENOR NÃO ACOMPANHADO',G),('MEIOS ECONÔMICOS','SUFICIENTES',TERRA),('TAXA','PAGA NO PRAZO',G2)]
    for i,(a,b,c) in enumerate(rows):
        y=34+i*124
        g+=R(30,y,560,104,c,22,GOLD,5)+check(86,y+52,30,GOLD,G)+tx(142,y+46,a,25,IV,800,2).replace('text-anchor="middle"','text-anchor="start"')+tx(142,y+76,b,18,SAND,800,2).replace('text-anchor="middle"','text-anchor="start"')
    g+=C(740,150,70,'none',GOLD,18)+P('M790 200L850 262',st=GOLD,w=24)+person(740,160,G,.8)
    g+=tx(740,330,'ANTECEDENTES',20,G,800,3)+tx(740,358,'VERIFICADOS DE OFÍCIO',17,TERRA,800,2)
    return g
def a_i_meios():
    g=panel(G)
    cards=[('RENDIMENTOS',TERRA),('PROGRAMA',G2),('EMPREGO',TERRA),('CONTRATO',G2)]
    for i,(t,c) in enumerate(cards):
        x=24+i*224
        g+=R(x,50,200,270,c,24,GOLD,5)
        cx=x+100
        if i==0: g+=C(cx-26,150,38,GOLD,IV,5)+C(cx+26,126,38,GOLD,IV,5)+T(cx-26,164,'€',46,G,'Lora')+T(cx+26,140,'€',46,G,'Lora')
        if i==1: g+=bldg(cx-60,150,120,80,IV,GOLD)
        if i==2: g+=R(cx-56,118,112,78,SAND,10,IV,4)+R(cx-24,100,48,22,'none',IV,5)+P(f'M{cx-56} 152H{cx+56}',st=G,w=5)+R(cx-10,144,20,16,GOLD,3)
        if i==3: g+=R(cx-48,92,96,124,IV,10,GOLD,5)+P(f'M{cx-30} 126H{cx+30}M{cx-30} 150H{cx+30}M{cx-30} 174H{cx+8}',st=G,w=7,extra='opacity=".5"')
        g+=tx(cx,270,t,21,IV,800,2)
    g+=R(36,332,848,60,SAND,30)+tx(460,372,'20 H/SEMANA E SALÁRIO MÍNIMO NO CONTRATO',22,G,800,2)
    g+=tx(460,424,'CONFORME A FICHA OFICIAL',17,GOLD,800,4)
    return g
def a_i_onde():
    g=panel(TERRA)
    g+=P('M110 110H810',st=IV,w=8)
    for x,t1,t2,c in [(110,'ATÉ 2 MESES','ANTES',SAND),(460,'VENCIMENTO','DA AUTORIZAÇÃO',GOLD),(810,'ATÉ 3 MESES','DEPOIS',SAND)]:
        g+=C(x,110,24,c,G,6)+tx(x,168,t1,23,IV,800,2)+tx(x,196,t2,18,SAND,800,2)
    g+=R(110,110,700,8,GOLD,4)
    g+=R(60,250,380,150,G,22,GOLD,5)+bldg(110,300,90,80,IV,GOLD)+tx(320,314,'OFICINA DE',20,IV,800,2)+tx(320,342,'EXTRANJERÍA',20,IV,800,2)+tx(320,374,'PRESENCIAL',17,GOLD,800,3)
    g+=R(480,250,380,150,G2,22,GOLD,5)+R(520,296,120,76,IV,8,GOLD,4)+R(534,308,92,50,G)+P('M508 380H652',st=SAND,w=8)+tx(752,314,'VIA',20,IV,800,2)+tx(752,342,'TELEMÁTICA',20,IV,800,2)+tx(752,374,'MERCURIO',17,GOLD,800,3)
    return g
def a_i_dur():
    g=panel(G2)
    g+=R(40,50,400,300,IV,26,GOLD,6)+R(40,50,400,70,TERRA,26,GOLD,6)+R(40,92,400,28,TERRA)+tx(240,100,'PRAZO PREVISTO',24,IV,800,4)
    g+=T(240,236,'3 meses',96,G,'Lora')+tx(240,290,'PARA A RESOLUÇÃO',22,TERRA,800,3)+tx(240,326,'SEGUNDO A FICHA OFICIAL',16,G,800,2)
    g+=C(690,190,110,'none',GOLD,18)+P('M600 110A110 110 0 0 1 770 100',st=SAND,w=18)+P('M752 62L780 106L730 118',SAND)
    g+=P('M780 270A110 110 0 0 1 610 280',st=SAND,w=18)+P('M628 318L600 274L650 262',SAND)
    g+=T(690,206,'2 anos',58,IV,'Lora')+tx(690,246,'RENOVÁVEL',18,GOLD,800,3)
    g+=R(40,376,840,46,SAND,23)+tx(460,407,'DENTRO DO PRAZO, A AUTORIZAÇÃO ANTERIOR VALE ATÉ A RESOLUÇÃO',17,G,800,1)
    return g

IM=[
 page(1350,IV,f"""{bracket(TERRA)}{kick('Imigração · Menores',TERRA)}
 {title(f'Fez <span style="color:{TERRA};font-style:italic">18 anos</span> e tinha autorização como menor não acompanhado? Veja a renovação',G,170,70,860)}
 {body('O que prevê a Hoja 47 do Ministerio de Inclusión.',INK,570,40,900)}
 {sv(a_i_cover(),80,690,920,440,'0 0 920 440')}{foot(G)}{deslize(TERRA)}"""),
 sheet2(G,IV,GOLD,'Quem','Quem pode pedir',a_i_who(),'Quem teve autorização como menor estrangeiro não acompanhado. O pedido pode ser feito pela própria pessoa, já maior de idade, por um representante ou pelo serviço de proteção de menores.'),
 sheet2(SAND,G,TERRA,'Requisitos','Três pontos centrais',a_i_req(),'Entre outros: ter sido titular da autorização anterior, ter meios econômicos suficientes e pagar a taxa. A Administração verifica de ofício os antecedentes penais; relatórios de integração podem ser valorados.'),
 sheet2(TERRA,IV,SAND,'Meios econômicos','Como comprovar',a_i_meios(),'A ficha cita rendimentos, programa de instituição pública ou privada, emprego ou contrato de trabalho com ao menos o salário mínimo e 20 horas semanais.'),
 sheet2(IV,G,TERRA,'Onde e quando','Presencial ou telemático',a_i_onde(),'Na Oficina de Extranjería da província ou pelo Mercurio. O prazo vai de dois meses antes do vencimento até três meses depois de terminada a validade.'),
 sheet2(G2,IV,GOLD,'Resolução e duração','Prazo e validade',a_i_dur(),'A ficha oficial prevê três meses para a resolução. A autorização é de dois anos, renovável por períodos de dois anos enquanto os requisitos se mantiverem.'),
 closing(1350,SAND,G,TERRA,'Fonte: Ministerio de Inclusión, Seguridad Social y Migraciones,<br>Hoja informativa 47 (atualizada em maio de 2025).<br>Consulta em 11/12/2026.')]

# --- ilustrações Reel (uvas da Nochevieja)
def grape(x,y,r,c): return C(x,y,r,c,G,3)+C(x-r*.3,y-r*.3,r*.22,IV)
def cluster(x,y,s,c):
    g=P('M0 -8C0 -44 12 -62 34 -74',st=G,w=7)+P('M20 -62C40 -92 78 -88 86 -66C60 -52 36 -52 20 -62Z',G2,G,4)
    for r,n in enumerate([4,3,2,1]):
        for i in range(n): g+=grape((i-(n-1)/2)*36,r*32,18,c)
    return g_(x,y,s,g)
def clock(x,y,r,fg=IV,face=G,acc=GOLD):
    g=C(0,0,r,fg,acc,10)+C(0,0,r-18,face)
    for i in range(12):
        a=-math.pi/2+i*math.pi/6
        g+=P(f'M{(r-34)*math.cos(a):.1f} {(r-34)*math.sin(a):.1f}L{(r-50)*math.cos(a):.1f} {(r-50)*math.sin(a):.1f}',st=fg,w=5)
    g+=P(f'M0 0V{-(r-70)}',st=fg,w=9)+P(f'M0 0V{-(r-40)}',st=acc,w=6)+C(0,0,9,acc)
    return g_(x,y,1,g)
def bell(x,y,s,c):
    return g_(x,y,s,P('M-34 30C-34 -10 -22 -40 0 -44C22 -40 34 -10 34 30H48V46H-48V30Z',c,G,4)+C(0,56,10,G)+C(0,-52,8,c,G,3))
def confetti(n,seed,cols,x0=0,x1=920,y0=0,y1=440):
    g=''
    for i in range(n):
        x=x0+(i*137+seed*53)%(x1-x0); y=y0+(i*89+seed*31)%(y1-y0)
        g+=f'<rect x="{x}" y="{y}" width="14" height="8" rx="2" fill="{cols[i%len(cols)]}" transform="rotate({(i*47)%180} {x} {y})"/>'
    return g
def a_r1():
    g=panel(G)
    for x,y in [(90,70),(300,40),(560,70),(820,60),(740,380),(80,360)]: g+=star(x,y,11,SAND)
    g+=C(790,100,34,GOLD)+C(806,92,30,G)
    g+=clock(250,230,170,IV,G,GOLD)
    g+=cluster(690,200,1.6,GOLD)
    g+=tx(250,426,'MEIA-NOITE',20,GOLD,800,6)
    return g
def a_r2():
    g=panel(G2)
    for i in range(4):
        x=120+i*227
        g+=bell(x,100,1.15,GOLD)+P(f'M{x} 190V228',st=SAND,w=5,extra='stroke-dasharray="3 10"')+grape(x,262,26,SAND)+P(f'M{x} 236V220',st=G,w=5)
        g+=P(f'M{x-18} 66Q{x-34} 52 {x-30} 36M{x+18} 66Q{x+34} 52 {x+30} 36',st=IV,w=4)
    g+=R(180,350,560,56,TERRA,28,GOLD,5)+tx(460,388,'UMA UVA A CADA CAMPANADA',24,IV,800,3)
    return g
def a_r3():
    g=panel(TERRA)
    g+=P('M230 270C230 360 330 396 460 396C590 396 690 360 690 270Z',SAND,G,7)
    for i,(x,y) in enumerate([(330,254),(380,236),(430,224),(490,224),(540,236),(590,254),(360,206),(410,190),(470,184),(530,190),(570,206),(440,152),(500,152)]): g+=grape(x,y,26,[GOLD,IV,GOLD][i%3])
    for x,y,s in [(150,100,16),(770,90,18),(130,230,10),(810,230,12),(460,56,14)]: g+=star(x,y,s,IV)
    g+=C(150,330,50,IV,G,6)+P('M150 330V298M150 330L172 342',st=G,w=6)+check(190,290,22,G,IV)
    g+=tx(460,430,'SORTE E PROSPERIDADE',20,SAND,800,4)
    return g
def a_r4():
    g=panel(G)+confetti(34,3,[GOLD,TERRA,SAND,IV],0,920,0,330)
    g+=R(260,150,400,170,SAND,8,GOLD,5)+R(380,60,160,100,SAND,6,GOLD,5)+P('M370 66L460 14L550 66Z',TERRA,GOLD,5)
    g+=C(460,106,32,IV,G,5)+P('M460 106V84M460 106L476 114',st=G,w=5)
    for x in (300,360,560,620): g+=R(x-14,190,28,50,G2,14)
    g+=R(420,250,80,70,G,8)
    for i,x in enumerate((90,170,250,330,410,490,570,650,730,810)): g+=person(x,392,[GOLD,IV,TERRA,SAND][i%4],.62)
    g+=R(720,150,150,96,G2,10,GOLD,5)+tx(795,194,'AO VIVO',24,IV,800,3)+C(740,166,6,TERRA)+tx(795,222,'TV',18,GOLD,800,3)
    return g
def reel2(bg,acc,fg,tt,tx_,art,ty=620,h=780,y=960):
    return reel(bg,acc,fg,title(tt,fg,240,92)+body(tx_,fg,ty,50)+sv(art,80,y,920,440,'0 0 920 440'))
CC=[
 reel2(TERRA,SAND,IV,f'Na Nochevieja, a meia-noite tem <span style="color:{SAND};font-style:italic">uvas</span>','Na Espanha, a virada do ano tem uma tradição: comer uvas ao ritmo das campanadas.',a_r1(),760,0,1100),
 reel2(IV,TERRA,G,f'Uma uva a cada <span style="color:{TERRA};font-style:italic">campanada</span>','À meia-noite de 31 de dezembro, come-se uma uva a cada campanada do relógio.',a_r2(),740,0,1100),
 reel2(G,GOLD,IV,f'Um ano de <span style="color:{GOLD};font-style:italic">sorte</span>','Segundo a tradição, quem consegue comer todas a tempo terá um ano de sorte e prosperidade.',a_r3(),740,0,1100),
 reel2(SAND,TERRA,G,f'Puerta del <span style="color:{TERRA};font-style:italic">Sol</span>','Em Madri, milhares de pessoas se reúnem diante do relógio. O espaço é limitado: é preciso chegar horas antes. As campanadas passam ao vivo na TV.',a_r4(),740,0,1130),
 closing(1920,G,IV,GOLD,'Fonte: Turespaña (spain.info), Ano Novo na Espanha.<br>Consulta em 11/12/2026.',logo=460,serif_sz=88,top=.17)]

async def main():
    sets={'imigracao':(IM,1350),'cultura':(CC,1920)}
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for k,(lst,h) in sets.items():
            pg=await b.new_page(viewport={'width':1080,'height':h})
            for i,htm in enumerate(lst):
                await pg.set_content(htm); await pg.wait_for_timeout(400)
                await pg.screenshot(path=OUT+f'{k}-{i+1}.png')
        await b.close()
asyncio.run(main())
