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
def idcard(x,y,s,c,rot=0):
    return rr(x,y,s,R(-110,-70,220,140,IV,14,G,6)+R(-110,-70,220,30,c,14)+person(-58,18,c,.5)+P('M-8 -8H88M-8 20H88M-8 46H56',st=G,w=7,extra='opacity=".4"'),rot)
def sl(bg,fg,acc,k,tt,txt,art,band):
    return page(1350,bg,f"""{bracket(acc)}{kick(k,acc)}
    <div class=abs style="left:0;top:160px;width:1080px;height:610px;background:{band};clip-path:polygon(0 8%,100% 0,100% 92%,0 100%)"></div>{full(art,580,148)}
    {title(tt,fg,812,66,920)}{rule(986,acc)}{body(txt,fg,1020,38,920)}{foot(fg)}""")

# ---------- NOTÍCIA: 8,2 milhões de residentes ----------
def ncover():
    g=''
    cols=[TERRA,G2,GOLD,G]
    k=0
    for r in range(2):
        for c in range(4):
            g+=idcard(150+c*260,130+r*190,1.0,cols[(r+c)%4],[-4,3,-2,5][(r*4+c)%4])
    return g
def n_total():
    g=P('M80 510H1000',st=G,w=8)
    g+=R(180,260,250,250,SAND,14,G,7)+R(560,190,250,320,GOLD,14,G,7)
    g+=serif(305,400,'set/2025',40,G)+serif(685,300,'set/2026',40,G)
    g+=tx(685,400,'8,2 mi',50,G,900,0)
    g+=rr(900,170,1,C(0,0,92,TERRA,IV,9)+P('M0 -6V-62M-30 -34L0 -64L30 -34',st=IV,w=13))+serif(900,60,'+10,6%',50,IV)
    return g
def n_regimes():
    g=R(60,120,960,150,G2,24,IV,6)+R(60,330,960,150,TERRA,24,IV,6)
    g+=tx(100,175,'ESTRANGEIRO (EXTRACOMUNITÁRIO)',28,SAND,900,3,)  .replace('text-anchor="middle"','text-anchor="start"')
    g+=serif(100,245,'4.171.587',72,IV).replace('text-anchor="middle"','text-anchor="start"')+serif(990,245,'+22,3%',64,GOLD).replace('text-anchor="middle"','text-anchor="end"')
    g+=tx(100,385,'COMUNITÁRIO / ACORDO DE RETIRADA',28,SAND,900,3).replace('text-anchor="middle"','text-anchor="start"')
    g+=serif(100,455,'4.031.623',72,IV).replace('text-anchor="middle"','text-anchor="start"')+serif(990,455,'+0,7%',64,GOLD).replace('text-anchor="middle"','text-anchor="end"')
    return g
def n_donut():
    circ=2*math.pi*150
    g=f'<circle cx="320" cy="290" r="150" fill="none" stroke="{TERRA}" stroke-width="72"/>'
    g+=f'<circle cx="320" cy="290" r="150" fill="none" stroke="{GOLD}" stroke-width="72" stroke-dasharray="{circ*.4:.1f} {circ:.1f}" transform="rotate(-90 320 290)"/>'
    g+=serif(320,310,'40%',78,G)
    g+=R(600,150,40,40,GOLD,8,G,5)+tx(660,182,'LONGA DURAÇÃO',28,G,900,1).replace('text-anchor="middle"','text-anchor="start"')
    g+=R(600,260,40,40,TERRA,8,G,5)+tx(660,292,'TEMPORÁRIA,',28,G,900,1).replace('text-anchor="middle"','text-anchor="start"')+tx(660,328,'PROTEÇÃO OU',28,G,900,1).replace('text-anchor="middle"','text-anchor="start"')+tx(660,364,'APATRIDIA',28,G,900,1).replace('text-anchor="middle"','text-anchor="start"')
    g+=tx(660,424,'(60%)',44,TERRA,900,0).replace('text-anchor="middle"','text-anchor="start"')
    return g
def n_nac():
    g=P('M60 520H1020',st=IV,w=8)
    for i,(c,l,h,col) in enumerate([('MA','marroquina',300,TERRA),('CO','colombiana',250,GOLD),('UA','ucraniana',210,SAND),('CN','chinesa',170,IV),('VE','venezuelana',130,GOLD)]):
        x=70+i*190
        g+=R(x,520-h,160,h,col,14,G,6)+serif(x+80,520-h+84,c,64,G)+tx(x+80,556,l,25,IV,800,1)
    g+=C(900,120,78,TERRA,IV,8)+serif(900,142,'54%',54,IV)
    return g
