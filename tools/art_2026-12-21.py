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


def TL(x,y,t,fs,c,w=800,ls=1): return T(x,y,t,fs,c,'Inter',w,ls,'start')



# ===== 21/12 =====
def slB(bg,fg,acc,k,tt,txt,art,band,tsz=70,ah=470):
    top=1210-ah
    return page(1350,bg,f"""{bracket(acc)}{kick(k,acc)}
    {title(tt,fg,165,tsz,920)}{body(txt,fg,150+tsz*2+72,38,920)}
    <div class=abs style="left:0;top:{top-20}px;width:1080px;height:{ah+40}px;background:{band};clip-path:polygon(0 8%,100% 0,100% 92%,0 100%)"></div>{full(art,ah,top)}{foot(fg)}""")

def estrelas(cx,cy,Rr,r,c):
    return ''.join(star(cx+Rr*math.cos(i*math.pi/6-math.pi/2),cy+Rr*math.sin(i*math.pi/6-math.pi/2),r,c) for i in range(12))
def casinha(x,y,s,c=IV,roof=TERRA):
    return rr(x,y,s,R(-40,-40,80,60,c,3,G,4)+P('M-50 -38L0 -78L50 -38Z',roof,G,4)+R(-10,-10,20,30,G,3))
def navio_c(x,y,s):
    return rr(x,y,s,P('M-150 0H150L120 44H-120Z',TERRA,G,6)+R(-110,-46,64,46,IV,4,G,5)+R(-40,-46,64,46,GOLD,4,G,5)+R(30,-46,64,46,SAND,4,G,5)+R(60,-100,60,54,IV,4,G,5)+R(76,-84,12,14,G)+R(96,-84,12,14,G))
def guindaste(x,y,s,c):
    return rr(x,y,s,P('M-36 0V-240M36 0V-240M-36 -240H36M-36 -120H36',st=c,w=8)+P('M-30 -240H-260',st=c,w=9)+P('M-30 -240L36 -300L110 -240',st=c,w=6)+P('M-220 -240V-170',st=c,w=4)+R(-244,-170,48,34,TERRA,4,G,4))
def barraca(x,y,s,c=GOLD,dash=False):
    ex='stroke-dasharray="14 10"' if dash else ''
    if dash:
        return rr(x,y,s,P('M-90 0L0 -100L90 0Z','none',SAND,7,ex)+P('M-20 0L0 -42L20 0',st=SAND,w=5,extra=ex))
    return rr(x,y,s,P('M-90 0L0 -100L90 0Z',c,G,7)+P('M-20 0L0 -42L20 0Z',G)+P('M0 -100V-130',st=G,w=5))

def n_cover():
    g=R(0,0,1080,520,G2)+estrelas(850,150,95,17,GOLD)+star(110,70,13,GOLD)+star(520,56,10,GOLD)
    g+=P('M0 300C80 270 160 170 290 160C390 152 460 220 530 320L580 520H0Z',SAND,G,6)
    g+=''.join(casinha(x,y,s) for x,y,s in [(120,330,.62),(200,300,.58),(290,270,.62),(370,285,.52),(450,320,.6),(60,350,.5)])
    g+=R(0,400,1080,120,G)+waves(430,G2,3,30,5,0,1080)
    g+=guindaste(720,420,.95,SAND)+navio_c(900,420,1.0)
    return g
def n_82():
    g=R(0,0,1080,470,IV)+C(220,225,170,G,GOLD,7)+estrelas(220,225,112,22,GOLD)
    g+=tx(220,438,'FAMI · EMAS',30,G,900,3)
    g+=P('M420 225H500M478 197L506 225L478 253',st=TERRA,w=14)
    g+=serif(780,270,'82,7',170,G)+tx(780,328,'MILHÕES DE EUROS',32,TERRA,900,4)
    g+=R(570,370,420,70,G,35,GOLD,5)+tx(780,416,'até 100% dos custos elegíveis',26,IV,800,0)
    return g
def n_ano():
    g=R(0,0,1080,580,SAND)
    g+=serif(540,190,'1 ano',130,G)
    meses='JASONDJFMAMJ'
    for k,m in enumerate(meses):
        x=92+k*76; c=TERRA if k==0 else (G2 if k<11 else GOLD)
        g+=R(x,260,66,110,c,10,G,5)+tx(x+33,330,m,42,IV if c!=GOLD else G,900,0)
    g+=P('M92 392V425M958 392V425',st=G,w=6)+TL(92,480,'JUL 2026',34,G,900,3)+T(958,480,'JUL 2027',34,G,'Inter',900,3,'end')
    return g
