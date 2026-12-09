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

# ===== NOTÍCIA 09/12: regularização extraordinária =====
def folder(x,y,w,h,c,tab=IV):
    return P(f'M{x} {y+16}Q{x} {y} {x+16} {y}H{x+w*.3}L{x+w*.36} {y+14}H{x+w-16}Q{x+w} {y+14} {x+w} {y+30}V{y+h}H{x}Z',c,G,5)+R(x+14,y+34,w-28,6,tab,3)
def a_tower():
    g=''
    cols=[G2,TERRA,GOLD,G2,TERRA,GOLD,G2]
    for i,c in enumerate(cols):
        g+=folder(30+(i%2)*14,380-i*52,330-(i%3)*14,56,c)
    g+=R(430,60,440,210,G,24,GOLD,6)+lab(650,112,'PEDIDOS APRESENTADOS',24,GOLD,800,4)+T(650,198,'1.174.978',76,IV,'Lora')+lab(650,244,'ATÉ 30 DE JUNHO DE 2026',22,SAND,800,3)
    g+=R(430,310,200,76,IV,38,GOLD,5)+T(530,360,'16/04',40,G,'Lora')+P('M648 348H700',st=GOLD,w=8)+P('M684 328L706 348L684 368',st=GOLD,w=8)+R(720,310,150,76,IV,38,GOLD,5)+T(795,360,'30/06',40,G,'Lora')
    return g
def a_stamp():
    g=R(30,60,260,330,IV,14,G,6)+lab(160,120,'PEDIDO',28,G,800,5)+lab(160,152,'REGISTRADO',28,G,800,4)+P('M70 200H250M70 236H250M70 272H210',st=G,w=9,extra='opacity=".35"')+C(160,340,26,GOLD,G,5)
    g+=T(460,262,'≠',190,GOLD,'Lora')
    g+=R(630,60,260,330,IV,14,G,6)+lab(760,120,'AUTORIZAÇÃO',26,G,800,3)+lab(760,152,'CONCEDIDA',28,G,800,4)+P('M670 200H850M670 236H850',st=G,w=9,extra='opacity=".35"')+C(760,320,64,'none',TERRA,6)+C(760,320,50,'none',TERRA,3)+T(760,336,'?',72,TERRA,'Lora')
    g+=R(250,392,420,48,G,24,GOLD,5)+T(460,426,'609.737 tramitados',30,IV,'Lora')
    return g
def arc(cx,cy,r,a0,a1):
    x0,y0=cx+r*math.cos(a0),cy+r*math.sin(a0); x1,y1=cx+r*math.cos(a1),cy+r*math.sin(a1)
    return f'M{x0:.1f} {y0:.1f}A{r} {r} 0 {1 if a1-a0>math.pi else 0} 1 {x1:.1f} {y1:.1f}'
def a_donut(fg1=IV,fg2=G):
    a0=-math.pi/2; a1=a0+2*math.pi*.796
    g=P(arc(220,220,150,a0,a1),st=fg1,w=76)+P(arc(220,220,150,a1,a0+2*math.pi-.001),st=GOLD,w=76)
    g+=T(220,244,'79,6%',64,IV,'Lora')
    g+=R(470,70,50,50,fg1,10,G,4)+T(540,104,'79,6%',44,IV,'Lora','start' and 700,0,'start')+lab(540,146,'ARRAIGO EXTRAORDINÁRIO',24,SAND,800,2).replace('text-anchor="middle"','text-anchor="start"')
    g+=R(470,250,50,50,GOLD,10,G,4)+T(540,284,'20,4%',44,IV,'Lora',700,0,'start')+lab(540,326,'PROTEÇÃO INTERNACIONAL',24,SAND,800,2).replace('text-anchor="middle"','text-anchor="start"')
    return g
def a_nodata():
    g=R(40,40,250,270,IV,18,G,6)+R(40,40,250,70,TERRA,18,G,6)+R(40,84,250,26,TERRA)+lab(165,88,'JULHO',32,IV,800,6)+T(165,230,'2',130,G,'Lora')+lab(165,282,'ÚLT. BALANÇO',20,G,800,2)
    g+=P('M330 175H820',st=GOLD,w=8,extra='stroke-dasharray="4 22"')
    for i,x in enumerate((420,530,640,750)): g+=C(x,175,17,'none',GOLD,6)
    g+=C(850,175,36,IV,GOLD,7)+T(850,196,'?',56,TERRA,'Lora')
    for x,t in [(420,'AGO'),(530,'SET'),(640,'OUT'),(750,'NOV'),(850,'DEZ')]: g+=lab(x,250 if x<800 else 262,t,22,SAND,800,3)
    g+=R(330,310,560,92,G,22,GOLD,5)+lab(610,350,'SEM CIFRAS NOVAS DE CONCESSÕES',24,IV,800,2)+lab(610,382,'E DENEGAÇÕES, SEGUNDO O JORNAL',24,SAND,800,2)
    return g
