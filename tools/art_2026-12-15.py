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

# ===== 15/12 =====
def tx(x,y,t,fs,c,w=800,ls=3): return T(x,y,t,fs,c,'Inter',w,ls)
def serif(x,y,t,fs,c,ls=0): return T(x,y,t,fs,c,'Lora',700,ls)
def full(art,h,y=0,w=1080): return svg(f'0 0 {w} {h}',art,w,h,f'left:0;top:{y}px')
def rr(x,y,s,inner,rot=0): return g_(x,y,s,inner,rot)
def swipe(c,y=1262): return at(790,y,f'<span class=kick style="color:{c};font-size:25px">Deslize →</span>',240)
def hl(t,c): return f'<span style="color:{c};font-style:italic">{t}</span>'
def CO(x,y,r,fill,op=1): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" fill-opacity="{op}"/>'

# ---------- NOTÍCIA: Moncloa e a entrega das pastas ----------
def folder(x,y,s,c,rot=0): return rr(x,y,s,P('M-90 -60H-20L0 -84H90V70H-90Z',c,G,7)+R(-90,-52,180,122,c,8,G,7)+P('M-60 -10H60M-60 24H20',st=G,w=8,extra='opacity=".4"'),rot)
def ncover():
    g=E_(540,520,500,60,G)
    g+=R(210,370,660,34,SAND,6,G,6)+R(240,404,600,30,G2,0)
    g+=''.join(R(262+i*100,205,56,165,IV,6,G,6) for i in range(6))
    g+=R(230,176,620,36,GOLD,6,G,6)+P('M210 176L540 40L870 176Z',IV,GOLD,9)+C(540,128,30,TERRA,G,6)
    g+=folder(330,490,.9,TERRA,-8)+folder(750,490,.9,GOLD,8)
    g+=P('M440 470H640M600 440L640 470L600 500',st=IV,w=12)
    g+=C(940,110,84,IV,GOLD,8)+serif(940,142,'?',104,TERRA)
    return g
def n_reuniao():
    g=person(280,400,TERRA,2.5)+person(800,400,GOLD,2.5)
    g+=rr(540,290,1,P('M-62 -120H62L8 0L62 120H-62L-8 0Z',IV,G,7)+P('M-34 -92H34L0 -34Z',GOLD)+P('M-40 100Q0 52 40 100Z',GOLD))
    g+=tx(540,480,'≈ 2 HORAS',36,IV,900,4)+tx(540,530,'NA MONCLOA',26,GOLD,800,5)
    return g
def n_equipes():
    g=person(180,330,TERRA,1.6)+person(330,350,GOLD,1.4)+person(760,330,G2,1.6)+person(910,350,G,1.4)
    g+=P('M440 310H640M480 276L436 310L480 344M600 276L644 310L600 344',st=G,w=14)
    g+=R(110,470,300,70,G,35,GOLD,6)+tx(260,518,'PP',40,IV,900,6)+R(660,470,300,70,G,35,GOLD,6)+tx(810,518,'GOVERNO',34,IV,900,4)
    return g
def n_vox():
    g=CO(400,280,190,G2)+CO(680,280,190,TERRA,.9)
    g+=C(540,280,86,IV,GOLD,8)+tx(540,270,'PACTO',32,G,900,3)+tx(540,312,'até 23/12',26,TERRA,800,1)
    g+=tx(300,300,'PP',66,IV,900,6)+tx(790,300,'VOX',66,IV,900,6)
    return g
def bubble(x,y,w,h,c,tail,rot=0):
    return rr(x,y,1,R(-w/2,-h/2,w,h,c,36,G,8)+P(f'M{tail*70} {h/2-6}L{tail*110} {h/2+70}L{tail*20} {h/2-6}Z',c,G,8),rot)
def n_imig():
    g=bubble(330,230,440,250,TERRA,-1,-3)+bubble(760,300,420,250,G2,1,3)
    g+=tx(330,215,'VOX',46,IV,900,6)+tx(330,262,'“remigração”',34,IV,700,0)
    g+=tx(760,285,'PP',46,IV,900,6)+tx(760,332,'outra leitura',34,IV,700,0)
    g+=rr(545,470,1,C(0,0,50,GOLD,G,7)+tx(0,16,'≠',54,G,900,0))
    return g