def n_vagas():
    g=R(0,0,1080,470,G2)
    # CETI
    g+=rr(230,350,1.0,R(-140,-150,280,150,IV,10,G,7)+''.join(R(-110+k*60,-120,36,46,SAND,4,G,4) for k in range(4))+R(-30,-70,60,70,G,26)+R(-160,0,320,18,GOLD,6,G,5)+R(-170,-160,340,10,SAND,4,G,4))
    g+=T(230,415,'CETI · +488',32,GOLD,'Inter',900,2)
    g+=''.join(barraca(560+k*130,330,.62,[GOLD,TERRA,SAND][k%3]) for k in range(4))+''.join(barraca(625+k*130,418,.5,[SAND,GOLD,TERRA][k%3]) for k in range(3))
    g+=TL(540,452,'TEMPORÁRIAS · +4.420',30,GOLD,900,2)
    g+=serif(230,90,'488',92,IV)+serif(780,90,'4.420',92,IV)
    g+=tx(230,128,'VAGAS ADICIONAIS',24,SAND,800,3)+tx(780,128,'VAGAS COMPLEMENTARES',24,SAND,800,3)
    return g
def cama(x,y,s,c=IV):
    return rr(x,y,s,R(-60,-10,120,26,c,6,G,5)+R(-60,-46,28,40,c,6,G,5)+R(-24,-30,30,20,SAND,5,G,4)+R(-60,16,10,22,G)+R(50,16,10,22,G))
def n_menores():
    g=R(0,0,1080,470,TERRA)
    g+=C(250,225,170,G,GOLD,7)+serif(250,255,'600',110,IV)+tx(250,155,'NOVAS VAGAS',26,GOLD,900,3)+tx(250,318,'menores não',24,SAND,800,2)+tx(250,350,'acompanhados',24,SAND,800,2)
    g+=person(120,420,GOLD,.55)+cama(250,440,.55,IV)
    g+=P('M900 130H770Q700 130 700 195Q700 260 770 260H900',st=IV,w=18)+P('M870 230L905 260L870 290',st=IV,w=18)
    g+=tx(800,340,'RETORNOS',36,IV,900,5)+tx(800,384,'voluntários e forçados',28,SAND,800,1)
    return g
def n_vazias():
    g=R(0,0,1080,470,G)+waves(400,G2,2,30,6,0,1080)
    g+=barraca(170,340,1.0,SAND,True)+barraca(400,340,1.0,SAND,True)
    g+=tx(285,395,'PORTO · desmontadas',26,SAND,800,1)
    g+=rr(790,310,1.1,R(-150,-120,300,120,IV,10,G,7)+''.join(R(-120+k*66,-92,40,44,SAND,4,G,4) for k in range(4))+R(-34,-60,68,60,G,26)+R(-170,0,340,16,GOLD,6,G,5))
    g+=check(790,110,50,TERRA,IV)+tx(790,430,'LOS ROSALES · vazio',26,SAND,800,1)
    g+=serif(285,120,'15/12',70,GOLD)+tx(285,160,'INSTALAÇÕES TEMPORÁRIAS',22,SAND,800,2)
    return g
