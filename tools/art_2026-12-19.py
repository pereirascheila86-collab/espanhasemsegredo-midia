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


# ===== 18/12 =====

def predio(x,y,s,c,flag=True):
    g=R(-110,-260,220,260,c,8,G,8)+''.join(R(-80+(k%3)*58,-230+(k//3)*66,36,40,IV,6,G,5) for k in range(9))+R(-30,-70,60,70,G,30)+R(-130,0,260,20,GOLD,6,G,6)
    if flag: g+=P('M0 -260V-330',st=G,w=7)+P('M0 -330L62 -312L0 -292Z',TERRA,G,5)
    return rr(x,y,s,g)
# ===== 19/12 =====
def sl2(i,n,bg,fg,acc,k,tt,txt,art,band,tsz=66,h=580):
    dots=''.join(R(80+j*58,1196,46 if j==i else 30,10,acc if j==i else fg,5) for j in range(n))
    return page(1350,bg,f"""{bracket(acc)}{kick(k,acc)}
    <div class=abs style="left:0;top:160px;width:1080px;height:610px;background:{band};clip-path:polygon(0 0,100% 9%,100% 100%,0 91%)"></div>{full(art,580,148)}
    {title(tt,fg,812,tsz,920)}{rule(tsz>60 and 990 or 960,acc)}{body(txt,fg,1020,35,920)}{foot(fg)}""")

def folder(x,y,s,c,rot=0,lab=''):
    return rr(x,y,s,P('M-90 -60H-30L-10 -80H90V70H-90Z',c,G,7)+R(-90,-44,180,114,IV,8,G,7)+P('M-60 -10H60M-60 16H60M-60 42H20',st=G,w=7,extra='opacity=".4"')+(tx(0,-18,lab,22,G,900,2) if lab else ''),rot)
def stampc(x,y,s,t,c,rot=-12):
    return rr(x,y,s,C(0,0,120,'none',c,9)+C(0,0,102,'none',c,3)+tx(0,10,t,26,c,900,1),rot)
def hourglass(x,y,s,c,rot=0):
    return rr(x,y,s,P('M-70 -110H70M-70 110H70',st=G,w=14)+P('M-56 -110C-56 -20 -8 -10 -8 0C-8 10 -56 20 -56 110H56C56 20 8 10 8 0C8 -10 56 -20 56 -110Z',IV,G,8)+P('M-40 90C-30 60 30 60 40 90Z',c)+P('M0 -6V60',st=c,w=6),rot)
def balance(x,y,s,c,rot=0):
    return rr(x,y,s,P('M0 -130V110M-60 120H60',st=IV,w=14)+P('M-150 -70H150',st=IV,w=14)+P('M-150 -70L-190 20M-150 -70L-110 20M150 -70L110 20M150 -70L190 20',st=IV,w=6)+P('M-190 20Q-150 76 -110 20Z',c,IV,6)+P('M110 20Q150 76 190 20Z',c,IV,6)+C(0,-134,16,GOLD,IV,5),rot)
def calendar(x,y,s,c,label,rot=0):
    return rr(x,y,s,R(-110,-100,220,200,IV,18,G,8)+R(-110,-100,220,56,c,18)+P('M-60 -120V-84M60 -120V-84',st=G,w=12)+tx(0,40,label,84,G,900,0))
def arrowr(x,y,c,w=140):
    return P(f'M{x} {y}H{x+w}M{x+w-26} {y-24}L{x+w} {y}L{x+w-26} {y+24}',st=c,w=11)

# ---------- NOTÍCIA: regularização extraordinária ----------
def n_cover():
    g=R(0,0,1080,520,TERRA,0)+C(150,90,60,GOLD,None)+star(940,100,26,SAND)+star(620,60,14,SAND)
    g+=''.join(folder(120+k*125,360-(k%3)*34,1.0,[GOLD,SAND,IV][k%3],(k-3)*5) for k in range(7))
    g+=stampc(900,250,.9,'OFICIAL',IV,-14)
    return g
def n_pile():
    g=R(0,0,1080,580,G2,0)
    for k in range(5):
        g+=folder(180+k*165,430-(k%2)*30,1.15,[GOLD,SAND,TERRA,IV,GOLD][k],(k-2)*6)
    g+=''.join(folder(250+k*150,300-(k%2)*34,1.0,[SAND,IV,GOLD,TERRA][k],(k-2)*5) for k in range(4))
    g+=stampc(540,150,1.1,'1.174.978',IV,-8)
    return g
def n_year():
    g=R(0,0,1080,580,SAND,0)+calendar(260,260,1.9,TERRA,'1',-4)+tx(260,500,'1 ANO',36,G,900,4)
    g+=arrowr(450,260,G,170)
    g+=rr(820,260,1.6,R(-110,-80,220,160,G,18,GOLD,8)+R(-110,-80,220,40,GOLD,18)+tx(0,16,'AUTORIZAÇÃO',24,IV,900,2)+tx(0,52,'ORDINÁRIA',24,IV,900,2)+C(80,-20,0,IV))
    g+=tx(820,500,'DEPOIS',36,G,900,4)
    return g
def n_wait():
    g=R(0,0,1080,580,IV,0)+hourglass(300,290,1.8,TERRA)
    g+=''.join(folder(640+(k%2)*170,150+k//2*180,.78,[GOLD,SAND,TERRA,G2][k],(k%2)*8-4) for k in range(4))
    g+=P('M520 290H580',st=G,w=0)+tx(760,540,'EXPEDIENTE',32,G,900,4)
    return g
def n_law():
    g=R(0,0,1080,580,G,0)+balance(540,290,1.9,GOLD)+star(150,110,22,GOLD)+star(940,150,18,GOLD)+star(210,470,14,SAND)
    g+=R(780,360,200,160,SAND,10,GOLD,7)+tx(880,450,'STS',56,G,900,2)+P('M800 490H960',st=G,w=7)
    return g
NT=[
 page(1350,TERRA,f"""{bracket(SAND)}{kick('Notícia · Imigração',SAND)}
 {title(f'Regularização extraordinária: {hl("o que se sabe",SAND)} em dezembro',IV,165,84,920)}
 {body('Dados oficiais e o que ainda precisa de confirmação.',IV,520,34,900)}
 <div class=abs style="left:0;top:660px;width:1080px;height:520px;background:{SAND};clip-path:polygon(0 10%,100% 0,100% 90%,0 100%)"></div>{full(n_cover(),520,660)}{foot(IV)}{swipe(IV,1262)}"""),
 sl2(1,6,G,IV,GOLD,'O que se sabe','1.174.978 solicitações','O prazo de apresentação terminou com 1.174.978 solicitações recebidas, segundo o Ministerio de Inclusión.',n_pile(),G2),
 sl2(2,6,SAND,G,TERRA,'Como funciona','Um ano de trabalho','A EFE informa que a regularização dá uma autorização de trabalho de um ano. Depois, é preciso pedir uma autorização ordinária.',n_year(),SAND),
 sl2(3,6,IV,G,TERRA,'Andamento','Pedidos em tramitação','Os balanços divulgados variam. Quem pediu deve consultar o próprio expediente pelos canais oficiais.',n_wait(),SAND),
 sl2(4,6,G2,IV,GOLD,'Na Justiça','O Supremo ainda decide','Segundo a EFE (18/12), o Tribunal Supremo recusou suspender a medida cautelarmente e ainda deve decidir o mérito.',n_law(),G),
 closing(1350,G,IV,GOLD,'Fontes: Ministerio de Inclusión (nota de 2/7/2026) e EFE/Infobae (18/12/2026).<br>Consulta em 19/12/2026.',top=.09)]

# ---------- IMIGRAÇÃO: Hoja 2, atividades formativas ----------
def bubble(x,y,s,t,c,fg=G,rot=0,fs=64):
    return rr(x,y,s,P('M-110 -70H110Q130 -70 130 -50V40Q130 60 110 60H-30L-80 110V60H-110Q-130 60 -130 40V-50Q-130 -70 -110 -70Z',c,G,8)+tx(0,20,t,fs,fg,900,1),rot)
def i_cover():
    g=R(0,0,1080,560,G2,0)+star(980,90,22,GOLD)+star(110,480,16,GOLD)
    g+=bubble(300,210,2.0,'¡Hola!',IV,G,-6,56)+bubble(740,170,1.5,'Olá',GOLD,G,7,52)+bubble(780,400,1.2,'Ciao?',SAND,TERRA,-4,48)
    g+=rr(260,440,1,R(-130,-50,260,100,TERRA,12,G,7)+R(-130,-50,40,100,G,12)+tx(20,12,'ESPAÑOL',44,IV,900,5))
    g+=rr(900,470,1,P('M-80 30L70 -90L96 -64L-54 56Z',GOLD,G,7)+P('M-80 30L-96 80L-54 56Z',IV,G,7)+P('M70 -90L90 -108L114 -84L96 -64Z',TERRA,G,7))
    return g
def i_tipos():
    g=R(0,0,1080,580,SAND,0)
    items=[('ESPAÑOL','cursos de língua',TERRA),('AUXILIAR','de conversação',G2),('SAÚDE','formação sanitária',GOLD),('FP','certificados',G)]
    for k,(a,b,c) in enumerate(items):
        x=60+(k%2)*500; y=40+(k//2)*270
        g+=R(x,y,460,240,c,26,G,0)+tx(x+230,y+120,a,52,IV if c!=GOLD else G,900,3)+tx(x+230,y+170,b,28,IV if c!=GOLD else G,800,1)
    return g
def i_req():
    g=R(0,0,1080,580,IV,0)
    g+=rr(260,300,1.7,R(-100,-80,200,150,GOLD,22,G,8)+P('M-100 -30H100',st=G,w=8)+C(55,20,22,IV,G,6)+tx(-40,-44,'100%',34,G,900,1))
    g+=tx(260,520,'IPREM mensal',30,G,900,2)
    g+=rr(540,300,1.6,P('M0 -120L90 -86V10C90 60 50 96 0 120C-50 96 -90 60 -90 10V-86Z',G2,G,8)+P('M-8 -46V60M-42 8H28',st=IV,w=18))
    g+=tx(540,520,'seguro de saúde',30,G,900,2)
    g+=rr(830,300,1.6,R(-80,-110,160,200,IV,14,G,8)+check(0,-20,38,TERRA,IV)+P('M-50 50H50M-50 74H20',st=G,w=7,extra='opacity=".4"'))
    g+=tx(830,520,'matrícula',30,G,900,2)
    return g
def i_docs():
    g=R(0,0,1080,580,G,0)
    g+=rr(270,290,1.6,R(-90,-125,180,250,TERRA,14,GOLD,8)+C(0,-20,44,'none',GOLD,6)+P('M-44 -20H44M0 -64C-24 -40 -24 0 0 24C24 0 24 -40 0 -64',st=GOLD,w=5)+tx(0,82,'PASSAPORTE',19,GOLD,900,1))
    g+=rr(660,260,1.6,R(-100,-70,200,140,IV,12,G,7)+P('M-70 -30H70M-70 0H70M-70 30H20',st=G,w=7,extra='opacity=".4"')+C(66,42,26,TERRA,G,5)+P('M54 42L64 52L80 34',st=IV,w=6),-5)
    g+=tx(660,420,'tradução juramentada',28,IV,900,1)
    g+=rr(840,170,1,P('M0 -50L14 -16L50 -12L22 12L30 48L0 30L-30 48L-22 12L-50 -12L-14 -16Z',GOLD,G,5))+tx(270,548,'validade mínima: 1 ano',28,GOLD,900,1)
    g+=tx(780,520,'apostila ou legalização',28,SAND,800,1)
    return g
def i_onde():
    g=R(0,0,1080,580,TERRA,0)
    g+=rr(270,330,1.3,predio(0,60,1.0,SAND,False))+tx(270,490,'CONSULADO',34,IV,900,3)+tx(270,530,'de fora da Espanha',28,IV,900,1)
    g+=rr(540,230,1,P('M0 -40V40M-34 0H34',st=IV,w=0))+arrowr(430,250,IV,120)
    g+=rr(800,290,1.5,R(-130,-100,260,200,IV,18,G,8)+R(-130,-100,260,50,G,18)+tx(0,-64,'MERCURIO',32,IV,900,5)+tx(0,16,'EX-00',68,TERRA,900,3)+P('M-90 56H90M-90 80H20',st=G,w=7,extra='opacity=".35"'))+tx(800,490,'de dentro da Espanha',28,IV,900,1)
    return g
def i_dur():
    g=R(0,0,1080,580,IV,0)
    g+=P('M90 300H990',st=G,w=8)
    g+=''.join(P(f'M{110+k*54} 285V315',st=G,w=5) for k in range(17))
    g+=R(110,190,640,76,TERRA,18,G,7)+tx(430,242,'FORMAÇÃO · ATÉ 12 MESES',32,IV,900,2)
    g+=R(750,190,140,76,GOLD,18,G,7)+tx(820,232,'+15',34,G,900,1)+tx(820,258,'dias',22,G,800,1)
    g+=R(110,340,640,64,G2,18,G,7)+tx(430,382,'UMA PRORROGAÇÃO · ATÉ 12 MESES',28,IV,900,2)
    g+=tx(540,490,'A ficha prevê resposta em 1 mês (fora) ou 2 meses (dentro)',30,G,900,0)
    return g
IM=[
 page(1350,G,f"""{bracket(GOLD)}{kick('Imigração · Hoja 2',GOLD)}
 {title(f'Curso de espanhol ou formação na Espanha? {hl("Veja a estância por atividades formativas",GOLD)}',IV,165,70,920)}
 {body('O que diz a ficha oficial do Ministerio de Inclusión.',IV,590,34,900)}
 <div class=abs style="left:0;top:700px;width:1080px;height:560px;background:{G2};clip-path:polygon(0 8%,100% 0,100% 92%,0 100%)"></div>{full(i_cover(),560,700)}{foot(GOLD)}{swipe(GOLD,1262)}"""),
 sl2(1,7,IV,G,TERRA,'Atividades formativas','Que formações cobre','Cursos de espanhol ou de línguas cooficiais, auxiliar de conversação em centros educativos, preparação para formação sanitária e certificados profissionais.',i_tipos(),SAND,64),
 sl2(2,7,SAND,G,TERRA,'Atividades formativas','Requisitos da ficha','Meios de sustento de 100% do IPREM mensal, salvo alojamento pago, seguro de saúde e admissão na formação com a matrícula paga.',i_req(),IV,64),
 sl2(3,7,G,IV,GOLD,'Atividades formativas','Documentos','Passaporte com ao menos um ano de validade, comprovantes, tradução juramentada, apostila ou legalização e comprovante da taxa.',i_docs(),G2,64),
 sl2(4,7,TERRA,IV,SAND,'Atividades formativas','Onde pedir','De fora, no consulado, presencialmente. De dentro, pelo EX-00, na Oficina de Extranjería ou na sede Mercurio, com ao menos dois meses de antecedência.',i_onde(),G,64),
 sl2(5,7,IV,G,TERRA,'Atividades formativas','Duração e prazos','Dura o tempo da formação, até um ano, com uma prorrogação. Se a estada passar de seis meses, a TIE é pedida em até um mês.',i_dur(),SAND,64),
 closing(1350,SAND,G,TERRA,'Fonte: Ministerio de Inclusión, Hoja 2 (atualizada em setembro de 2025).<br>Consulta em 19/12/2026.',top=.09)]

# ---------- REEL: A Jota ----------
def castanet(x,y,s,rot=0,c=TERRA):
    return rr(x,y,s,P('M-70 -10C-70 -90 70 -90 70 -10C70 50 30 90 0 90C-30 90 -70 50 -70 -10Z',c,G,8)+C(0,-40,12,GOLD)+P('M0 -28V10',st=G,w=6)+P('M-34 20Q0 52 34 20',st=GOLD,w=7),rot)
def dancer(x,y,s,c,skirt,flip=1):
    g=C(0,-150,28,c)+P('M-34 -112C-34 -128 34 -128 34 -112L22 -20H-22Z',c)+P('M-22 -20C-70 40 -90 90 -96 120H96C90 90 70 40 22 -20Z',skirt,G,6)
    g+=P('M-30 -100C-70 -130 -86 -150 -90 -176M30 -100C70 -90 100 -110 110 -150',st=c,w=12)+P('M-26 120L-34 170M26 120L34 170',st=c,w=12)
    return rr(x,y,s,g)
def j1():
    g=R(0,0,1080,800,G2,0)+sun_(880,170,60)+star(150,100,18,GOLD)+star(420,60,12,GOLD)
    g+=P('M0 560Q270 500 540 540T1080 520V800H0Z',G)+R(0,640,1080,160,SAND)
    g+=dancer(330,540,2.0,IV,TERRA)+dancer(740,540,2.0,GOLD,IV)
    g+=castanet(540,230,.9,-12,TERRA)+castanet(560,300,.6,16,GOLD)
    return g
def iberia(c,st):
    return P('M150 60L330 40L520 64L700 40L840 70L930 130L880 200L900 270L840 330L760 380L680 470L560 520L420 480L320 440L230 400L170 330L130 250L110 180Z',c,st,7)
def j2():
    g=R(0,0,1080,800,TERRA,0)+star(980,90,22,SAND)
    g+=rr(540,380,1.0,iberia(IV,G))
    g=g.replace('translate(540 380) rotate(0) scale(1.0)','translate(10 40) rotate(0) scale(1.0)')
    for (x,y,r,c) in [(320,230,30,G),(480,140,30,GOLD),(560,330,30,GOLD),(700,250,30,GOLD),(300,420,30,GOLD),(780,130,22,GOLD),(440,440,22,GOLD)]:
        g+=C(x,y+60,r*0.6,c)
    g+=C(560,250,52,G,GOLD,8)+star(560,250,28,GOLD)+tx(560,420,'ARAGÃO',34,G,900,5)
    g+=P('M560 304V350',st=GOLD,w=8)
    return g
def j3():
    g=R(0,0,1080,800,G,0)+star(960,90,16,GOLD)+star(120,640,14,GOLD)
    g+=C(540,400,300,G2,GOLD,8)+P('M540 100C400 250 400 550 540 700M540 100C680 250 680 550 540 700M240 400H840M270 270H810M270 530H810',st=GOLD,w=4,extra='opacity=".5"')
    g+=P('M250 330Q540 70 830 300',st=SAND,w=7,extra='stroke-dasharray="4 20"')
    g+=C(250,330,22,TERRA,IV,7)+C(830,300,22,GOLD,IV,7)+tx(250,400,'ESPANHA',28,IV,900,3)+tx(830,370,'XIAMEN',28,IV,900,3)
    g+=rr(540,690,1.0,R(-190,-34,380,68,TERRA,16,GOLD,6)+tx(0,14,'2 DE DEZEMBRO',30,IV,900,2))
    return g
def j4():
    g=R(0,0,1080,800,SAND,0)
    g+=P('M80 350H1000M80 390H1000M80 430H1000M80 470H1000M80 510H1000',st=G,w=5,extra='opacity=".55"')
    g+=serif(250,500,'3',250,TERRA)+serif(250,640,'4',250,TERRA)+P('M130 560H370',st=TERRA,w=14)
    for k,(x,y) in enumerate([(470,470),(590,430),(710,390),(830,430),(950,470)]): g+=note_(x,y+90,G,2.2)
    g+=castanet(250,170,.9,-14,TERRA)+castanet(820,170,.9,14,GOLD)+P('M470 190Q540 120 610 190',st=G,w=0)
    g+=rr(540,190,1.2,P('M-120 40C-120 -40 -30 -60 0 -20C30 -60 120 -40 120 40C120 90 40 110 0 70C-40 110 -120 90 -120 40Z',GOLD,G,7)+C(0,0,22,G)+P('M0 -22V-120',st=G,w=12))
    return g
def jr(bg,acc,fg,tt,txt,art,by=470,ay=860):
    return reel(bg,acc,fg,title(tt,fg,240,82,900)+body(txt,fg,by,46)+full(art,800,ay))
CC=[
 jr(G,GOLD,IV,f'A {hl("jota",GOLD)} virou Patrimônio da Humanidade','Tradição de música, canto e dança da Espanha, reconhecida pela UNESCO em 2026.',j1(),640,880),
 jr(IV,TERRA,G,f'Uma candidatura que {hl("nasceu em Aragão",TERRA)}','Segundo a imprensa, a maioria das comunidades autônomas participou. O trabalho durou mais de oito anos.',j2(),520),
 jr(TERRA,SAND,IV,f'Decidido em {hl("Xiamen",SAND)}, na China','Em 2 de dezembro de 2026, na 21ª sessão do Comitê Intergovernamental da UNESCO.',j3(),500),
 jr(SAND,TERRA,G,f'Compasso {hl("ternário",TERRA)} e coplas','A jota combina compasso ternário com coplas, refrões e mudanças de andamento. Há muitas variantes pela Espanha.',j4(),500),
 closing(1920,G,IV,GOLD,'Fontes: UNESCO e Ministerio de Asuntos Exteriores (lista do Patrimônio Imaterial);<br>Euronews (2/12/2026). Consulta em 19/12/2026.',logo=460,serif_sz=88,top=.17)]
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