def n_est():
    g=rr(270,190,1,P('M0 -90L150 -30L0 30L-150 -30Z',IV,G,8)+P('M-96 0V70C-96 110 96 110 96 70V0L0 38Z',SAND,G,8)+P('M140 -22V84',st=GOLD,w=8)+C(140,94,15,GOLD,IV,5))
    g+=R(520,330,120,180,SAND,10,G,6)+R(700,150,120,360,GOLD,10,G,6)
    g+=tx(580,310,'38.654',32,IV,900,0)+tx(760,130,'64.413',32,IV,900,0)+tx(580,545,'2025',26,IV,800,2)+tx(760,545,'2026',26,IV,800,2)
    g+=C(920,330,70,TERRA,IV,8)+serif(920,352,'+40%',46,IV)
    return g
NT=[
 page(1350,IV,f"""{bracket(TERRA)}{kick('Notícia · Imigração',TERRA)}
 {at(80,150,f'<div class=serif style="font-size:300px;line-height:1;font-weight:700;color:{G}">8,2</div>')}
 {at(560,225,f'<div class=serif style="font-size:92px;line-height:1.02;font-weight:700;color:{TERRA};font-style:italic">milhões</div>',420)}
 {title('de estrangeiros têm residência em vigor na Espanha',G,480,66,920)}
 {body('Dados do Ministerio de Inclusión, publicados em 15/12/2026.',INK,700,32,860)}
 <div class=abs style="left:0;top:810px;width:1080px;height:430px;background:{SAND};clip-path:polygon(0 12%,100% 0,100% 88%,0 100%)"></div>{full(ncover(),430,790)}{foot(G)}{swipe(TERRA,1262)}"""),
 sl(G,IV,GOLD,'O total','8.203.210 com residência','Em 30 de setembro de 2026, 8.203.210 pessoas tinham documentação de residência em vigor. Alta de 10,6% sobre setembro de 2025.',n_total(),G2),
 sl(SAND,G,TERRA,'Dois regimes','Estrangeiros e comunitários','O regime de estrangeiro soma 759.678 pessoas a mais em um ano. Em cinco anos, o crescimento acumulado é de 75,9%.',n_regimes(),SAND.replace('E9DFC9','E9DFC9')),
 sl(IV,G,TERRA,'Tipo de residência','40% têm longa duração','No regime de estrangeiro, 40% têm residência de longa duração. Os outros 60% têm autorização temporária, proteção internacional ou apatridia.',n_donut(),SAND),
 sl(G2,IV,GOLD,'Nacionalidades','Quem mais cresce','No regime de estrangeiro, as maiores: marroquina, colombiana, ucraniana, chinesa e venezuelana (54%). No comunitário: romena, italiana, britânica.',n_nac(),G),
 sl(TERRA,IV,SAND,'Estudantes','Estância por estudos','Em um ano, subiu 40% (22.535 pessoas). No ensino superior, de 38.654 para 64.413. Frente ao trimestre anterior, houve queda de 16,9%.',n_est(),G),
 closing(1350,G,IV,GOLD,'Fonte: Ministerio de Inclusión, Seguridad Social y Migraciones<br>(Observatorio Permanente de la Inmigración, 15/12/2026). Consulta em 18/12/2026.',top=.09)]

# ---------- IMIGRAÇÃO: Hoja 21, residência para práticas ----------
def isl(i,bg,fg,acc,tt,txt,art,panel,kk='Práticas · Hoja 21'):
    dots=''.join(R(80+k*66,1190,52 if k==i else 34,10,acc if k==i else fg,5) for k in range(5))
    return page(1350,bg,f"""{bracket(acc)}{kick(kk,acc)}
    <div class=abs style="left:80px;top:170px;width:920px;height:470px;border-radius:36px;background:{panel}"></div>{svg('0 0 920 470',art,920,470,'left:80px;top:170px')}
    {title(tt,fg,680,62,920)}{rule(776,acc)}{body(txt,fg,806,38,920)}{full(dots,1250,0)}{foot(fg)}""")