NT=[
 page(1350,IV,f"""{bracket(TERRA)}{kick('Notícia · Imigração',TERRA)}
 {title(f'Ceuta: a UE apoia com {hl("82,7 milhões",TERRA)} de euros a acolhida de migrantes',G,165,74,920)}
 {body('O que dizem as notas do Governo de 14 e 15 de dezembro.',G,480,34,900)}
 <div class=abs style="left:0;top:660px;width:1080px;height:520px;background:{G2};clip-path:polygon(0 8%,100% 0,100% 92%,0 100%)"></div>{full(n_cover(),520,660)}{foot(G)}{swipe(G,1262)}"""),
 slB(G,IV,GOLD,'O anúncio','82,7 milhões de euros','Em nota de 14/12, o Ministério de Inclusão informa o apoio da União Europeia pelo mecanismo de emergência (EMAS) do Fundo de Asilo, Migração e Integração, que cobre até 100% dos custos elegíveis.',n_82(),G2,70,470),
 sl2(2,7,SAND,G,TERRA,'Período','Um ano de apoio','Vigora desde julho de 2026, por um ano, e atende necessidades até julho de 2027. A proposta foi liderada pela Secretaria de Estado de Migrações.',n_ano(),IV,64),
 slB(G2,IV,GOLD,'Acolhida','Mais vagas de acolhida','Até 488 vagas adicionais no CETI de Ceuta e até 4.420 vagas complementares em instalações temporárias. Há recursos também para adaptar a infraestrutura e comprar camas, colchões e módulos sanitários.',n_vagas(),G,70,470),
 slB(IV,G,TERRA,'Menores e retornos','Menores e retornos','Estão previstas até 600 novas vagas para menores estrangeiros não acompanhados, sob responsabilidade da Cidade Autônoma de Ceuta. O apoio abrange ainda retornos, voluntários e forçados.',n_menores(),SAND,70,470),
 slB(SAND,G,TERRA,'Em Ceuta, em 15/12','Instalações vazias','Em 15/12, a porta-voz do Governo, Elma Saiz, informou que as três instalações humanitárias temporárias estão vazias de migrantes: duas no porto, já desmontadas, e o centro Los Rosales.',n_vazias(),G2,70,470),
 closing(1350,TERRA,IV,'#F3D79A','Fontes: Ministerio de Inclusión, nota de 14/12/2026, e Consejo de Ministros,<br>resumo de 15/12/2026 (La Moncloa). Consulta em 21/12/2026.',top=.09)]

# ---------- IMIGRAÇÃO: teletrabalho internacional ----------
def ban(x,y,r,c=TERRA,w=18): return C(x,y,r,'none',c,w)+P(f'M{x-r*.7} {y-r*.7}L{x+r*.7} {y+r*.7}',st=c,w=w)
def laptop(x,y,s,screen=G2):
    return rr(x,y,s,R(-130,-170,260,170,G,12,IV,7)+R(-112,-152,224,134,screen,6)+P('M-175 14H175L142 40H-142Z',SAND,G,6))
def wifi(x,y,s,c,w=10):
    return rr(x,y,s,P('M-70 -20A100 100 0 0 1 70 -20',st=c,w=w)+P('M-44 6A62 62 0 0 1 44 6',st=c,w=w)+P('M-20 30A26 26 0 0 1 20 30',st=c,w=w)+C(0,50,7,c))
def globo(x,y,r,fill,ln):
    return C(x,y,r,fill,ln,6)+E_(x,y,r*.42,r,'none',ln,4)+P(f'M{x-r} {y}H{x+r}M{x-r*.86} {y-r*.5}H{x+r*.86}M{x-r*.86} {y+r*.5}H{x+r*.86}M{x} {y-r}V{y+r}',st=ln,w=4)
def caneca(x,y,s):
    return rr(x,y,s,P('M-40 -50H40L32 30Q0 44 -32 30Z',IV,G,6)+P('M40 -36Q74 -36 70 -6Q66 20 36 18',st=IV,w=9)+P('M-18 -80Q-8 -96 -18 -112M10 -80Q20 -96 10 -112',st=SAND,w=6))
def tiles(x,y,s):
    g=''
    for k in range(3):
        g+=R(-100+k*70,-20,62,50,IV,6,G,3)+C(-69+k*70,-2,10,[TERRA,GOLD,G2][k])+P(f'M{-86+k*70} 24Q{-69+k*70} 6 {-52+k*70} 24Z',[TERRA,GOLD,G2][k])
    return rr(x,y,s,g)
def i_cover():
    g=R(0,0,1080,560,G2)+star(110,80,15,GOLD)+star(520,50,10,GOLD)+star(990,110,13,GOLD)
    g+=globo(250,250,150,G,GOLD)+C(300,170,11,TERRA,IV,4)
    g+=P('M300 170C420 40 600 30 740 150',st=GOLD,w=6,extra='stroke-dasharray="4 16"')
    g+=wifi(760,130,1.1,GOLD,9)
    g+=laptop(640,470,1.55)+tiles(640,340,1.5)
    g+=caneca(930,470,1.2)+R(0,480,1080,80,G)
    return g
