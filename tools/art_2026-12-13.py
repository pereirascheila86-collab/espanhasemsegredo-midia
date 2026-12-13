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


# ===== 13/12 =====
def tx(x,y,t,fs,c,w=800,ls=3): return T(x,y,t,fs,c,'Inter',w,ls)
def serif(x,y,t,fs,c,ls=0): return T(x,y,t,fs,c,'Lora',700,ls)
def full(art,h,y=0,w=1080): return svg(f'0 0 {w} {h}',art,w,h,f'left:0;top:{y}px')
def rr(x,y,s,inner,rot=0): return g_(x,y,s,inner,rot)
def swipe(c,y=1262): return at(790,y,f'<span class=kick style="color:{c};font-size:25px">Deslize →</span>',240)

# ---------- NOTÍCIA ----------
def hemi(cx,cy,cols,r0=150,dr=58,n0=11,rad=19):
    g=''
    for k in range(6):
        r=r0+k*dr; n=n0+k*4
        for i in range(n):
            a=math.pi-i*math.pi/(n-1)
            g+=C(round(cx+r*math.cos(a)),round(cy-r*math.sin(a)),rad,cols[(k*3+i*5)//4%len(cols)])
    return g
def doc(x,y,s,rot=0,f=IV): return rr(x,y,s,R(-110,-145,220,290,f,10,G,6)+P('M-70 -85H70M-70 -45H70M-70 -5H40M-70 35H70M-70 75H20',st=G,w=9,extra='opacity=".35"'),rot)
def stamp(x,y,t,c,rot=-12,w=430,fs=58): return rr(x,y,1,R(-w/2,-62,w,124,'none',14,c,11)+R(-w/2+16,-46,w-32,92,'none',8,c,3)+tx(0,fs*.36,t,fs,c,900,5),rot)
def ncover():
    g=R(0,0,1080,750,G)+hemi(540,520,[GOLD,SAND,TERRA,IV,G2],140,62,11,20)
    g+=R(462,448,156,74,IV,10,GOLD,6)+tx(540,497,'29N',38,G,900,3)+R(0,556,1080,8,GOLD)
    return g
def n_dec():
    g=''
    for i,(x,r) in enumerate([(590,-9),(680,3),(770,13)]): g+=doc(x,330,1.25,r,[SAND,SAND,IV][i])
    g+=stamp(770,370,'REJEITADOS',TERRA,-14,440,52)
    g+=serif(230,380,'35',290,GOLD)+tx(230,462,'PROVÍNCIAS',40,IV,800,6)+tx(230,510,'VOTO EXTERIOR',27,SAND,800,4)
    return g
def n_motivo():
    g=R(526,150,28,410,G,8)+R(420,556,240,34,G,12)+C(540,140,30,GOLD,G,7)
    g+=P('M230 210L850 150',st=G,w=18)
    for x,y in [(230,210),(850,150)]:
        g+=P(f'M{x} {y}L{x-110} {y+190}M{x} {y}L{x+110} {y+190}',st=G,w=6)+P(f'M{x-135} {y+190}H{x+135}C{x+100} {y+262} {x-100} {y+262} {x-135} {y+190}Z',IV,G,7)
    g+=tx(230,378,'?',110,TERRA,900)+doc(810,270,.36,-10,SAND)+doc(886,276,.36,9,IV)
    g+=tx(230,520,'PROVA OBJETIVA',30,TERRA,800,3)+tx(850,460,'SUSPEITA',30,G,800,3)
    return g
def n_agora():
    g=R(170,40,740,450,IV,22,SAND,10)+R(196,66,688,398,'none',10,GOLD,4)
    g+=serif(540,160,'Proclamação',72,G)+tx(540,208,'DOS DEPUTADOS ELEITOS',28,TERRA,800,5)
    for i,c in enumerate([G2,TERRA,G,GOLD,G2]): g+=person(316+i*112,350,c,1.05)
    g+=P('M290 420H630',st=G,w=5,extra='opacity=".4"')
    g+=P('M790 410L760 560L800 530L832 566L850 420Z',GOLD)+C(820,400,70,GOLD,G,6)+star(820,400,38,IV)
    return g
def n_cal():
    g=P('M130 330C300 130 420 520 560 330S820 150 950 300',st=SAND,w=34)+P('M130 330C300 130 420 520 560 330S820 150 950 300',st=GOLD,w=8,extra='stroke-dasharray="6 24"')
    for x,y,d,c,l in [(130,330,'12',TERRA,'DECISÃO'),(950,300,'23',G,'NOVAS CORTES')]:
        g+=C(x,y,108,c,GOLD,9)+serif(x,y+24,d,88,IV)+tx(x,y+62,'DEZ',24,SAND,800,4)+tx(x,y+166,l,27,G,800,3)
    g+=doc(350,250,.45,-8)+person(560,350,G2,1.1)+person(625,360,TERRA,.9)+person(500,362,GOLD,.9)
    return g
def n_dia():
    g=hemi(540,440,[IV,SAND,GOLD],210,54,13,15)
    g+=rr(540,432,1,P('M0 -10C-60 -50 -140 -46 -170 -26V96C-130 76 -60 74 0 112C60 74 130 76 170 96V-26C140 -46 60 -50 0 -10Z',IV,GOLD,7)+P('M0 -10V112',st=G,w=5)+P('M-136 4C-100 -8 -60 -4 -30 14M-136 36C-100 24 -60 28 -30 46M30 14C60 -4 100 -8 136 4M30 46C60 28 100 24 136 36',st=G,w=6,extra='opacity=".45"'))
    g+=tx(540,572,'CONSTITUIÇÃO',30,GOLD,800,6)
    return g
def nslide(bg,fg,acc,k,tt,art,txt,ay=420):
    return page(1350,bg,f"""{bracket(acc)}{kick(k,acc)}{title(tt,fg,166,70,880)}{full(art,600,ay-20)}
    {rule(1030,acc)}{body(txt,fg,1062,37,920)}{foot(fg)}""")
NT=[
 page(1350,IV,f"""{bracket(TERRA)}{kick('Notícia · Eleições na Espanha',TERRA)}
 {title(f'Junta Electoral rejeita recursos e manda <span style="color:{TERRA};font-style:italic">proclamar os eleitos</span>',G,170,68,880)}
 {body('Decisão de sábado, 12 de dezembro, sobre o voto exterior.',INK,450,32,920)}{full(ncover(),750,600)}{foot(IV)}{swipe(GOLD,1190)}"""),
 nslide(G,IV,GOLD,'A decisão','Recursos do Vox são rejeitados',n_dec(),'A Junta Electoral Central rejeitou os recursos do Vox contra a apuração do voto dos residentes no exterior em 35 províncias.',400),
 nslide(SAND,G,TERRA,'O motivo','Suspeita não substitui prova',n_motivo(),'Para a Junta, não houve indício objetivo que gerasse dúvida razoável: um resultado diferente do esperado não basta.'),
 nslide(TERRA,IV,SAND,'O que vem agora','Eleitos devem ser proclamados',n_agora(),'A Junta determinou que as juntas provinciais proclamem os deputados eleitos conforme o escrutínio geral.'),
 nslide(IV,G,TERRA,'Calendário','Novas Cortes no dia 23',n_cal(),'O Congresso e o Senado têm sessão constitutiva marcada para 23 de dezembro de 2026.'),
 nslide(G2,IV,GOLD,'Entenda','O que acontece na posse',n_dia(),'Na sessão, deputados e senadores juram ou prometem acatar a Constituição e elegem a presidência e a mesa de cada Casa.',400),
 closing(1350,TERRA,IV,SAND,'Fontes: ElNacional.cat, The Objective e Demócrata.<br>Consulta em 13/12/2026.')]

# ---------- IMIGRAÇÃO: caderno com abas ----------
def tabs(active):
    g=''
    for i in range(5):
        y=380+i*118; on=(i==active)
        g+=R(1006 if on else 1040,y,90,104,[G2,TERRA,GOLD,G,G2][i] if on else SAND,16,GOLD,4)
    return full(g,1350)
def card(inner,bg=IV): return svg('0 0 920 520',R(6,14,908,500,GOLD,30)+R(6,6,908,500,bg,30,G,6)+''.join(C(44+i*52,6,11,G) for i in range(17))+inner,920,520,'left:80px;top:680px')
def islide(i,bg,fg,acc,tt,txt,art,cbg=IV):
    return page(1350,bg,f"""{bracket(acc)}{kick('Manual CCSE',acc)}{title(tt,fg,166,66,880)}{body(txt,fg,400,37,880)}{card(art,cbg)}{tabs(i)}{foot(fg)}""")
def a_gov():
    g=P('M330 150L346 70L400 112L460 50L520 112L574 70L590 150Z',GOLD,G,6)+R(330,150,260,30,GOLD,6,G,6)
    for i,(x,l,c) in enumerate([(170,'LEGISLATIVO',G2),(460,'EXECUTIVO',TERRA),(750,'JUDICIAL',G)]):
        g+=R(x-80,230,160,28,c,6)+R(x-55,258,110,150,c)+P(f'M{x-26} 268V398M{x} 268V398M{x+26} 268V398',st=IV,w=6)+R(x-80,408,160,28,c,6)+tx(x,478,l,25,G,800,2)
    return g
def a_dir():
    return '<g transform="translate(0 -16)">'+a_dir_()+'</g>'
def a_dir_():
    def bub(x,y,l,ic,c):
        return C(x,y,88,c,GOLD,7)+ic+tx(x,y+128,l,24,G,800,2)
    g=bub(170,140,'IGUALDADE',P('M140 118H200M140 162H200',st=IV,w=17),G2)
    g+=bub(460,140,'IDEOLOGIA',R(412,96,80,58,IV,18)+P('M428 150L424 182L456 152Z',IV)+R(456,130,58,44,GOLD,14),TERRA)
    g+=bub(750,140,'DOMICÍLIO',P('M702 144L750 98L798 144M716 134V186H784V134',st=IV,w=11),G)
    g+=bub(315,370,'EDUCAÇÃO',P('M315 345C290 328 266 330 252 340V402C270 392 296 394 315 410C334 394 360 392 378 402V340C364 330 340 328 315 345ZM315 345V410',st=IV,w=8),TERRA)
    g+=bub(605,370,'SAÚDE',R(588,322,34,96,IV,6)+R(557,353,96,34,IV,6),G2)
    return g
def a_geo():
    m='M150 118L250 92L420 108L560 130L704 150L660 214L620 292L590 344L520 380L400 392L300 408L250 376L214 374L206 300L232 236L188 198L152 186L174 154Z'
    g=R(14,30,892,462,SAND,24)+P(m,IV,G,7)
    for x,y in [(330,190),(392,208),(454,188),(470,300),(530,318)]: g+=P(f'M{x-42} {y+30}L{x} {y-34}L{x+42} {y+30}Z',G2,G,4)+P(f'M{x-14} {y-12}L{x} {y-34}L{x+14} {y-12}Z',IV)
    g+=P('M230 290C300 250 370 330 440 250S560 250 632 270',st=TERRA,w=8)+C(398,262,16,GOLD,G,6)
    for x,y in [(704,330),(744,312),(776,300)]: g+=E_(x,y,20,12,IV,G,5)
    g+=R(60,410,252,70,IV,14,G,4)+tx(186,455,'ILHAS',0,G)
    for x,y,rx in [(90,446,18),(134,452,24),(184,440,14),(222,450,20),(268,444,16)]: g+=E_(x,y,rx,11,G2)
    g+=rr(816,170,1,R(-22,-100,44,170,IV,22,G,6)+C(0,82,40,TERRA,G,6)+R(-9,-30,18,110,TERRA))
    g+=tx(690,450,'COMUNIDADES · CLIMA · RELEVO',23,G,800,1)
    return g
def a_cul():
    g=rr(170,250,1,C(0,70,86,TERRA,G,7)+C(0,-40,58,TERRA,G,7)+C(0,40,30,G)+R(-14,-200,28,190,GOLD,6,G,5)+R(-24,-232,48,40,G,8)+P('M-6 -190V110M6 -190V110',st=IV,w=3)+R(-36,104,72,16,G,5))
    g+=rr(450,200,1,R(-120,-130,240,230,GOLD,10,G,7)+R(-94,-104,188,178,IV,4,G,4)+C(34,-58,30,TERRA)+P('M-94 74L-36 -30L14 44L44 8L94 74Z',G2))
    g+=rr(720,190,1,P('M-92 -92H92V10C92 80 40 118 0 130C-40 118 -92 80 -92 10Z',SAND,G,7)+E_(-38,-24,24,13,G)+E_(38,-24,24,13,G)+P('M-46 48Q0 98 46 48',st=G,w=10))
    g+=P('M330 420H860',st=G,w=9)
    for x,y in [(370,'1492'),(600,'1812'),(830,'1978')]: g+=C(x,420,18,TERRA,G,5)+tx(x,470,y,28,G,800,1)
    return g
def a_soc():
    g=rr(200,150,1,R(-150,-96,300,190,G2,20,G,6)+R(-124,-64,86,104,IV,8)+person(-81,4,G,.7)+P('M-14 -42H118M-14 -6H118M-14 30H70',st=IV,w=10)+tx(52,74,'TIE',30,GOLD,900,5),-5)
    g+=rr(500,160,1,R(-100,-100,200,200,IV,16,G,7)+R(-100,-100,200,52,TERRA,16)+''.join(R(-72+i*50,-26+j*46,32,30,[SAND,GOLD][(i+j)%3==0],4,G,3) for i in range(3) for j in range(2)))
    g+=rr(752,156,1,R(-110,-84,220,150,GOLD,30,G,7)+R(-86,-56,74,58,IV,8,G,4)+R(12,-56,74,58,IV,8,G,4)+C(-56,78,26,G)+C(56,78,26,G))
    g+=rr(240,378,1,E_(0,34,150,56,IV,G,7)+C(-60,18,34,GOLD,G,5)+C(6,34,30,TERRA,G,5)+C(66,14,28,G2,G,5))
    g+=rr(610,378,1,P('M-130 30V-40L0 -100L130 -40V30Z',IV,G,7)+R(-130,30,260,56,TERRA,6,G,6)+R(-24,-30,48,60,G,4)+R(-92,-30,40,36,SAND,4,G,4)+R(52,-30,40,36,SAND,4,G,4))
    g+=tx(836,452,'E MAIS',26,TERRA,800,3)
    return g
def icover():
    g=R(0,0,920,620,'none')
    for i,c in enumerate([G2,TERRA,GOLD,G,IV]): g+=R(652,90+i*96,110,76,c,18,G,6)
    g+=R(214,74,490,540,GOLD,22)+R(196,50,490,540,G,22,GOLD,8)+R(236,50,14,540,G2)
    g+=serif(468,230,'CCSE',116,IV,6)+R(350,262,236,7,GOLD)+tx(468,330,'MANUAL DE',32,SAND,800,6)+tx(468,374,'PREPARAÇÃO',32,SAND,800,6)
    g+=C(468,470,66,'none',GOLD,7)+P('M436 472L460 496L502 446',st=IV,w=13)
    g+=rr(810,470,1,R(-18,-150,36,240,TERRA,6,G,5)+P('M-18 90L0 140L18 90Z',SAND,G,5)+R(-18,-180,36,34,GOLD,8,G,5),24)
    return g
IM=[
 page(1350,SAND,f"""{bracket(TERRA)}{kick('Nacionalidade · Prova CCSE',TERRA)}
 {title(f'O que estudar no <span style="color:{TERRA};font-style:italic">Manual CCSE</span>',G,170,86,880)}
 {body('As cinco partes em que o Instituto Cervantes organiza o conteúdo.',INK,420,38,860)}
 {svg('0 0 920 620',icover(),920,620,'left:80px;top:560px')}{foot(G)}{swipe(TERRA,1180)}"""),
 islide(0,IV,G,TERRA,'Governo, legislação e participação','Constituição, monarquia, poderes do Estado, organização territorial, população, União Europeia e participação cidadã.',a_gov(),SAND),
 islide(1,G,IV,GOLD,'Direitos e deveres fundamentais','O que a Constituição de 1978 garante e exige: igualdade, liberdade, domicílio, educação, saúde e moradia, entre outros.',a_dir()),
 islide(2,TERRA,IV,SAND,'Território e geografia','Comunidades autônomas, províncias e capitais, fronteiras, rios, serras, parques nacionais e climas.',a_geo()),
 islide(3,IV,G,TERRA,'Cultura e história','Literatura, música, cinema, artes, patrimônio, ciência, acontecimentos históricos, festas e folclore.',a_cul(),SAND),
 islide(4,G2,IV,GOLD,'Sociedade espanhola','A vida prática: documentos, família, moradia, saúde, educação, transporte, economia, comida e horários.',a_soc()),
 closing(1350,G,IV,GOLD,'Fonte: Instituto Cervantes, Manual CCSE 2026 e página da prova CCSE.<br>Provas a partir de janeiro de 2027: Manual CCSE 2027.<br>Consulta em 13/12/2026.',top=.09)]

# ---------- REEL: mantecados de Estepa ----------
def wrapped(x,y,s,paper=IV,band=TERRA,rot=0,label=True):
    g=''
    for d in (-1,1):
        g+=P(f'M{d*150} -30L{d*285} -112L{d*252} -22L{d*300} 4L{d*252} 30L{d*285} 112L{d*150} 30Z',paper,G,7)+P(f'M{d*168} -10L{d*240} -46M{d*168} 12L{d*240} 48',st=G,w=4,extra='opacity=".45"')
    g+=E_(0,0,180,128,paper,G,8)+R(-86,-126,172,252,band,10,G,5)
    if label: g+=tx(0,-8,'MANTECADO',23,IV,900,2)+tx(0,34,'ESTEPA',30,SAND,900,6)
    else: g+=star(0,0,40,SAND)
    return rr(x,y,s,g,rot)
def village(y,c1=IV):
    g=P(f'M0 {y}C260 {y-190} 420 {y-260} 560 {y-250}C760 {y-236} 900 {y-90} 1080 {y-40}V{y+260}H0Z',G2)
    for i,(x,yy,w,h) in enumerate([(300,-170,80,90),(384,-214,70,100),(458,-246,90,110),(630,-222,84,100),(718,-176,78,90),(800,-130,86,84),(214,-126,82,80)]):
        g+=R(x,y+yy,w,h,c1,3,G,4)+P(f'M{x-6} {y+yy}L{x+w/2} {y+yy-34}L{x+w+6} {y+yy}Z',TERRA,G,4)+R(x+w/2-10,y+yy+h-34,20,34,G)
    g+=R(555,y-360,64,130,c1,3,G,5)+P(f'M548 {y-360}L587 {y-424}L626 {y-360}Z',TERRA,G,5)+C(587,y-320,13,G)
    return g
def r1():
    g=C(540,330,300,IV)+wrapped(540,300,1.15,IV,TERRA,-8)+wrapped(300,640,.62,SAND,G2,14,False)+wrapped(790,660,.62,SAND,GOLD,-16,False)
    for x,y in [(120,120),(960,90),(160,470),(930,460)]: g+=star(x,y,24,GOLD)
    return g
def r2():
    g=R(150,90,780,640,TERRA,390,GOLD,10)+P('M300 560V400C300 250 780 250 780 400V560Z',G,GOLD,8)
    g+=flame(430,540,.8)+flame(540,540,1.05)+flame(650,540,.8)
    g+=R(240,560,600,40,SAND,8,G,6)
    g+=R(110,690,860,34,GOLD,10)
    for x in (300,480,660,810): g+=E_(x,668,76,30,SAND,G,6)+E_(x,656,44,13,IV)
    g+=tx(540,806,'SÉCULO XVI',52,GOLD,800,10)
    return g
def r3():
    g=village(470)+R(0,560,1080,260,SAND)+P('M0 700C300 640 700 760 1080 660',st=GOLD,w=60)+P('M0 700C300 640 700 760 1080 660',st=IV,w=5,extra='stroke-dasharray="26 30"')
    g+=rr(400,640,1.15,R(-150,-70,240,110,TERRA,10,G,7)+wrapped(-90,-100,.2,IV,G2,-10,False)+wrapped(0,-108,.2,IV,GOLD,8,False)+wrapped(-44,-150,.2,IV,TERRA,0,False)+P('M90 10H200',st=G,w=10)+C(-70,56,50,IV,G,9)+P('M-70 8V104M-118 56H-22',st=G,w=5)+
        E_(262,-18,76,46,G,None,0)+P('M306 -40L340 -112L384 -104L392 -66L350 -58L334 -20Z',G)+P('M346 -108L336 -156L362 -116ZM372 -108L386 -152L392 -104Z',G)+P('M214 4L200 96M248 18L246 96M286 16L298 96M318 0L336 92',st=G,w=13))
    g+=tx(170,790,'ESTEPA',30,G,800,6)+tx(900,790,'CÓRDOBA',30,G,800,6)+tx(820,150,'c. 1870',64,GOLD,900,3)
    return g
def r4():
    g=rr(230,420,1,''.join(P(f'M{d*10} 220Q{d*40} 0 {d*78} -170',st=G,w=9)+''.join(E_(d*78-d*(k*8)+s*18,-170+k*42,13,28,GOLD,G,4,s*32) for k in range(4) for s in (-1,1)) for d in (-1.4,0,1.4))+R(-70,120,140,34,G,10))
    g+=rr(540,480,1,P('M-130 -110C-190 0 -170 160 0 160C170 160 190 0 130 -110Z',IV,G,8)+R(-140,-150,280,46,G,14)+R(-100,-20,200,86,SAND,10,G,4)+tx(0,36,'MANTECA',34,G,900,3))
    g+=rr(850,470,1,P('M-110 170L0 -190L110 170Z',IV,G,8)+R(-100,110,200,50,G2,4)+tx(0,146,'AÇÚCAR',28,IV,900,3))
    for x,l in [(230,'TRIGO'),(540,'PORCO'),(850,'AÇÚCAR')]: g+=tx(x,730,l,34,SAND,800,5)
    g+=rr(540,110,1,P('M0 -80C54 -10 70 30 56 62C42 94 -42 94 -56 62C-70 30 -54 -10 0 -80Z',GOLD,G,7))+tx(540,240,'OU AZEITE',30,IV,800,6)
    return g
def creel(bg,acc,fg,tt,txt,art,by=640,extra=''):
    return reel(bg,acc,fg,title(tt,fg,240,84)+body(txt,fg,by,47)+full(art,840,900)+extra)
CC=[
 creel(SAND,TERRA,G,f'Em Estepa, o doce de Natal tem <span style="color:{TERRA};font-style:italic">origem protegida</span>','Os mantecados de Estepa, em Sevilha, têm Indicação Geográfica Protegida.',r1(),640),
 creel(G,GOLD,IV,f'Começou nas <span style="color:{GOLD};font-style:italic">cozinhas</span> de casa','Segundo o caderno oficial da IGP, a origem está nas tortas de manteca do século XVI.',r2(),560),
 creel(IV,TERRA,G,f'“La Colchona” levou o doce pela <span style="color:{TERRA};font-style:italic">estrada</span>','Por volta de 1870, Micaela Ruiz Téllez começou a vender; o marido, transportador, fazia a rota até Córdoba.',r3(),590),
 creel(TERRA,SAND,IV,f'Três ingredientes <span style="color:{SAND};font-style:italic">de base</span>','Farinha de trigo, manteca de porco e açúcar. Há também a variedade com azeite de oliva virgem extra.',r4(),560),
 closing(1920,G2,IV,GOLD,'Fontes: Junta de Andalucía (BOJA, 2009); Ministerio de Agricultura<br>(pliego de condiciones da IGP). Consulta em 13/12/2026.',logo=460,serif_sz=88,top=.17)]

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