def a_track():
    g=R(20,40,380,370,IV,22,G,6)+R(130,60,120,12,G,6)
    for i,t in enumerate(['Justificante','Notificações','Canais oficiais']):
        y=130+i*92
        g+=check(66,y,26,G,IV)+T(106,y+12,t,30,G,'Lora',700,0,'start')
    g+=P('M450 330H590V220H450Z',SAND,G,6)+P('M450 220L520 285L590 220',st=G,w=6)+C(600,215,30,TERRA,G,5)+T(600,227,'!',40,IV,'Lora')
    g+=P('M650 120V400',st=G,w=6,extra='opacity="0"')
    g+=R(640,120,250,290,G,20,GOLD,6)+C(765,215,52,'none',GOLD,7)+P('M728 215L755 242L805 188',st=GOLD,w=12)+lab(765,330,'PRAZOS DE',24,IV,800,4)+lab(765,362,'REQUERIMENTO',24,IV,800,4)
    return g
def n_cover2():
    g=a_tower()
    inner=f"""{bracket(GOLD)}{kick('Notícia · Regularização',GOLD)}
    {title('Regularização: o que há de <span style="color:%s;font-style:italic">dado oficial</span>'%GOLD,IV,170,80,800)}
    {body('Balanço do Ministerio de Inclusión e o que ainda não foi atualizado.',SAND,540,40,880)}
    {sv(g,80,650,920,440,'0 0 920 440')}
    {foot(IV)}{deslize(GOLD)}"""
    return page(1350,G,inner)
NOT=[n_cover2(),
 sheet2(IV,G,TERRA,'Os pedidos','Pedidos até 30 de junho',a_tower(),'O Ministerio de Inclusión informou, em balanço de 2 de julho, <b>1.174.978 pedidos</b> apresentados entre 16 de abril e 30 de junho de 2026.'),
 sheet2(SAND,G,TERRA,'Atenção','Registrado não é concedido',a_stamp(),'No balanço, <b>609.737 expedientes</b> já tinham sido tramitados. Um pedido registrado não equivale a uma autorização concedida.'),
 sheet2(TERRA,IV,SAND,'Quem pediu','Dois grandes grupos',a_donut(),'Segundo os dados divulgados, 79,6% dos pedidos foram por arraigo extraordinário e 20,4% por proteção internacional.'),
 sheet2(G,IV,GOLD,'E agora','Sem balanço novo desde julho',a_nodata(),'Segundo o jornal The Objective (26/11), o Ministério reconheceu que não há cifras atualizadas de concessões e denegações.'),
 sheet2(IV,G,TERRA,'Na prática','Acompanhe o seu pedido',a_track(),'Guarde o justificante, revise as notificações, use só canais oficiais e respeite os prazos de eventuais requerimentos de documentos.'),
 closing(1350,G2,IV,GOLD,'Fontes: Ministerio de Inclusión (balanço de 02/07/2026), conforme<br>Iberoeconomía e The Objective (26/11/2026). Consulta em 09/12/2026.')]

# ===== IMIGRAÇÃO 09/12: Hoja 46 =====
def kid(x,y,c,s=1): return g_(x,y,s,C(0,-34,20,c)+P('M-30 40C-30 -14 30 -14 30 40Z',c))
def a_house():
    g=P('M130 330V190L460 40L790 190V330Z',G2,GOLD,8)+P('M90 200L460 20L830 200L800 226L460 70L120 226Z',TERRA,GOLD,7)
    g+=R(400,210,120,120,GOLD,60,G,6)+R(400,270,120,60,GOLD,0,G,0)+kid(460,310,G,1.05)
    for x in (200,640): g+=R(x,200,90,80,IV,10,G,5)+P(f'M{x+45} 200V280M{x} 240H{x+90}',st=G,w=5)
    g+=P('M40 420H880',st=GOLD,w=10)+sun_(820,70,34)+P('M470 20V-6',st=GOLD,w=6)
    return g
