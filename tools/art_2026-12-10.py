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

# ===== 10/12 =====
def kid(x,y,c,s=1): return g_(x,y,s,C(0,-34,20,c)+P('M-30 40C-30 -14 30 -14 30 40Z',c))
def panel(c): return R(0,0,920,440,c,28)
def isl(x,y,w,h,c,st=None):
    return P(f'M{x} {y}L{x+w*.28} {y-h*.7}L{x+w*.46} {y-h}L{x+w*.72} {y-h*.5}L{x+w} {y}Z',c,st,4 if st else 0)
def sea(y,c,wc,n=3):
    return R(0,y,920,440-y,c,0)+waves(y+22,wc,n,34,5,0,920)
def bldg(x,y,w,h,c,acc,door=True):
    g=R(x,y,w,h,c,6,acc,5)+P(f'M{x-14} {y}L{x+w/2} {y-60}L{x+w+14} {y}Z',acc,None)
    n=3
    for i in range(n):
        ax=x+w*(i+.5)/n
        g+=P(f'M{ax-22:.0f} {y+h}V{y+62}C{ax-22:.0f} {y+30} {ax+22:.0f} {y+30} {ax+22:.0f} {y+62}V{y+h}Z',IV if c!=IV else SAND,None)
    return g
def doc(x,y,w,h,fc=IV,lines=4,lc=G,op=.35,off=86):
    g=R(x,y,w,h,fc,12,G,6)
    for i in range(lines): g+=P(f'M{x+24} {y+off+i*34}H{x+w-24-(i%2)*40}',st=lc,w=8,extra=f'opacity="{op}"')
    return g
def heart(x,y,s,c): return g_(x,y,s,P('M0 40C-70 -10 -60 -60 -28 -60C-10 -60 0 -46 0 -36C0 -46 10 -60 28 -60C60 -60 70 -10 0 40Z',c))
def stamp(x,y,r,c,t1,t2,rot=-14):
    return g_(x,y,1,C(0,0,r,'none',c,7)+C(0,0,r-14,'none',c,3)+lab(0,-4,t1,17,c,800,2)+lab(0,22,t2,17,c,800,2),rot)
def mag(x,y,s,c=GOLD):
    return g_(x,y,s,C(0,0,58,'none',c,16)+P('M42 42L100 100',st=c,w=22))
def bottle(x,y,c,s=1): return g_(x,y,s,R(-14,-70,28,24,c,6)+R(-26,-48,52,100,c,14)+R(-20,-10,40,30,IV,4))
def crate(x,y,s=1): return g_(x,y,s,R(-70,-40,140,90,GOLD,8,G,5)+P('M-70 -4H70M-70 28H70',st=G,w=4)+R(-24,-62,48,28,IV,6,G,4))

# --- NOTÍCIA
def a_n_cover():
    g=panel(G)+sun_(130,90,34)
    for x,y,w,h in [(40,300,170,70),(240,300,110,46),(380,300,200,90),(610,300,90,40)]: g+=isl(x,y,w,h,SAND)
    g+=sea(300,G2,GOLD,4)
    g+=bldg(730,190,140,130,IV,TERRA)
    g+=heart(800,265,.62,TERRA)
    g+=R(660,296,260,6,GOLD)
    return g
def a_n_doc():
    g=panel(G)+doc(300,36,320,368,IV,4,off=118)+lab(460,92,'REFERÊNCIA',26,G,800,5)+lab(460,126,'09/12/2026',28,TERRA,800,3)
    g+=R(40,110,210,100,GOLD,20,IV,5)+lab(145,152,'EMERGÊNCIA',20,G,800,3)+T(145,192,'CANÁRIAS',32,G,'Lora')
    g+=R(670,230,210,100,TERRA,20,IV,5)+lab(775,272,'EMERGÊNCIA',20,IV,800,3)+T(775,312,'MADRI',32,IV,'Lora')
    g+=P('M252 160H300',st=GOLD,w=8)+P('M670 280H620',st=TERRA,w=8)
    g+=stamp(460,335,62,TERRA,'TOMA DE','RAZÃO')
    return g