def i_2():
    g=R(0,0,1080,580,IV)
    g+=rr(190,410,1.4,R(-90,-210,180,210,G2,8,G,7)+''.join(R(-62+(k%3)*44,-186+(k//3)*52,28,34,IV,4,G,4) for k in range(9))+R(-22,-60,44,60,G,20)+R(-120,0,240,14,GOLD,5,G,5))
    g+=tx(190,484,'EMPRESA NO EXTERIOR',25,G,900,2)
    g+=wifi(540,230,1.3,TERRA,10)+P('M330 340H760',st=TERRA,w=7,extra='stroke-dasharray="4 16"')
    g+=laptop(860,400,1.1)+person(860,150,TERRA,.9)+tx(860,470,'VOCÊ, NA ESPANHA',25,G,900,2)
    g+=R(0,500,1080,10,SAND)
    return g
def i_3():
    g=R(0,0,1080,470,SAND)
    g+=C(290,210,150,G2,G,8)+check(290,200,86,IV,G2)+tx(290,420,'SITUAÇÃO REGULAR',28,G,900,3)
    g+=C(790,210,150,TERRA,G,8)+cross(790,200,86,IV,TERRA)+tx(790,420,'SITUAÇÃO IRREGULAR',28,G,900,3)
    g+=tx(540,222,'ou',34,G,900,0)
    return g
def pizza(x,y,r,frac,c1,c2):
    a=frac*2*math.pi
    ex=x+r*math.sin(a); ey=y-r*math.cos(a)
    return C(x,y,r,c2,G,6)+P(f'M{x} {y}L{x} {y-r}A{r} {r} 0 0 1 {ex:.1f} {ey:.1f}Z',c1,G,6)
def i_4():
    g=R(0,0,1080,470,G)
    g+=rr(190,235,1.0,R(-100,-110,200,200,IV,16,GOLD,6)+R(-100,-110,200,52,TERRA,16)+P('M-52 -130V-94M52 -130V-94',st=GOLD,w=10)+tx(0,36,'3',110,G,900,0)+tx(0,76,'MESES',26,G,900,3))
    g+=tx(190,400,'vínculo com a empresa',24,SAND,800,1)
    g+=rr(540,235,1.0,R(-80,-120,160,210,G2,8,GOLD,6)+''.join(R(-56+(k%2)*60,-96+(k//2)*50,40,32,IV,4) for k in range(6))+R(-18,-4,36,94,GOLD,6))
    g+=tx(540,60,'1 ANO',44,GOLD,900,3)+tx(540,400,'de atividade da empresa',24,SAND,800,1)
    g+=pizza(890,235,100,.2,TERRA,IV)+tx(890,60,'20%',44,GOLD,900,3)+tx(890,400,'clientes na Espanha',22,SAND,800,1)
    return g
def carteira(x,y,s):
    return rr(x,y,s,R(-110,-70,220,140,TERRA,18,G,8)+R(-110,-70,220,50,G2,18)+R(40,-14,70,48,GOLD,12,G,6)+C(66,10,9,G))
def cartao(x,y,s):
    return rr(x,y,s,R(-110,-70,220,140,IV,16,G,8)+P('M-70 -20H-10M-70 14H10',st=G,w=7,extra='opacity=".4"')+R(40,-50,48,48,G2,10)+P('M64 -40V-12M50 -26H78',st=IV,w=9))
def mala(x,y,s):
    g=R(-100,-70,200,150,SAND,14,G,8)+P('M-40 -70V-96H40V-70',st=G,w=9)+P('M-50 -70V80M50 -70V80',st=G,w=5,extra='opacity=".35"')
    return rr(x,y,s,g+ban(0,5,110,TERRA,18))
def i_5():
    g=R(0,0,1080,580,G)
    g+=carteira(250,230,1.4)+tx(250,380,'MEIOS ECONÔMICOS',26,GOLD,900,3)
    g+=cartao(740,200,1.3)+tx(740,340,'SEGURO DE SAÚDE NA ESPANHA',24,GOLD,900,2)
    g+=mala(540,455,.7)+tx(540,568,'SEGURO-VIAGEM NÃO VALE',22,SAND,900,2)
    g+=star(80,70,14,GOLD)+star(1000,500,12,GOLD)
    return g
def degrau(x,y,w,h,c): return R(x,y,w,h,c,10,G,6)
def i_6():
    g=R(0,0,1080,470,SAND)
    g+=degrau(60,300,280,130,G2)+degrau(400,220,280,210,GOLD)+degrau(740,130,280,300,TERRA)
    g+=serif(200,380,'3 anos',58,IV)+tx(540,330,'OUTRA',34,G,900,3)+tx(540,372,'AUTORIZAÇÃO',24,G,900,2)+serif(880,360,'5 anos',58,IV)+tx(880,400,'longa duração',22,IV,800,1)
    g+=person(150,258,G,.7)+P('M330 240Q380 190 440 170M670 160Q720 110 780 90',st=G,w=7,extra='stroke-dasharray="4 14"')
    return g
IM=[
 page(1350,G,f"""{bracket(GOLD)}{kick('Imigração · Teletrabalho',GOLD)}
 {title(f'Já está na Espanha em situação regular? {hl("Veja a residência para teletrabalho internacional",GOLD)}',IV,165,66,920)}
 {body('O que diz a página oficial da Oficina Nacional de Emprendimiento.',IV,590,34,900)}
 <div class=abs style="left:0;top:690px;width:1080px;height:560px;background:{G2};clip-path:polygon(0 8%,100% 0,100% 92%,0 100%)"></div>{full(i_cover(),560,690)}{foot(IV)}{swipe(IV,1262)}"""),
 sl2(1,7,IV,G,TERRA,'Teletrabalho internacional','Para quem trabalha à distância','Residência para quem trabalha à distância para empresa estrangeira, a chamada nômade digital. A Unidade de Grandes Empresas (UGE) cuida desta categoria.',i_2(),SAND,60),
 slB(SAND,G,TERRA,'Teletrabalho internacional','Quem pode pedir já na Espanha','A página oficial trata de quem está em situação regular na Espanha; em situação irregular, não se pode pedir. A entrega é em registro público ou na sede eletrônica, com certificado digital.',i_3(),IV,68,470),
 slB(G2,IV,GOLD,'Teletrabalho internacional','Vínculo com a empresa','Exige relação de trabalho de ao menos 3 meses com a empresa estrangeira, que deve comprovar atividade real e contínua de ao menos 1 ano. Autônomos podem atender clientes espanhóis em até 20% da atividade.',i_4(),G,70,470),
 sl2(4,7,TERRA,IV,SAND,'Teletrabalho internacional','Meios e seguro','Comprove meios econômicos para o titular e a família e tenha seguro de saúde de seguradora autorizada na Espanha. Seguro-viagem não vale.',i_5(),G,66),
 slB(IV,G,TERRA,'Teletrabalho internacional','Validade e depois','Vale por 3 anos, ou menos se o contrato for menor. Depois, pode-se pedir outra autorização da Lei Orgânica 4/2000, se cumpridos os requisitos. A longa duração exige, em geral, 5 anos de residência legal.',i_6(),SAND,70,470),
 closing(1350,SAND,G,TERRA,'Fontes: Oficina Nacional de Emprendimiento e UGE,<br>Ministerio de Inclusión. Consulta em 21/12/2026.',top=.09)]

# ---------- REEL: Lotería de Navidad ----------
def jr3(bg,acc,fg,tt,txt,art,by=470,ay=860):
    return reel(bg,acc,fg,title(tt,fg,240,80,900)+body(txt,fg,by,44)+full(art,800,ay))
def teatro():
    g=R(0,0,1080,800,G2)+star(120,80,16,GOLD)+star(960,140,12,GOLD)
    g+=P('M190 330L540 150L890 330Z',IV,G,8)+C(540,262,40,GOLD,G,6)+P('M540 262V236M540 262L560 272',st=G,w=6)
    g+=R(190,330,700,40,SAND,6,G,6)+''.join(R(215+k*115,370,56,280,IV,8,G,6)+R(208+k*115,370,70,16,SAND,4,G,4) for k in range(6))
    g+=R(170,650,740,30,SAND,6,G,6)+R(140,680,800,30,SAND,6,G,6)+R(110,710,860,30,SAND,6,G,6)
    g+=R(470,470,140,180,G,70)+tx(540,55,'22 DE DEZEMBRO · 8h30',34,GOLD,900,4)
    return g
def bombo(x,y,s,c,lab):
    g=C(0,0,150,c,G,9)+''.join(P(f'M{-130*math.cos(a):.0f} {-130*math.sin(a):.0f}L{130*math.cos(a):.0f} {130*math.sin(a):.0f}',st=G,w=4,extra='opacity=".5"') for a in [i*math.pi/6 for i in range(6)])+C(0,0,70,'none',G,4)+P('M-180 0H-150M150 0H210',st=G,w=12)+C(210,0,14,GOLD,G,5)+P('M-100 130L-150 220M100 130L150 220',st=G,w=14)
    return rr(x,y,s,g)
def bola(x,y,r,c,t):
    return C(x,y,r,c,G,5)+tx(x,y+r*.3,t,r*.8,G,900,0)
def t2():
    g=R(0,0,1080,800,IV)+bombo(270,330,1.0,GOLD,'')+bombo(810,330,1.0,TERRA,'')
    g+=tx(270,625,'100.000 NÚMEROS',28,G,900,2)+tx(810,625,'PRÊMIOS',28,G,900,3)
    g+=bola(540,200,36,SAND,'5')+bola(500,290,28,SAND,'0')+bola(590,300,30,GOLD,'7')
    g+=person(300,730,G2,.6)+person(540,730,TERRA,.6)+person(780,730,G,.6)
    g+=note_(380,710,G,1.0)+note_(630,700,G,1.0)+note_(880,710,G,1.0)
    return g
def t3():
    g=R(0,0,1080,800,TERRA)+star(100,100,18,SAND)+star(980,90,14,SAND)+star(120,690,12,SAND)
    g+=rr(540,380,1.0,R(-390,-190,780,380,IV,18,G,9)+R(-390,-190,780,64,G,18)+tx(0,-146,'DÉCIMO · 20 €',34,GOLD,900,6)+serif(0,60,'400.000 €',130,G)+tx(0,120,'POR DÉCIMO PREMIADO COM O GORDO',26,TERRA,900,2)+''.join(C(-390,k*60-150,14,TERRA) for k in range(6))+''.join(C(390,k*60-150,14,TERRA) for k in range(6)),-4)
    g+=C(880,650,86,GOLD,G,7)+serif(880,668,'1º',66,G)
    g+=tx(540,730,'4.000.000 € POR SÉRIE',34,SAND,900,4)
    return g
def t4():
    g=R(0,0,1080,800,SAND)
    g+=R(90,120,900,100,IV,18,G,7)+R(90,120,900*2870/4100,100,GOLD,18,G,7)
    g+=tx(540,92,'EMISSÃO: 4.100 MILHÕES DE EUROS',30,G,900,2)
    g+=serif(90+900*2870/4100/2,192,'2.870',58,G)+tx(90+900*2870/4100/2,250,'MILHÕES EM PRÊMIOS',24,G,900,2)
    g+=P('M150 480H930',st=G,w=9)
    g+=C(150,480,40,TERRA,G,7)+C(930,480,40,G2,G,7)
    g+=serif(150,420,'22 dez',54,G)+tx(150,570,'pagamentos começam',24,G,800,1)+tx(150,602,'à tarde',24,G,800,1)
    g+=serif(930,420,'22 mar',54,G)+T(930,570,'prazo final',24,G,'Inter',800,1)+tx(930,602,'de 2027',24,G,800,1)
    g+=rr(540,480,1,R(-130,-30,260,60,G,30)+tx(0,8,'3 MESES',24,IV,900,2))
    return rr(0,50,1,g)
CC=[
 jr3(G,GOLD,IV,f'Sorteio de Natal, no {hl("Teatro Real",GOLD)}','O Sorteio Extraordinário de Natal será em 22 de dezembro, em Madri. Começa às 8h30 e dura cerca de quatro horas, segundo a Loterías y Apuestas del Estado.',teatro(),600,880),
 jr3(IV,TERRA,G,f'Dois bombos e {hl("muitas vozes",TERRA)}','Um bombo guarda os 100.000 números; o outro, os prêmios. Meninos e meninas de San Ildefonso tiram as bolas e cantam números e prêmios.',t2(),560),
 jr3(TERRA,SAND,IV,f'O {hl("Gordo",SAND)}: 4 milhões por série','É o nome popular do primeiro prêmio: 4.000.000 € por série, ou 400.000 € por décimo de 20 €.',t3(),560),
 jr3(SAND,TERRA,G,f'Prêmios e {hl("prazo",TERRA)} para cobrar','São 2.870 milhões de euros em prêmios, numa emissão de 4.100 milhões. Os pagamentos começam na tarde de 22/12 e vão até 22 de março de 2027.',t4(),560),
 closing(1920,G,IV,GOLD,'Fonte: Loterías y Apuestas del Estado, Dossier de Prensa<br>Sorteo Extraordinario de Navidad 2026. Consulta em 21/12/2026.',logo=460,serif_sz=88,top=.17)]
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