def a_service():
    g=P('M80 370V150H520V370Z',IV,G,7)+P('M60 156L300 50L540 156Z',G,GOLD,6)+C(300,110,24,GOLD,G,5)
    for x in (130,230,330,430): g+=R(x,190,56,80,G2,24,G,4)
    g+=R(250,290,100,80,G,40)+R(250,330,100,40,G)
    g+=kid(660,350,TERRA,1.9)+kid(770,372,G,1.05)+P('M700 322L738 340',st=G,w=10)
    g+=P('M30 372H890',st=GOLD,w=9)
    return g
def a_offices():
    g=R(30,90,300,240,G,22,GOLD,6)+lab(180,170,'SERVIÇO DE',26,IV,800,4)+lab(180,204,'PROTEÇÃO',26,IV,800,4)+lab(180,262,'DA COMUNIDADE',22,SAND,800,3)
    g+=R(590,90,300,240,TERRA,22,GOLD,6)+lab(740,170,'OFICINA DE',26,IV,800,4)+lab(740,204,'EXTRANJERÍA',26,IV,800,4)+lab(740,262,'DA PROVÍNCIA',22,SAND,800,3)
    g+=P('M350 170H570',st=GOLD,w=10)+P('M544 142L574 170L544 198',st=GOLD,w=10)
    g+=P('M570 270H350',st=G,w=8,extra='stroke-dasharray="3 18"')+P('M376 244L346 270L376 296',st=G,w=8)
    g+=lab(460,140,'INICIA O PEDIDO',20,G,800,3)+lab(460,320,'OU DE OFÍCIO',20,G,800,3)
    return g
def a_cards():
    g=g_(210,215,1,R(-110,-160,220,300,G,16,GOLD,6)+C(0,-40,52,'none',GOLD,6)+P('M-52 -40H52M0 -92V12',st=GOLD,w=4)+lab(-8,80,'PASSAPORTE',21,GOLD,800,2),-12)
    g+=g_(440,205,1,R(-120,-150,240,300,IV,12,G,6)+lab(0,-100,'EX-25',50,G,800,4)+P('M-84 -52H84M-84 -14H84M-84 24H50',st=G,w=9,extra='opacity=".4"')+C(70,100,30,'none',TERRA,5),0)
    g+=g_(690,215,1,R(-150,-100,300,200,SAND,16,G,6)+R(-130,-76,52,52,G,10)+lab(40,-44,'MENA · NIE',30,G,800,2)+P('M-60 10H130M-60 44H100',st=G,w=9,extra='opacity=".4"'),10)
    g+=R(110,372,250,56,TERRA,28,GOLD,5)+lab(235,407,'TRADUÇÃO JURADA',22,IV,800,2)
    g+=R(400,372,250,56,G,28,GOLD,5)+lab(525,407,'LEGALIZAÇÃO',22,IV,800,3)
    return g
def a_clocks():
    g=''
    for x,big,small,c,ic in [(150,'1 mês','RESOLUÇÃO',G,'stamp'),(460,'10 dias','ÚTEIS · TAXA',TERRA,'coin'),(770,'1 mês','PARA A TIE',G2,'card')]:
        g+=R(x-130,50,260,330,c,22,GOLD,6)+T(x,225,big,60,IV,'Lora')+lab(x,275,small,22,GOLD,800,3)
        if ic=='stamp': g+=R(x-40,100,80,30,GOLD,6)+R(x-18,70,36,34,GOLD,8)
        if ic=='coin': g+=C(x,100,34,GOLD,IV,5)+T(x,114,'€',44,G,'Lora')
        if ic=='card': g+=R(x-48,76,96,64,IV,10,GOLD,4)+R(x-36,88,24,22,G,4)+P(f'M{x-4} 96H{x+34}M{x-4} 118H{x+26}',st=G,w=5)
        g+=P(f'M{x-100} 320H{x+100}',st=GOLD,w=4,extra='stroke-dasharray="2 12"')
    g+=P('M290 215H320',st=G,w=10)+P('M600 215H630',st=G,w=10)
    return g