def a_n_can():
    g=panel(IV)
    g+=sun_(780,90,32)
    for x,y,w,h in [(40,300,150,80),(210,300,90,44),(320,300,170,110),(510,300,100,50),(630,300,200,70)]: g+=isl(x,y,w,h,G)
    g+=sea(300,G2,GOLD,3)
    g+=R(50,30,420,84,TERRA,24,G,5)+T(260,90,'17.797.185,58 €',46,IV,'Lora')
    g+=crate(640,386,1.05)+bottle(760,372,TERRA,.95)+bottle(812,376,G,.85)
    g+=R(50,128,160,40,G,20)+lab(130,155,'SERVIÇOS',19,IV,800,3)
    g+=R(224,128,300,40,G,20)+lab(374,155,'SUPRIMENTOS BÁSICOS',19,IV,800,2)
    return g
def a_n_mad():
    g=panel(G)
    g+=bldg(60,190,300,160,IV,GOLD)+R(40,350,340,8,GOLD)
    g+=P('M520 40H800V230C800 320 660 372 660 372C660 372 520 320 520 230Z',IV,GOLD,8)
    g+=kid(660,210,G,1.9)+heart(660,300,.28,TERRA)
    g+=R(420,380,300,50,TERRA,25,GOLD,5)+T(570,415,'468.000 €',34,IV,'Lora')
    g+=lab(210,90,'COMUNIDADE',22,GOLD,800,5)+lab(210,124,'DE MADRI',22,GOLD,800,5)
    return g
def a_n_no():
    g=panel(G)+doc(60,40,330,360,IV,5)+lab(225,92,'REFERÊNCIA',24,G,800,4)
    for i,t in enumerate(['PESSOAS ATENDIDAS','PRAZOS DOS SERVIÇOS']):
        y=90+i*130
        g+=R(450,y,420,96,SAND,48,GOLD,6)+lab(690,y+56,t,22,G,800,2)+C(500,y+48,26,TERRA,IV,4)+T(500,y+60,'?',40,IV,'Lora')
    g+=mag(300,330,1.0,GOLD)
    g+=lab(660,372,'NÃO DETALHADO',22,GOLD,800,5)+lab(660,404,'NA REFERÊNCIA CONSULTADA',20,SAND,800,3)
    return g
def a_n_book():
    g=panel(TERRA)
    g+=P('M460 90C390 60 250 60 140 90V360C250 330 390 330 460 360Z',IV,G,7)+P('M460 90C530 60 670 60 780 90V360C670 330 530 330 460 360Z',SAND,G,7)
    for i in range(4):
        g+=P(f'M180 {140+i*40}H420',st=G,w=8,extra='opacity=".3"')+P(f'M500 {140+i*40}H740',st=G,w=8,extra='opacity=".3"')
    g+=C(460,230,64,GOLD,G,7)+lab(460,222,'FICHA',20,G,800,3)+lab(460,248,'OFICIAL',20,G,800,3)
    g+=P('M430 292V340L460 320L490 340V292',G)
    g+=check(820,80,36,G,IV)+check(100,80,36,G,IV)
    return g