def n_lei():
    cols=[IV,SAND,GOLD,TERRA]; lab_=['NEGOCIAÇÃO','ACORDO','VOTAÇÃO','NO BOE']
    g=''
    for i in range(4):
        h=110+i*120; x=60+i*240
        g+=R(x,570-h,240,h,cols[i],0,G,7)+tx(x+120,570-h+54,lab_[i],25,G,900,2)
    g+=P('M130 460V330',st=G,w=9)+P('M130 330H240L215 360L240 390H130Z',TERRA,G,6)+tx(185,366,'HOJE',20,IV,900,2)
    return g
def nslide(bg,fg,acc,k,tt,txt,art,band):
    return page(1350,bg,f"""{bracket(acc)}{kick(k,acc)}{title(tt,fg,166,70,880)}{rule(372,acc)}{body(txt,fg,404,40,900)}
    <div class=abs style="left:40px;top:610px;width:1000px;height:580px;border-radius:24px 24px 500px 500px;background:{band}"></div>{full(art,580,620)}{foot(fg)}""")
NT=[
 page(1350,G,f"""{bracket(GOLD)}{kick('Notícia · Novo governo',GOLD)}
 {title(f'Sánchez e Feijóo se reuniram. {hl("O que ficou definido?",GOLD)}',IV,190,84,900)}
 {body('Repasse de poderes e negociação com o Vox, em 15 de dezembro de 2026.',SAND,520,34,860)}{full(ncover(),640,630)}{foot(IV)}{swipe(GOLD,1190)}"""),
 nslide(IV,G,TERRA,'Segunda-feira, 14/12','A reunião na Moncloa','Segundo a imprensa, o encontro começou às 10h e durou cerca de duas horas. Foi o primeiro passo do repasse de poderes.',n_reuniao(),G2),
 nslide(G2,IV,GOLD,'Equipes de transição','Feijóo pediu uma equipe oficial','Segundo a imprensa, pelo PP lideram Alma Ezcurra e Marta Varela; pelo Governo, Diego Rubio e Félix Bolaños.',n_equipes(),SAND),
 nslide(SAND,G,TERRA,'O papel do Vox','O Vox participará do repasse','Feijóo disse esperar um pacto de programa antes de 23/12. A divisão de ministérios ficaria para uma segunda fase.',n_vox(),IV),
 nslide(G,IV,GOLD,'Imigração','Feijóo evitou apoiar a “remigração”','Segundo o Canal 4 Diario, ele defendeu facilitar o retorno de espanhóis e expulsar quem cometa crimes ou esteja irregular.',n_imig(),G2),
 nslide(TERRA,IV,SAND,'Para quem é estrangeiro','Declaração política não é lei','Nada do que se negocia altera, por si, a sua situação. Mudanças precisam ser aprovadas e publicadas. As Cortes se constituem em 23/12.',n_lei(),G),
 closing(1350,IV,G,TERRA,'Fontes: OKDiario e Canal 4 Diario (14/12/2026).<br>Consulta em 15/12/2026.',top=.09)]

# ---------- IMIGRAÇÃO: Hoja 7 renovação não lucrativa ----------
def idcard(x,y,s,c=G,rot=0,lab='RESIDÊNCIA'):
    return rr(x,y,s,R(-230,-140,460,280,c,28,GOLD,8)+R(-230,-140,460,64,G2,28)+R(-230,-100,460,24,G2)+tx(0,-92,lab,32,IV,900,6)+C(-130,10,50,SAND)+P('M-176 110C-176 40 -84 40 -84 110Z',SAND)+P('M-50 -10H170M-50 30H120M-50 70H150',st=IV,w=11,extra='opacity=".5"')+R(120,60,70,52,GOLD,8,G,5),rot)
def icov():
    g=C(540,300,290,SAND)
    g+=idcard(540,300,1,G,-4)
    g+=P('M-250 -100A272 272 0 0 1 150 -228',st=TERRA,w=20).replace('<path','<path transform="translate(540 300)"')
    g+=f'<path transform="translate(540 300)" d="M200 -226L120 -280L110 -190Z" fill="{TERRA}"/>'
    g+=P('M-250 100A272 272 0 0 0 150 228',st=GOLD,w=20).replace('<path','<path transform="translate(540 300)"')
    g+=f'<path transform="translate(540 300)" d="M-200 226L-120 280L-110 190Z" fill="{GOLD}"/>'
    return g