def a_years():
    g=R(40,100,380,90,GOLD,20,G,6)+T(230,160,'2 anos',58,G,'Lora')+lab(230,84,'AUTORIZAÇÃO INICIAL',22,G,800,3)
    g+=R(440,100,440,90,TERRA,20,G,6)+T(660,160,'3 anos',58,IV,'Lora')+lab(660,84,'RENOVAÇÃO',22,G,800,3)
    g+=P('M40 250H880',st=G,w=6)+P('M40 236V264M440 236V264M880 236V264',st=G,w=6)
    g+=R(40,300,520,110,SAND,18,G,5)+lab(300,346,'TIE A PARTIR DOS 16 ANOS',24,G,800,2)+lab(300,384,'“HABILITA PARA TRABAJAR”',24,TERRA,800,2)
    g+=kid(700,390,G,1.3)+kid(810,398,TERRA,1.0)+P('M700 340H830',st=GOLD,w=6,extra='opacity="0"')
    return g
def i_cover2():
    g=a_house()
    inner=f"""{bracket(GOLD)}{kick('Imigração · Menores',GOLD)}
    {title(f'Menor <span style="color:{GOLD};font-style:italic">não acompanhado</span>: autorização de residência temporária',IV,180,78,860)}
    {body('O que prevê a Hoja 46 do Ministerio de Inclusión.',SAND,560,40,900)}
    {sv(g,80,680,920,460,'0 0 920 460')}
    {foot(IV)}{deslize(GOLD)}"""
    return page(1350,G,inner)
IM=[i_cover2(),
 sheet2(IV,G,TERRA,'Quem','Menor sob proteção',a_service(),'Menor estrangeiro não acompanhado, acolhido, tutelado, em custódia, proteção provisória ou guarda de um serviço de proteção de menores de uma comunidade autônoma.'),
 sheet2(TERRA,IV,SAND,'Quem inicia','O pedido não é do menor',a_offices(),'O serviço de proteção da comunidade autônoma inicia o pedido. A Oficina de Extranjería da província também pode iniciá-lo de ofício.'),
 sheet2(SAND,G,TERRA,'Documentos','Papéis do pedido',a_cards(),'Entre outros: formulário EX-25, passaporte ou cédula, prova da tutela ou guarda, representação do serviço e ficha MENA com NIE. Traduções devem ser juradas.'),
 sheet2(G2,IV,GOLD,'Prazos','O que a ficha prevê',a_clocks(),'A ficha oficial prevê um mês para resolver e notificar. A taxa é paga em dez dias úteis; a TIE é pedida em um mês após a concessão.'),
 sheet2(IV,G,TERRA,'Duração','Dois anos, depois três',a_years(),'A autorização inicial vale dois anos, contados da data em que o menor foi posto à disposição do serviço. A renovação é de três anos.'),
 closing(1350,G,IV,GOLD,'Fonte: Ministerio de Inclusión, Seguridad Social y Migraciones,<br>Hoja informativa 46 (atualizada em maio de 2025).<br>Consulta em 09/12/2026.')]

# ===== REEL 09/12: Zambomba de Jerez =====
def circle_fire(cx,cy,s=1):
    g=flame(0,0,1.25)+flame(-90,30,.7)+flame(90,34,.75)+P('M-150 130L150 190M150 130L-150 190',st=G,w=26)+P('M-150 130L150 190M150 130L-150 190',st=GOLD,w=10,extra='opacity=".0"')
    return g_(cx,cy,s,g)
def a_roda():
    g=circle_fire(460,360,1.15)
    import math as m
    for i,(x,y,c,sc) in enumerate([(130,470,G,1.5),(250,560,IV,1.6),(670,560,SAND,1.6),(790,470,G,1.5),(460,640,TERRA,1.8)]):
        g+=kid(x,y,c,sc)
    g+=note_(220,160,GOLD,1.6)+note_(720,120,SAND,1.4)+note_(110,300,SAND,1.1)+note_(840,290,GOLD,1.2)
    g+=P('M40 720H880',st=GOLD,w=10)
    return g
def zamb(x,y,s,rot=0):
    g=P('M-96 -50H96L116 120C116 168 -116 168 -116 120Z',TERRA,G,8)+P('M-100 30H100M-108 80H108',st=GOLD,w=8)+E_(0,-50,96,24,SAND,G,7)+R(-9,-330,18,300,GOLD,6,G,5)
    for k in range(6): g+=P(f'M-9 {-300+k*38}H9',st=G,w=4)
    return g_(x,y,s,g,rot)
def a_inst():
    g=P('M80 240A380 380 0 0 1 840 240',st=GOLD,w=6,extra='stroke-dasharray="4 18"')
    g+=sun_(110,210,38)+C(810,210,40,IV,G,5)+C(826,200,34,G)  # lua
    g+=lab(110,300,'TARDE',22,G,800,3)+lab(810,300,'MADRUGADA',22,G,800,3)
    g+=zamb(460,430,1.2)+P('M300 520C340 480 380 480 420 520',st=G,w=0)
    return g