NOT=[
 page(1350,TERRA,f"""{bracket(SAND)}{kick('Notícia · Migração',SAND)}
 {title(f'Governo registra duas <span style="color:{SAND};font-style:italic">emergências</span> de acolhimento migratório',IV,170,76,860)}
 {body('O que consta na referência oficial do Consejo de Ministros de 9 de dezembro.',IV,520,38,880)}
 {sv(a_n_cover(),80,660,920,440,'0 0 920 440')}{foot(IV)}{deslize(SAND)}"""),
 sheet2(IV,G,TERRA,'O registro','Referência de 9 de dezembro',a_n_doc(),'O Consejo de Ministros tomou razão de duas declarações de emergência na área de <b>Inclusión, Seguridad Social y Migraciones</b>, segundo a referência oficial.'),
 sheet2(G,IV,GOLD,'Canárias','Atenção humanitária',a_n_can(),'Serviços e aquisição de suprimentos básicos para a atenção humanitária de pessoas migrantes que chegaram às Ilhas Canárias. Valor: <b>17.797.185,58 €</b>.'),
 sheet2(SAND,G,TERRA,'Madri','Menores não acompanhados',a_n_mad(),'Ampliação da emergência para serviços a menores não acompanhados solicitantes de proteção internacional na Comunidade de Madri. Valor: <b>468.000 €</b>.'),
 sheet2(G2,IV,GOLD,'O que não consta','Detalhes não informados',a_n_no(),'A referência consultada não detalha o número de pessoas atendidas nem os prazos dos serviços. Os acordos tratam de acolhimento, não de regras de residência.'),
 sheet2(IV,G,TERRA,'Na prática','Consulte a ficha oficial',a_n_book(),'Para pedidos de residência, visto ou nacionalidade, vale a ficha oficial do Ministerio de Inclusión e a norma vigente na data do pedido.'),
 closing(1350,G,IV,GOLD,'Fonte: La Moncloa, Referencia do Consejo de Ministros<br>de 09/12/2026 (Inclusión, Seguridad Social y Migraciones).<br>Consulta em 10/12/2026.')]

# --- IMIGRAÇÃO (voluntariado, Hoja 4)
def vest(x,y,c,s=1): return g_(x,y,s,C(0,-34,20,c)+P('M-30 40C-30 -14 30 -14 30 40Z',c)+P('M-14 -10L0 30L14 -10Z',GOLD)+P('M-30 40L-14 -10M30 40L14 -10',st=IV,w=3))
def a_i_cover():
    g=panel(G)+sun_(780,86,30)
    g+=heart(460,190,2.0,TERRA)+C(460,170,60,'none',GOLD,0)
    g+=vest(180,340,GOLD,1.7)+vest(740,340,SAND,1.7)+vest(330,376,IV,1.2)+vest(600,376,GOLD,1.2)
    g+=P('M40 410H880',st=GOLD,w=8)
    g+=P('M100 120C140 70 190 70 220 110',st=GOLD,w=5,extra='stroke-dasharray="3 14"')
    return g
def a_i_what():
    g=panel(G)+bldg(60,170,240,190,IV,GOLD)+lab(180,392,'ENTIDADE REGISTRADA',20,GOLD,800,3)
    g+=vest(480,300,GOLD,2.0)+heart(480,120,.5,TERRA)
    g+=C(740,240,90,IV,GOLD,7)+T(740,266,'€',90,G,'Lora')+P('M668 168L812 312',st=TERRA,w=14)
    g+=lab(740,370,'NÃO REMUNERADO',22,IV,800,3)+lab(740,400,'SALVO REEMBOLSO',18,SAND,800,2)
    return g
def a_i_req():
    g=panel(SAND)
    items=[(160,'ENTIDADE','REGISTRADA'),(460,'MEIOS','ECONÔMICOS'),(760,'SEGURO','DE SAÚDE')]
    for i,(x,a,b) in enumerate(items):
        g+=R(x-130,40,260,360,[G,TERRA,G2][i],24,GOLD,6)
        if i==0: g+=P(f'M{x-50} 190V120L{x} 84L{x+50} 120V190Z',IV)+R(x-14,150,28,40,G)
        if i==1: g+=R(x-56,106,112,78,IV,12)+C(x,145,24,GOLD)+T(x,156,'€',34,G,'Lora')
        if i==2: g+=P(f'M{x-48} 100H{x+48}V160C{x+48} 190 {x} 210 {x} 210C{x} 210 {x-48} 190 {x-48} 160Z',IV)+P(f'M{x-22} 150H{x+22}M{x} 128V172',st=TERRA,w=10)
        g+=lab(x,270,a,26,IV,800,3)+lab(x,304,b,24,SAND if i==1 else GOLD,800,3)+check(x,350,22,GOLD,G)
    return g