def house(x,y,s): return rr(x,y,s,P('M-200 -20L0 -190L200 -20Z',TERRA,G,8)+R(-160,-20,320,220,IV,6,G,8)+R(-40,60,80,140,G2,6,G,6)+R(-130,10,60,60,GOLD,4,G,5)+R(70,10,60,60,GOLD,4,G,5))
def q_quem():
    g=house(300,300,1)+idcard(780,360,.72,G2,5,'TIE')
    g+=C(900,110,70,IV,TERRA,9)+star(900,110,36,G)+P('M852 62L948 158',st=TERRA,w=13)
    return g
def q_quando():
    g=R(80,270,300,74,GOLD,12,G,6)+R(380,270,540,74,TERRA,12,G,6)
    g+=tx(230,318,'ANTES · 2 MESES',27,G,900,2)+tx(650,318,'DEPOIS · ATÉ 3 MESES',27,IV,900,2)
    g+=P('M380 220V394',st=G,w=9)+R(380,176,230,48,G,10)+tx(495,208,'VENCIMENTO',24,IV,900,2)
    g+=rr(230,150,1,R(-40,-50,80,92,IV,10,G,6)+R(-40,-50,80,24,TERRA,10)+P('M-18 0H18M-18 20H8',st=G,w=7))
    g+=P('M80 440V470H920V440',st=G,w=8)+tx(500,520,'VALIDADE PRORROGADA ATÉ A RESOLUÇÃO',26,G,800,2)
    return g
def tile(x,y,w,h,inner,lab_,c=IV): return R(x,y,w,h,c,26,G,7)+inner+tx(x+w/2,y+h-26,lab_,27,G,900,3)
def q_req():
    g=tile(70,30,440,240,CO(200,120,0,G)+''.join(E_(290,186-i*26,70,22,GOLD,G,6) for i in range(4))+E_(290,82,70,22,GOLD,G,6)+serif(290,106,'€',40,G),'MEIOS')
    g+=tile(570,30,440,240,P('M790 70L850 90V140C850 180 820 200 790 210C760 200 730 180 730 140V90Z',G2,G,7)+P('M790 105V170M760 138H820',st=IV,w=13),'SEGURO SAÚDE')
    g+=tile(70,300,440,240,R(200,330,180,130,SAND,12,G,6)+R(200,330,180,34,TERRA,12)+serif(290,440,'183',64,G),'DIAS NO ANO')
    g+=tile(570,320,440,240,person(720,428,TERRA,.9)+R(790,380,110,80,GOLD,6,G,6)+P('M845 380V460',st=G,w=5),'MATRÍCULA')
    return g
def q_onde():
    g=rr(320,300,1,R(-250,-200,500,380,IV,22,G,8)+R(-250,-200,500,64,G,22)+R(-250,-170,500,34,G)+C(-210,-168,10,TERRA)+C(-176,-168,10,GOLD)+C(-142,-168,10,IV)
      +R(-110,-188,330,40,G2,20)+tx(55,-160,'MERCURIO',24,IV,900,3)
      +P('M-200 -80H200M-200 -40H120M-200 0H160',st=G,w=12,extra='opacity=".3"')+R(-120,70,240,60,TERRA,30)+tx(0,110,'EX-01',32,IV,900,3))
    g+=rr(790,200,1,R(-150,-110,300,220,TERRA,20,G,7)+serif(0,24,'3',120,IV)+tx(0,70,'MESES',28,IV,900,4)+tx(0,-70,'RESOLUÇÃO',24,SAND,900,3))
    g+=P('M790 330V380M764 358L790 388L816 358',st=G,w=11)
    g+=rr(790,470,1,R(-150,-80,300,160,GOLD,20,G,7)+serif(-60,24,'2',100,G)+tx(60,-6,'ANOS',32,G,900,4)+tx(60,32,'renovação',24,G,800,2))
    return g
def q_dep():
    g=rr(300,300,1,R(-190,-125,380,250,IV,14,G,8)+P('M-190 -125L0 20L190 -125',st=G,w=9)+C(160,-110,60,TERRA,G,7)+tx(160,-98,'10',40,IV,900,0)+tx(160,-62,'dias',22,IV,800,0),-4)
    g+=P('M-20 290H80',st=G,w=0)
    g+=idcard(770,260,.62,G2,6,'TIE')
    g+=rr(860,430,1,C(0,0,86,GOLD,G,8)+serif(0,12,'1',70,G)+tx(0,52,'MÊS',26,G,900,4))
    return g