def predio(x,y,s,c,flag=True):
    g=R(-110,-260,220,260,c,8,G,8)+''.join(R(-80+(k%3)*58,-230+(k//3)*66,36,40,IV,6,G,5) for k in range(9))+R(-30,-70,60,70,G,30)+R(-130,0,260,20,GOLD,6,G,6)
    if flag: g+=P('M0 -260V-330',st=G,w=7)+P('M0 -330L62 -312L0 -292Z',TERRA,G,5)
    return rr(x,y,s,g)
def a_ent():
    g=predio(210,420,1.0,G2)+rr(700,330,1.15,person(0,0,TERRA,1.2)+P('M-50 -120L0 -150L50 -120L0 -92Z',G,G,5)+P('M-30 -108V-80C-30 -66 30 -66 30 -80V-108',G,G,5)+P('M54 -120V-70',st=G,w=5)+C(54,-64,7,GOLD))
    g+=rr(460,230,1,R(-95,-62,190,124,IV,14,G,8)+tx(0,-8,'CONVÊNIO',30,G,900,2)+P('M-60 20H60M-60 42H20',st=G,w=7,extra='opacity=".45"')+C(60,34,18,GOLD,G,4),-6)
    g+=P('M330 250H370M545 255H600',st=G,w=8,extra='stroke-dasharray="3 16"')
    return g
def a_req():
    g=''
    for i,(t,ok) in enumerate([('MESMO CAMPO E NÍVEL',1),('CONVÊNIO OU CONTRATO',1),('SEM ANTECEDENTES PENAIS',1)]):
        y=80+i*125
        g+=R(60,y,800,100,IV,22,G,7)+(check(120,y+50,34,G2,IV))+tx(190,y+62,t,34,G,900,1).replace('text-anchor="middle"','text-anchor="start"')
    return g
def a_meios():
    g=''.join(coin(190+(i%2)*55,320-i*28,46) for i in range(5))
    g+=tx(230,440,'100% IPREM',38,G,900,1)
    g+=''.join(coin(570+(i%2)*55,320-i*28,46) for i in range(3))
    g+=tx(610,440,'50% IPREM',38,G,900,1)+tx(610,90,'se o alojamento já está pago',26,TERRA,800,0)
    g+=rr(820,150,1,C(0,0,64,TERRA,IV,7)+P('M-14 -40H14V-14H40V14H14V40H-14V14H-40V-14H-14Z',IV))
    return g
def a_onde():
    g=rr(350,260,1,R(-250,-170,500,300,G,22,GOLD,9)+R(-216,-136,432,232,IV,10)+R(-216,-136,432,52,TERRA,10)+tx(0,-98,'MERCURIO',34,IV,900,8)+tx(0,-20,'EX04',60,G,900,6)+P('M-150 30H150M-150 62H60',st=G,w=9,extra='opacity=".35"')+P('M-320 150H320L270 190H-270Z',SAND,G,8))
    g+=rr(760,170,1,R(-110,-70,220,140,GOLD,16,G,8)+tx(0,-8,'790',56,G,900,2)+tx(0,40,'cód. 052',30,G,800,1),6)
    g+=rr(760,340,1,R(-110,-60,220,120,IV,16,G,8)+tx(0,6,'30 dias',44,TERRA,900,0)+tx(0,40,'a ficha prevê',24,G,800,1),-4)
    return g
def a_dur():
    g=P('M80 230H860',st=G,w=7)
    for k in range(0,25,3): g+=P(f'M{110+k*30} 215V245',st=G,w=5)
    g+=R(110,130,720,70,TERRA,16,G,7)+tx(470,175,'ATÉ 12 MESES',34,IV,900,3)
    g+=R(830-0,170,0,0,IV)
    g+=P('M110 330H830',st=G,w=0)
    g+=R(470,270,360,70,GOLD,16,G,7)+tx(650,315,'+ 1 PRORROGAÇÃO',32,G,900,2)
    g+=P('M110 370V390H830V370',st=G,w=7)+tx(470,430,'TOTAL: ATÉ 2 ANOS',34,G,900,3)
    return g
IM=[
 page(1350,TERRA,f"""{bracket(SAND)}{kick('Imigração · Práticas',SAND)}
 {title(f'Recém-formado ou ainda estudando? {hl("Veja a residência para práticas",SAND)}',IV,165,76,920)}
 {body('O que diz a ficha oficial do Ministerio de Inclusión.',IV,520,34,900)}
 <div class=abs style="left:60px;top:610px;width:960px;height:560px;border-radius:30px 30px 400px 400px;background:{SAND}"></div>{svg('0 0 920 560',predio(250,500,1.25,G)+rr(640,330,1.4,R(-90,-30,180,130,G2,14,G,8)+R(-24,-62,48,40,G2,8)+P('M-12 -42H12',st=IV,w=6)+tx(0,50,'PRÁTICAS',26,IV,900,2))+rr(640,230,1.4,P('M0 -90L120 -40L0 10L-120 -40Z',IV,G,8)+P('M-70 -4V60C-70 90 70 90 70 60V-4L0 24Z',GOLD,G,8)+P('M112 -34V50',st=G,w=7)+C(112,58,12,TERRA,G,5)),920,560,'left:80px;top:610px')}{foot(IV)}{swipe(SAND,1215)}"""),
 isl(0,IV,G,TERRA,'Quem apresenta o pedido','A entidade de acolhida, de qualquer forma jurídica, pede a autorização com o convênio ou o contrato de práticas. Não vale para cidadãos da UE, do EEE ou da Suíça.',a_ent(),SAND),
 isl(1,SAND,G,TERRA,'O que é exigido','Título superior obtido nos dois anos anteriores ou curso em andamento, práticas no mesmo campo, sem antecedentes penais (5 anos) e sem situação irregular na Espanha.',a_req(),G2),
 isl(2,G,IV,GOLD,'Meios e saúde','Sem contrato de trabalho: 100% do IPREM mensal (50% se o alojamento estiver pago). Com convênio de acolhida, é exigido seguro de saúde.',a_meios(),SAND),
 isl(3,TERRA,IV,SAND,'Onde e quando','Exclusivamente pela internet, na sede Mercurio. Formulário EX04 e taxa 790, código 052. A ficha prevê resposta em 30 dias. Fora da Espanha, é preciso visto.',a_onde(),IV),
 isl(4,IV,G,TERRA,'Duração','Igual à do convênio, até 12 meses, com uma única prorrogação e máximo de 2 anos. Com contrato de práticas, vale o prazo do contrato. A TIE se pede em até 1 mês.',a_dur(),SAND),
 closing(1350,SAND,G,TERRA,'Fonte: Ministerio de Inclusión, Hoja 21 (atualizada em<br>setembro de 2025). Consulta em 18/12/2026.',top=.09)]

# ---------- REEL: Tamborrada de San Sebastián ----------
def drum(x,y,s,c=TERRA,rot=0):
    g=E_(0,90,110,34,c,G,8)+R(-110,-60,220,150,c,0,G,0)+P('M-110 -60V90M110 -60V90',st=G,w=8)
    g+=''.join(P(f'M{-100+k*50} -44L{-75+k*50} 98L{-50+k*50} -44',st=GOLD,w=7) for k in range(4))
    g+=R(-110,-14,220,16,IV,0)+R(-110,52,220,16,IV,0)
    g+=E_(0,-60,110,34,IV,G,8)+E_(0,-60,70,20,SAND)
    return rr(x,y,s,g,rot)
def stick(x,y,rot,s=1): return rr(x,y,s,P('M-90 0H90',st=GOLD,w=14)+C(90,0,18,IV,G,6),rot)
def barril(x,y,s,rot=0):
    g=P('M-72 -100Q-104 0 -72 100H72Q104 0 72 -100Z',GOLD,G,8)+P('M-86 -48Q0 -30 86 -48M-96 0Q0 24 96 0M-86 48Q0 66 86 48',st=G,w=9)+''.join(P(f'M{k*30} -100Q{k*38} 0 {k*30} 100',st=G,w=4,extra='opacity=".35"') for k in (-1,0,1))
    g+=E_(0,-100,72,18,SAND,G,7)
    return rr(x,y,s,g,rot)
def mask(x,y,s,rot=0):
    g=P('M-100 -60C-100 -110 100 -110 100 -60C100 40 40 100 0 100C-40 100 -100 40 -100 -60Z',IV,G,8)+P('M-70 -40Q-42 -64 -16 -34Q-42 -14 -70 -40ZM70 -40Q42 -64 16 -34Q42 -14 70 -40Z',G)+P('M-40 40Q0 74 40 40',st=TERRA,w=9)+P('M-100 -60Q-130 -120 -60 -130M100 -60Q130 -120 60 -130',st=GOLD,w=10)+star(0,-92,18,TERRA)
    return rr(x,y,s,g,rot)
def shako(x,y,s):
    g=P('M-70 40L-58 -150H58L70 40Z',G2,G,8)+R(-76,30,152,26,TERRA,8,G,6)+C(0,-150,18,GOLD,G,5)+P('M0 -168V-210',st=GOLD,w=8)+C(0,-218,12,TERRA)+star(0,-60,28,GOLD)
    return rr(x,y,s,g)
def c1():
    g=R(0,0,1080,800,G2,0)+star(900,120,30,GOLD)+star(150,160,20,GOLD)+star(620,70,16,GOLD)
    g+=P('M0 480Q160 330 300 430T620 400T1080 470V800H0Z',G,G,0)
    g+=C(540,300,95,GOLD)+P('M0 560Q270 520 540 570T1080 540V800H0Z',SAND)+waves(600,G2,3,38,7,0,1080)
    g+=R(420,330,160,12,G,0)+P('M700 540Q760 410 820 540Z',G2)
    g+=drum(540,540,2.0,TERRA)+stick(240,310,-24,1.1)+stick(840,300,28,1.1)
    return g
def c2():
    g=R(0,0,1080,800,G,0)+C(870,130,70,IV)+star(180,100,18,GOLD)+star(420,170,12,GOLD)+star(720,70,16,GOLD)+star(980,300,14,GOLD)
    g+=R(130,330,820,470,SAND,0,G,9)+P('M100 330H980L930 280H150Z',TERRA,G,8)
    g+=''.join(P(f'M{190+k*150} 800V560C{190+k*150} 500 {290+k*150} 500 {290+k*150} 560V800',IV,G,8) for k in range(5))
    g+=''.join(R(205+k*150,380,70,100,G2,35,G,7) for k in range(5))
    g+=P('M540 280V90',st=GOLD,w=11)+P('M540 90L760 140L540 200Z',TERRA,G,8)+star(650,142,24,IV)+star(540,84,16,GOLD)
    g+=rr(240,200,1,C(0,0,86,IV,G,9)+P('M0 -58V0L40 24',st=G,w=9)+tx(0,128,'',46,GOLD,900,3))
    return g
def c3():
    g=R(0,0,1080,800,SAND,0)
    g+=drum(300,420,1.9,TERRA,-8)+barril(780,400,2.0,6)
    g+=stick(300,130,18,1.0)+stick(790,110,-14,1.0)
    g+=note_(120,120,G,1.6)+note_(960,640,TERRA,1.6)+note_(540,70,GOLD,1.4)
    g+=tx(300,730,'20–50 tambores',38,G,900,1)+tx(780,730,'50–100 barris',38,G,900,1)
    return g
def c4():
    g=R(0,0,1080,800,G2,0)+P('M110 400H970',st=GOLD,w=10)
    g+=mask(250,240,1.6,-6)+shako(830,330,1.3)
    g+=C(250,400,36,TERRA,IV,9)+C(830,400,36,GOLD,IV,9)+C(540,400,28,IV,GOLD,8)
    g+=serif(250,570,'1836',84,IV)+tx(250,625,'comparsa do carnaval',32,SAND,800,1)
    g+=serif(830,570,'depois',58,IV)+tx(830,625,'uniformes militares',32,SAND,800,1)
    g+=drum(250,730,.4,TERRA)+tx(640,745,'meio-dia: Tamborrada infantil',26,GOLD,800,1)
    return g
def crl(bg,acc,fg,tt,txt,art,by,ay=860):
    return reel(bg,acc,fg,title(tt,fg,240,82,900)+body(txt,fg,by,46)+full(art,800,ay))
CC=[
 crl(G,GOLD,IV,f'Uma cidade que toca {hl("tambor",GOLD)} por 24 horas','San Sebastián, Euskadi, em 20 de janeiro.',c1(),640,880),
 crl(IV,TERRA,G,f'A festa começa {hl("à meia&#8209;noite",TERRA)}','Às 00:00, a bandeira da cidade é içada na Plaza de la Constitución. Às 24:00 do dia 20, ela é arriada no mesmo lugar.',c2(),470),
 crl(TERRA,SAND,IV,f'Tambores e {hl("barris",SAND)}','Cada companhia reúne tambores, barris, banda, abanderados e cantineras. As melodias são de Sarriegui.',c3(),470),
 crl(SAND,TERRA,G,f'Uma origem {hl("em 1836",TERRA)}','Começou como comparsa do carnaval. Depois, os participantes passaram a vestir uniformes inspirados nos batalhões da Guerra da Independência.',c4(),470),
 closing(1920,G,IV,GOLD,'Fonte: Donostia Turismoa (sansebastianturismoa.eus).<br>Consulta em 18/12/2026.',logo=460,serif_sz=88,top=.17)]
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