def a_i_docs():
    g=panel(G)
    g+=g_(170,235,1,R(-110,-150,220,300,IV,12,G,6)+lab(0,-96,'EX-00',48,G,800,4)+P('M-80 -50H80M-80 -14H80M-80 22H50',st=G,w=9,extra='opacity=".4"'),-8)
    g+=g_(400,225,1,R(-105,-145,210,290,G2,14,GOLD,6)+C(0,-40,50,'none',GOLD,6)+P('M-50 -40H50M0 -90V10',st=GOLD,w=4)+lab(0,70,'PASSAPORTE',20,GOLD,800,2)+lab(0,100,'VALIDADE ≥ 1 ANO',16,SAND,800,2),4)
    g+=g_(640,235,1,R(-110,-140,220,280,SAND,12,G,6)+P('M-30 -60H30M0 -90V-30',st=TERRA,w=18)+lab(0,40,'ATESTADO',22,G,800,2)+lab(0,70,'MÉDICO',22,G,800,2),9)
    g+=g_(820,250,1,R(-70,-100,140,200,TERRA,12,IV,5)+lab(0,0,'SEGURO',20,IV,800,2)+lab(0,30,'SAÚDE',20,IV,800,2),-6)
    g+=R(80,378,350,48,GOLD,24)+lab(255,410,'ACORDO COM A ENTIDADE',20,G,800,2)
    g+=R(450,378,390,48,TERRA,24,IV,4)+lab(645,410,'TRADUÇÃO JURADA · APOSTILA',19,IV,800,2)
    return g
def a_i_cons():
    g=panel(IV)
    g+=bldg(80,150,300,200,G,GOLD)+R(130,350,200,8,GOLD)
    g+=P('M200 70V30',st=G,w=6)+P('M200 30H270V66H200',TERRA,None)+lab(200,396,'CONSULADO / MISSÃO',18,G,800,2)
    g+=P('M410 250H520',st=GOLD,w=10)+P('M498 222L528 250L498 278',st=GOLD,w=10)
    g+=R(560,80,290,260,G,22,GOLD,6)+R(560,80,290,64,TERRA,22,GOLD,6)+R(560,120,290,24,TERRA)+lab(705,124,'PRAZO PREVISTO',24,IV,800,4)
    g+=T(705,250,'1 mês',84,IV,'Lora')+lab(705,306,'PARA RESOLVER',22,GOLD,800,3)
    g+=lab(705,380,'DESDE O DIA SEGUINTE AO PEDIDO',17,G,800,2)
    return g
def a_i_dur():
    g=panel(TERRA)
    g+=lab(460,66,'DURAÇÃO DO VOLUNTARIADO',26,IV,800,4)
    g+=R(60,90,800,46,IV,23)+R(60,90,600,46,GOLD,23)+lab(360,122,'MÁXIMO DE 1 ANO',22,G,800,3)
    g+=P('M660 150V210',st=IV,w=5)+C(660,222,16,GOLD,IV,5)+lab(770,228,'VENCIMENTO',22,IV,800,3)
    g+=R(330,300,230,64,G,18,IV,4)+lab(445,326,'ANTES: ATÉ',17,SAND,800,2)+lab(445,352,'2 MESES',24,GOLD,800,2)
    g+=R(700,300,200,64,G,18,IV,4)+lab(800,326,'DEPOIS: ATÉ',17,SAND,800,2)+lab(800,352,'3 MESES',24,GOLD,800,2)
    g+=P('M560 332H640M660 240V300M660 300H700',st=IV,w=4)
    g+=R(60,390,380,40,SAND,20)+lab(250,417,'RENOVAÇÃO: UMA VEZ, ATÉ 1 ANO',17,G,800,2)
    return g