def islide(i,bg,fg,acc,tt,txt,art,panel,kk='Renovação · Hoja 7'):
    return page(1350,bg,f"""{bracket(acc)}{kick(kk,acc)}
    <div class=abs style="left:40px;top:160px;width:1000px;height:580px;border-radius:40px;background:{panel}"></div>{full(art,580,160)}
    {title(tt,fg,772,64,920)}{rule(866,acc)}{body(txt,fg,898,36,920)}{path_(i,fg,acc)}{foot(fg)}""")
def path_(i,c,done):
    g=P('M150 30H930',st=c,w=6,extra='opacity=".45"')
    for k in range(5):
        x=150+k*195; on=(k==i)
        g+=C(x,30,24 if on else 13,done if on else c)+(C(x,30,9,c) if on else '')
    return full(g,60,1152)
IM=[
 page(1350,SAND,f"""{bracket(TERRA)}{kick('Imigração · Renovação',TERRA)}{full(icov(),620,160)}
 {title(f'A sua residência não lucrativa vai vencer? {hl("Veja a renovação",TERRA)}',G,815,76,920)}
 {body('O que diz a ficha oficial do Ministério de Inclusão (Hoja 7).',INK,1130,32,700)}{foot(G)}{swipe(TERRA,1130)}"""),
 islide(0,G,IV,GOLD,'Quem pode pedir','A própria titular ou o titular da residência temporal não lucrativa. Não vale para cidadãos da UE, do EEE ou da Suíça, nem para seus familiares sob o regime comunitário.',q_quem(),G2),
 islide(1,IV,G,TERRA,'Quando pedir','Nos dois meses anteriores ao vencimento ou nos três meses seguintes, sem prejuízo de possível processo sancionador. A ficha indica que o pedido prorroga a validade até a resolução.',q_quando(),SAND),
 islide(2,TERRA,IV,SAND,'Requisitos','Meios econômicos para viver sem trabalhar, seguro de saúde mantido, sem antecedentes penais, mais de 183 dias na Espanha no ano civil e filhos em idade escolar matriculados.',q_req(),G),
 islide(3,G2,IV,GOLD,'Onde e quanto tempo','Pedido telemático, pela sede eletrônica Mercurio, com o formulário EX-01. A ficha prevê resolução em 3 meses; a renovação vale por 2 anos, salvo longa duração.',q_onde(),SAND),
 islide(4,SAND,G,TERRA,'Depois da resposta','Em até um mês após a notificação, é preciso pedir a renovação do cartão (TIE) na polícia competente. Notificação eletrônica não acessada em 10 dias corridos é considerada recusada.',q_dep(),IV),
 closing(1350,G,IV,GOLD,'Fonte: Ministerio de Inclusión, Seguridad Social y Migraciones,<br>Hoja 7 (atualizada em maio de 2025). Consulta em 15/12/2026.')]

# ---------- REEL: Cabalgata de Reyes de Alcoy ----------
def camel(x,y,s,col,king=True):
    g=P('M-70 40V150M-26 40V150M40 40V150M84 40V150',st=G,w=26)+P('M-70 40V146M-26 40V146M40 40V146M84 40V146',st=col,w=13)
    g+=P('M-96 -10C-150 -70 -134 -120 -146 -156',st=G,w=52)+P('M-96 -10C-150 -70 -134 -120 -146 -156',st=col,w=36)
    g+=E_(0,0,118,62,col,G,7)+E_(8,-62,40,34,col,G,7)+E_(-168,-166,50,26,col,G,6,-18)+C(-176,-176,5,G)
    g+=P('M112 -10C150 20 140 70 150 100',st=G,w=9)+R(-52,-44,110,66,TERRA,10,G,6)+P('M-52 -14H58',st=GOLD,w=7)
    if king:
        g+=person(8,-96,IV,.52)+P('M-14 -134L-10 -162L0 -146L10 -164L16 -134Z',GOLD,G,4)
    return rr(x,y,s,g)