def a_sweets():
    g=P('M60 520C60 400 260 360 460 360C660 360 860 400 860 520Z',IV,G,8)+P('M120 520C130 430 300 405 460 405C620 405 790 430 800 520Z',SAND,G,5)
    for x in (230,330,430,530,630): g+=P(f'M{x-34} 410L{x-6} 430L{x-34} 452ZM{x+34} 410L{x+6} 430L{x+34} 452Z',GOLD,G,4)+C(x,430,9,TERRA,G,3)
    g+=P('M0 0',st=G)
    for x,y in ((250,330),(660,330)): g+=C(x,y,46,'none',GOLD,22)+C(x,y,46,'none',G,2)
    for x,y in ((380,336),(520,336),(450,300)): g+=C(x,y,32,GOLD,G,5)+C(x-8,y-8,6,IV)
    g+=flame(150,150,.9)+flame(770,150,.9)+flame(460,90,.7)
    g+=note_(330,200,IV,1.5)+note_(580,190,GOLD,1.4)
    return g
def a_bic():
    g=P('M130 40H390V260C390 340 260 390 260 390C260 390 130 340 130 260Z',G,GOLD,10)+lab(260,150,'BIEN DE',28,GOLD,800,5)+lab(260,196,'INTERÉS',28,GOLD,800,5)+lab(260,242,'CULTURAL',28,GOLD,800,5)+T(260,320,'BIC',72,IV,'Lora')
    g+=R(470,60,400,300,IV,22,G,7)+R(470,60,400,70,TERRA,22,G,7)+R(470,100,400,30,TERRA)+lab(670,110,'DEZEMBRO',30,IV,800,6)
    for r in range(3):
        for c in range(6):
            n=8+r*6+c
            if n>24: continue
            x=508+c*64; y=170+r*62
            hi=n in (8,24)
            g+=C(x+10,y,24,TERRA if hi else SAND,G,4)+T(x+10,y+10,str(n),26,IV if hi else G,'Inter',800)
    g+=lab(670,390,'IMACULADA  →  VÉSPERA DE NATAL',20,G,800,2)
    return g
def reel2(bg,acc,fg,tt,tx,art,ty=620,h=780,y=960):
    return reel(bg,acc,fg,title(tt,fg,240,92)+body(tx,fg,ty,52)+sv(art,80,y,920,h,f'0 0 920 {h}'))
CC=[
 reel2(TERRA,SAND,IV,f'Em Jerez, o Natal canta em <span style="color:{SAND};font-style:italic">roda</span>','É a zambomba, tradição de Jerez de la Frontera e Arcos de la Frontera, na província de Cádiz.',a_roda(),640,780,1000),
 reel2(IV,TERRA,G,f'Um nome que vem de um <span style="color:{TERRA};font-style:italic">instrumento</span>','A zambomba é um instrumento de fricção. A celebração dura uma jornada inteira, da tarde até a madrugada.',a_inst(),680,780,1010),
 reel2(G,GOLD,IV,f'Fogueira, doces e <span style="color:{GOLD};font-style:italic">coplas</span>','Começa com a fogueira e doces natalinos, como pestiños, buñuelos e roscos. Depois, a roda canta coplas e villancicos.',a_sweets(),700,780,1020),
 reel2(SAND,TERRA,G,f'Patrimônio da <span style="color:{TERRA};font-style:italic">Andaluzia</span>','Em 2015, a Junta declarou a zambomba Bien de Interés Cultural. A tradição ocorre entre 8 e 24 de dezembro.',a_bic(),600,780,1000),
 closing(1920,G,IV,GOLD,'Fonte: Junta de Andalucía, Decreto 503/2015 (BIC La Zambomba,<br>Arcos de la Frontera e Jerez). Consulta em 09/12/2026.',logo=460,serif_sz=88,top=.17)]

async def main():
    sets={'noticia':(NOT,1350),'imigracao':(IM,1350),'cultura':(CC,1920)}
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for k,(lst,h) in sets.items():
            pg=await b.new_page(viewport={'width':1080,'height':h})
            for i,htm in enumerate(lst):
                await pg.set_content(htm); await pg.wait_for_timeout(400)
                await pg.screenshot(path=OUT+f'{k}-{i+1}.png')
        await b.close()
asyncio.run(main())