IM=[
 page(1350,G2,f"""{bracket(GOLD)}{kick('Imigração · Voluntariado',GOLD)}
 {title(f'Quer fazer <span style="color:{GOLD};font-style:italic">voluntariado</span> na Espanha? Veja a autorização de estância',IV,170,74,860)}
 {body('O que prevê a Hoja 4 do Ministerio de Inclusión.',SAND,560,40,900)}
 {sv(a_i_cover(),80,680,920,440,'0 0 920 440')}{foot(IV)}{deslize(GOLD)}"""),
 sheet2(SAND,G,TERRA,'O que é','Estância para voluntariado',a_i_what(),'Autorização de estância de longa duração para participar de um programa de voluntariado. As atividades não são remuneradas, salvo reembolso de despesas ou dinheiro de bolso.'),
 sheet2(IV,G,TERRA,'Requisitos','Três pontos centrais',a_i_req(),'Entre outros: acordo com entidade de voluntariado legalmente registrada, meios econômicos para a estadia e o retorno, e seguro de saúde com empresa autorizada na Espanha.'),
 sheet2(TERRA,IV,SAND,'Documentos','O que reunir',a_i_docs(),'Formulário EX-00, passaporte válido por ao menos um ano, acordo, seguro, atestado médico e taxa. Acima de seis meses, maiores de idade apresentam antecedentes penais.'),
 sheet2(G,IV,GOLD,'Onde pedir','Consulado da sua residência',a_i_cons(),'O pedido é presencial, na Missão Diplomática ou Escritório Consular espanhol da circunscrição de residência. A ficha oficial prevê um mês para a resolução.'),
 sheet2(SAND,G,TERRA,'Duração','Até um ano',a_i_dur(),'A autorização acompanha a duração do serviço, no máximo um ano. A renovação, também até um ano, pode ser pedida uma vez, até dois meses antes ou três meses depois do vencimento.'),
 closing(1350,IV,G,TERRA,'Fonte: Ministerio de Inclusión, Seguridad Social y Migraciones,<br>Hoja informativa 4 (atualizada em maio de 2025).<br>Consulta em 10/12/2026.')]

# --- REEL (Sidros de Valdesoto)
def sidro(x,y,s=1):
    g=P('M-60 220V70C-60 10 60 10 60 70V220Z',IV,G,6)+P('M-60 130C-20 150 20 150 60 130V160C20 180 -20 180 -60 160Z',TERRA,None)
    for bx in (-40,-14,14,40): g+=P(f'M{bx} 160V190',st=GOLD,w=4)+C(bx,196,9,GOLD,G,3)
    g+=C(0,-10,46,SAND,G,6)+P('M-46 -22L0 -230L46 -22Z',TERRA,G,6)
    for k,c in enumerate((GOLD,IV,G2,GOLD)): g+=P(f'M{-26+k*18} -90C{-40+k*22} -50 {-20+k*22} -20 {-30+k*22} 10',st=c,w=7)
    g+=P('M-60 90L-96 170M60 90L96 170',st=IV,w=24)+C(-98,176,15,SAND,G,4)+C(98,176,15,SAND,G,4)+P('M-70 220H70',st=G,w=0)
    return g_(x,y,s,g)
def horreo(x,y,s=1,c=TERRA):
    g=''
    for px in (-70,-20,30,80): g+=R(px-6,70,12,70,G,3)
    g+=R(-100,0,200,76,SAND,6,G,5)+P('M-120 4L0 -64L120 4Z',c,G,6)
    for i in range(6): g+=P(f'M{-80+i*32} 8V70',st=G,w=3,extra='opacity=".4"')
    g+=P('M-100 76H100',st=G,w=5)
    return g_(x,y,s,g)
def hills(c,y=330): return P(f'M0 {y}C160 {y-110} 300 {y-30} 450 {y-70}C600 {y-110} 760 {y-30} 920 {y-80}V440H0Z',c)
def a_r1():
    g=panel(G2)+C(780,90,44,GOLD)+hills(G,300)+horreo(190,260,1.15)+P('M420 380H900',st=GOLD,w=6)
    g+=sidro(650,240,.9)
    for x,y in ((120,100),(330,60),(470,120)): g+=star(x,y,10,SAND)
    return g