def torch(x,y,s=1): return rr(x,y,s,P('M0 0V150',st=G,w=14)+P('M0 0V150',st=GOLD,w=6)+flame(0,-18,.45))
def b1():
    g=R(40,10,1000,760,G,34,GOLD,9)
    g+=CO(850,150,64,IV)+CO(884,132,56,G)
    for x,y in [(160,90),(330,170),(520,80),(660,190),(240,250),(940,300),(90,330)]: g+=star(x,y,18,GOLD)
    g+=star(470,200,66,GOLD)
    sky=''
    for i,(x,w,h) in enumerate([(40,150,180),(190,120,240),(310,170,160),(480,130,220),(610,160,190),(770,120,250),(890,150,170)]):
        sky+=R(x,770-h,w,h,G2 if i%2 else '#154642',0,G,5)+R(x+24,770-h+40,28,34,GOLD,3)+R(x+w-54,770-h+40,28,34,GOLD,3)
    g+=sky
    g+=camel(250,520,.62,SAND)+camel(540,540,.62,GOLD)+camel(830,520,.62,IV)
    return g
def b2():
    g=C(540,330,230,IV,GOLD,14)+C(540,330,190,'none',TERRA,5)
    g+=tx(540,248,'DESDE',34,TERRA,900,8)+serif(540,370,'1885',136,G)+tx(540,430,'A MAIS ANTIGA',28,G,900,3)
    g+=torch(150,330,1.6)+torch(930,330,1.6)
    g+=rr(540,640,1,P('M-380 -50H380L340 0L380 50H-380L-340 0Z',TERRA,G,7)+tx(0,12,'FESTA DE INTERESSE TURÍSTICO NACIONAL',27,IV,900,2))
    return g
def b3():
    g=R(40,10,1000,760,G,34,GOLD,9)+R(40,610,1000,160,G2,0)
    g+=camel(540,420,1.42,GOLD)
    g+=''.join(CO(x,y,5,IV) for x,y in [(150,100),(300,60),(800,90),(930,160),(660,50)])
    g+=torch(150,460,1.5)+torch(930,460,1.5)+torch(300,520,1.1)+torch(790,520,1.1)
    return g
def b4():
    g=R(0,680,1080,160,G)+R(120,150,520,540,IV,8,G,9)+P('M90 150L380 20L670 150Z',TERRA,G,9)
    g+=''.join(R(160+i*165,200,110,170,G2,40,G,7) for i in range(3))+R(150,430,540,24,GOLD,6,G,6)+''.join(P(f'M{170+i*38} 454V520',st=G,w=7) for i in range(14))+R(150,520,540,20,GOLD,6,G,6)
    g+=R(250,560,100,130,G2,40,G,7)
    g+=P('M560 700L610 250M640 700L690 250',st=GOLD,w=16)+''.join(P(f'M{566+k*5} {640-k*70}H{644+k*5}',st=GOLD,w=11) for k in range(6))
    g+=person(655,360,TERRA,.55)+rr(704,330,1,R(-26,-26,52,52,GOLD,5,G,5)+P('M0 -26V26M-26 0H26',st=TERRA,w=7))
    g+=person(520,300,SAND,.6)+rr(790,440,1,R(-130,-120,260,240,SAND,20,G,7)+tx(0,-62,'5 DE',30,TERRA,900,4)+serif(0,24,'JAN',86,G)+tx(0,78,'2027',34,G,900,3))
    g+=star(880,150,30,GOLD)+star(960,260,20,TERRA)+star(760,90,22,GOLD)
    return g
def creel(bg,acc,fg,tt,txt,art,by,ay=850):
    return reel(bg,acc,fg,title(tt,fg,240,82,900)+body(txt,fg,by,44)+full(art,840,ay))
CC=[
 creel(IV,TERRA,G,f'A cavalgada dos Reis Magos {hl("mais antiga",TERRA)} da Espanha','Acontece em Alcoy, na província de Alicante.',b1(),590),
 creel(G,GOLD,IV,f'Existe desde {hl("1885",GOLD)}','Segundo o portal oficial de turismo da Espanha, é o desfile de Reis Magos mais antigo do país.',b2(),520),
 creel(SAND,TERRA,G,f'Reis em {hl("camelos",TERRA)}, guiados por tochas','Os Reis percorrem as ruas seguindo os “antorcheros”, que iluminam o caminho com tochas.',b3(),520),
 creel(G2,GOLD,IV,f'Presentes pelas {hl("varandas",GOLD)}','Os pajens entregam os presentes às crianças com escadas de madeira, até varandas e janelas.',b4(),520),
 closing(1920,TERRA,IV,SAND,'Fonte: Spain.info (Turespaña), Cavalgada dos Reis Magos<br>em Alcoy. Consulta em 15/12/2026.',logo=460,serif_sz=88,top=.17)]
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