def a_r2():
    g=panel(G)
    g+=P('M110 80H810L850 170H70Z',IV,GOLD,6)+R(70,170,780,66,TERRA,10,GOLD,6)
    for i,x in enumerate((140,290,440,590,740)): g+=P(f'M{x} 236V285',st=GOLD,w=6)+C(x,310,34,GOLD,IV,6)+P(f'M{x-16} 318H{x+16}',st=G,w=6)+C(x,330,8,G)
    g+=R(250,380,420,48,SAND,24)+lab(460,412,'FAIXA COM CENCERROS',20,G,800,4)
    g+=lab(460,134,'CAMISA BRANCA',24,G,800,5)
    return g
def a_r3():
    g=panel(G)+hills(G2,320)
    ch=[(110,'VIEYU',SAND),(260,'VIEYA',GOLD),(410,'DAMA',IV),(560,'POLÍCIA',SAND),(710,'CEGO',GOLD),(850,'DIABO',TERRA)]
    for x,t,c in ch:
        g+=kid(x,270,c,1.5)+lab(x,395,t,18,IV,800,2)
    g+=P('M80 310L90 340',st=IV,w=6)+P('M846 215L836 185M866 215L876 185',st=TERRA,w=8)
    g+=P('M560 220H640',st=GOLD,w=0)+R(536,208,48,10,GOLD,3)
    g+=lab(460,60,'CENAS DO COTIDIANO COM REFERÊNCIAS À ATUALIDADE',20,GOLD,800,3)
    return g
def a_r4():
    g=panel(G)
    g+=P('M80 210H840',st=GOLD,w=10)
    for x,t,s,c in [(140,'DEZEMBRO','INÍCIO DO CICLO',SAND),(470,'REIS','6 DE JANEIRO',IV),(780,'1.º DOMINGO','DEPOIS DE REIS',GOLD)]:
        g+=C(x,210,28,c,G,6)+lab(x,142,t,26,c,800,3)+lab(x,290,s,19,SAND,800,2)
    g+=star(780,210,16,TERRA)
    g+=P('M140 190C260 90 360 90 470 190',st=SAND,w=4,extra='stroke-dasharray="3 14"')
    g+=P('M730 330H850V380C850 405 790 420 790 420C790 420 730 405 730 380Z',TERRA,GOLD,5)+lab(790,370,'BIC',22,IV,800,3)
    g+=lab(560,382,'IMATERIAL · 2019',22,GOLD,800,4)
    return g
def reel2(bg,acc,fg,tt,tx,art,ty=620,h=780,y=960):
    return reel(bg,acc,fg,title(tt,fg,240,92)+body(tx,fg,ty,50)+sv(art,80,y,920,440,'0 0 920 440').replace('width="920" height="440"','width="920" height="440"'))
CC=[
 reel2(G,GOLD,IV,f'Nas Astúrias, o inverno tem uma <span style="color:{GOLD};font-style:italic">mascarada</span>','Os Sidros e as Comedies de Valdesoto, em Siero, fazem parte do ciclo do carnaval, que se inicia em dezembro.',a_r1(),700,0,1080),
 reel2(IV,TERRA,G,f'Vestidos de <span style="color:{TERRA};font-style:italic">branco</span>','Os sidros percorrem as ruas de camisa e calça brancas, com uma faixa vermelha da qual pendem cencerros. Pedem o aguinaldo.',a_r2(),620,0,1080),
 reel2(TERRA,SAND,IV,f'Depois, as <span style="color:{SAND};font-style:italic">comedies</span>','O cortejo apresenta cenas do cotidiano com referências à atualidade. Há o vieyu, a vieya, as damas, os comerciantes, a polícia e um cego ou diabo.',a_r3(),620,0,1080),
 reel2(SAND,TERRA,G,f'Patrimônio <span style="color:{TERRA};font-style:italic">imaterial</span>','Hoje, o ritual acontece no primeiro domingo depois de Reis. Em 2019, o Principado das Astúrias o declarou Bien de Interés Cultural de caráter imaterial.',a_r4(),620,0,1080),
 closing(1920,G2,IV,GOLD,'Fonte: BOE nº 163, de 09/07/2019 (Decreto 42/2019,<br>Principado de Asturias). Consulta em 10/12/2026.',logo=460,serif_sz=88,top=.17)]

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

