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

# ---------- NOTÍCIA: pensões 2027 ----------
def elder(x,y,s,c,cane=1):
    g=C(0,-150,42,SAND,G,6)+P('M-44 -160C-40 -214 40 -214 44 -160C20 -178 -20 -178 -44 -160Z',IV,G,6)
    g+=C(-15,-148,10,'none',G,4)+C(15,-148,10,'none',G,4)+P('M-5 -148H5',st=G,w=4)
    g+=P('M-64 30C-64 -128 64 -128 64 30Z',c,G,7)+P('M-30 30V120M30 30V120',st=G,w=22)
    g+=P(f'M{cane*48} -30L{cane*92} -6V120M{cane*92} -6q{cane*4} -34 {cane*30} -14',st=G,w=10)
    return rr(x,y,s,g)
def ncover():
    g=E_(540,560,480,40,SAND)
    for i,n in enumerate([3,5,7,9]): g+=stack(150+i*135,540,n)
    g+=P('M110 420L250 380L385 330L540 240',st=TERRA,w=18)+P('M490 232L548 236L524 290',st=TERRA,w=18)
    g+=elder(750,440,1.15,G2,-1)+elder(920,440,1.15,TERRA,1)
    return g
def n_cal():
    g=rr(330,300,1,R(-220,-210,440,420,IV,26,G,9)+R(-220,-210,440,110,TERRA,26)+tx(0,-135,'JANEIRO',44,IV,900,8)+serif(0,95,'1º',190,G)+tx(0,165,'2027',52,G2,900,8)+R(-130,-250,30,80,GOLD,12,G,6)+R(100,-250,30,80,GOLD,12,G,6))
    for x,y,r in [(670,140,52),(820,230,66),(950,120,42),(700,350,40),(900,400,54)]: g+=coin(x,y,r)
    g+=stack(780,520,3,90)
    return g
def n_cols():
    g=P('M60 500H1020',st=IV,w=9)
    for i,(h,v,l,c) in enumerate([(120,'3,5%','CONTRIBUTIVAS',SAND),(230,'8,8%','MÍNIMAS*',GOLD),(340,'14,1%','NÃO CONTRIB.',TERRA)]):
        x=110+i*310; g+=R(x,500-h,240,h,c,16,IV,6)+serif(x+120,500-h-28,v,72,IV)+tx(x+120,548,l,28,IV,900,2)
    return g
def n_lar():
    def casa(x,n,v,c):
        g=P(f'M{x-190} 210L{x} 60L{x+190} 210Z',c,G,8)+R(x-160,210,320,220,IV,8,G,8)
        if n==1: g+=person(x,350,c,1.35)
        else: g+=person(x-62,350,c,1.2)+person(x+62,350,GOLD,1.2)
        return g+R(x-160,450,320,88,G,20)+serif(x,510,v,48,IV)
    return casa(290,1,'14.266 €',TERRA)+casa(790,2,'20.088,60 €',G2)
def n_nomina():
    g=rr(350,300,1,R(-220,-240,440,500,IV,18,G,9)+R(-220,-240,440,86,G2,18)+tx(0,-182,'NÓMINA',44,IV,900,8)+''.join(P(f'M-160 {-100+i*52}H{60 if i%2 else 160}',st=G,w=13,extra='opacity=".35"') for i in range(4))+R(-160,130,320,80,GOLD,12,G,6)+tx(0,183,'BASE ≥ SMI',34,G,900,2),-4)
    g+=person(800,330,TERRA,2.3)+rr(850,420,1,R(-80,-55,160,110,G,16,GOLD,7)+P('M-30 -55V-80H30V-55',st=G,w=12))
    return g
def n_congresso():
    g=R(190,480,700,40,G,6)+R(230,440,620,40,G2,0)
    g+=''.join(R(270+i*104,220,46,220,IV,8,G,6) for i in range(6))
    g+=R(230,180,620,42,SAND,6,G,7)+P('M210 180L540 30L870 180Z',GOLD,G,8)+C(540,118,30,IV,G,6)
    g+=rr(930,360,1,C(0,0,92,TERRA,IV,9)+P('M-40 2L-10 34L44 -30',st=IV,w=17),-8)
    g+=rr(140,360,1,R(-78,-100,156,200,IV,14,G,8)+P('M-46 -55H46M-46 -15H46M-46 25H20',st=G,w=10)+tx(0,78,'RDL',34,TERRA,900,3),-6)
    return g
def nslide(bg,fg,acc,k,tt,txt,art,band):
    return page(1350,bg,f"""{bracket(acc)}{kick(k,acc)}
    <div class=abs style="left:0;top:160px;width:1080px;height:610px;background:{band};clip-path:polygon(0 0,100% 9%,100% 100%,0 91%)"></div>{full(art,580,148)}
    {title(tt,fg,812,66,920)}{rule(986,acc)}{body(txt,fg,1020,38,920)}{foot(fg)}""")
NT=[
 page(1350,IV,f"""{bracket(TERRA)}{kick('Notícia · Seguridade Social',TERRA)}
 {at(80,160,f'<div class=serif style="font-size:250px;line-height:1;font-weight:700;color:{G}">3,5<span style="color:{TERRA}">%</span></div>')}
 {title(f'Pensões em 2027: {hl("alta aprovada",TERRA)} pelo Governo',G,440,76,920)}
 {body('Conselho de Ministros de 15 de dezembro de 2026.',INK,645,34,860)}{full(ncover(),640,610)}{foot(G)}{swipe(TERRA,1262)}"""),
 nslide(G,IV,GOLD,'Quando e quanto','A partir de 1º de janeiro','As pensões contributivas e de Clases Pasivas sobem 3,5%. São cerca de 12,8 milhões de pensões revalorizadas.',n_cal(),G2),
 nslide(SAND,G,TERRA,'Quem recebe menos','Altas maiores','Mínimas: cerca de 8,8% (*14,2% com cônjuge a cargo ou viuvez com encargos). Não contributivas e IMV: 14,1%.',n_cols(),G),
 nslide(IV,G,TERRA,'Pensão mínima','Aposentado com 65 anos ou mais','Valor anual em 2027: 14.266 € em lar unipessoal e 20.088,60 € com cônjuge a cargo.',n_lar(),SAND),
 nslide(G2,IV,GOLD,'Para quem trabalha','Cotização também muda','A base mínima sobe até o valor do salário mínimo. Bases máximas, teto e o mecanismo de equidade (MEI) são atualizados.',n_nomina(),SAND),
 nslide(TERRA,IV,SAND,'Próximo passo','Ainda passa pelo Congresso','Por ser um real decreto-lei, precisa ser convalidado em até 30 dias (art. 86 da Constituição).',n_congresso(),G),
 closing(1350,G,IV,GOLD,'Fontes: Revista de la Seguridad Social e La Moncloa (15/12/2026).<br>Consulta em 16/12/2026.',top=.09)]

# ---------- IMIGRAÇÃO: saúde pública sem residência legal ----------
def hcross(x,y,s,c=TERRA,bg=IV): return rr(x,y,s,C(0,0,70,bg,G,8)+P('M-16 -44H16V-16H44V16H16V44H-16V16H-44V-16H-16Z',c))
def centro():
    g=R(170,190,520,380,IV,10,G,9)+R(140,150,580,56,G2,12,G,8)+hcross(430,150,1)
    g+=R(240,240,380,62,G,10)+tx(430,284,'CENTRO DE SALUD',32,IV,900,3)
    g+=''.join(R(215+i*330,340,100,90,SAND,8,G,6)+P(f'M{265+i*330} 340V430',st=G,w=5) for i in range(2))
    g+=R(360,380,140,190,G2,8,G,7)+P('M430 380V570',st=IV,w=6)+R(110,570,880,22,GOLD,8)
    g+=person(820,500,TERRA,1.45)+rr(890,500,1,R(-46,-58,92,116,IV,8,G,6)+P('M-24 -24H24M-24 2H24M-24 28H6',st=G,w=7),8)
    g+=C(900,190,62,GOLD)
    return g
def shield(x,y,s,c): return rr(x,y,s,P('M0 -120L100 -80V10C100 70 50 110 0 130C-50 110 -100 70 -100 10V-80Z',c,G,9))
def a_quem():
    g=shield(540,250,1.6,G2)+person(540,285,IV,1.7)
    for i,(x,y) in enumerate([(150,140),(150,390),(930,265)]):
        g+=C(x,y,74,TERRA,G,8)+P(f'M{x-28} {y-28}L{x+28} {y+28}M{x+28} {y-28}L{x-28} {y+28}',st=IV,w=15)
    g+=P('M240 160L350 205M240 370L350 320M840 265H740',st=G,w=8,extra='stroke-dasharray="2 22"')
    return g
def a_docs():
    g=rr(230,270,1,R(-130,-180,260,360,G,24,GOLD,9)+C(0,-40,62,'none',GOLD,8)+P('M-62 -40H62M0 -102C-40 -70 -40 -10 0 22C40 -10 40 -70 0 -102',st=GOLD,w=6)+tx(0,100,'PASSAPORTE',28,GOLD,900,2),-7)
    g+=rr(560,270,1,R(-140,-190,280,380,IV,18,G,9)+P('M-60 -50L0 -110L60 -50V20H-60Z',TERRA,G,7)+tx(0,80,'PADRÓN',42,G,900,3)+P('M-90 120H90M-90 150H40',st=G,w=9,extra='opacity=".4"'),3)
    g+=rr(880,290,1,R(-120,-160,240,320,SAND,18,G,9)+''.join(P(f'M-76 {-100+i*44}H76',st=G,w=9,extra='opacity=".45"') for i in range(4))+P('M-70 105q25 -45 40 0t40 -8t55 4',st=TERRA,w=8)+tx(0,-125,'DECLARAÇÃO',24,TERRA,900,2),8)
    return g
def a_br():
    g=C(290,260,190,G2,G,9)+P('M290 70C200 140 200 380 290 450M290 70C380 140 380 380 290 450M105 260H475M140 160H440M140 360H440',st=SAND,w=6)
    def pin(x,y,l,c): return P(f'M{x} {y}C{x-70} {y-80} {x-60} {y-150} {x} {y-150}C{x+60} {y-150} {x+70} {y-80} {x} {y}Z',c,G,7)+tx(x,y-80,l,34,IV,900,2)
    g+=pin(200,290,'BR',TERRA)+pin(385,240,'ES',G)
    g+=rr(770,270,1,R(-200,-210,400,420,IV,20,G,9)+tx(0,-135,'CERTIFICADO',38,G,900,4)+P('M-130 -90H130M-130 -48H130M-130 -6H60',st=G,w=10,extra='opacity=".4"')+C(70,110,62,GOLD,G,7)+P('M45 165L30 230L70 205L110 230L95 165',TERRA,G,6)+star(70,110,34,IV)+tx(-85,115,'do seu país',26,TERRA,800,0),4)
    return g
def a_balcao():
    g=person(230,290,G2,2.1)+hcross(230,80,.7)
    g+=R(70,370,940,60,GOLD,10,G,8)+R(110,430,860,120,G2,0,G,8)
    g+=person(890,290,TERRA,2.1)
    g+=rr(560,210,1,R(-200,-130,400,260,IV,26,G,9)+R(-200,-130,400,64,TERRA,26)+tx(0,-87,'PROVISÓRIO',34,IV,900,4)+hcross(-110,35,.65)+P('M-20 0H150M-20 40H150M-20 80H80',st=G,w=11,extra='opacity=".4"'),-5)
    return g
def a_grupos():
    heart='M0 80C-150 -10 -120 -130 -55 -130C-20 -130 0 -100 0 -80C0 -100 20 -130 55 -130C120 -130 150 -10 0 80Z'
    g=rr(540,300,1.7,P(heart,TERRA,G,6))+hcross(540,255,1,TERRA,IV)
    def chip(x,y,l,w=300): return R(x-w/2,y-38,w,76,IV,38,G,7)+tx(x,y+10,l,28,G,900,2)
    g+=chip(200,90,'MENORES')+chip(880,90,'GRÁVIDAS')+chip(170,450,'VÍTIMAS')+chip(880,450,'REFÚGIO')
    return g
def islide(i,bg,fg,acc,tt,txt,art,panel,kk='Saúde · RD 180/2026'):
    dots=''.join(R(80+k*66,1158,52 if k==i else 34,10,acc if k==i else fg,5) for k in range(5))
    return page(1350,bg,f"""{bracket(acc)}{kick(kk,acc)}{title(tt,fg,166,70,880)}{rule(360,acc)}{body(txt,fg,394,40,920)}
    <div class=abs style="left:60px;top:670px;width:960px;height:465px;border-radius:480px 480px 24px 24px;background:{panel}"></div>{full(rr(97,0,.82,art),480,668)}{full(dots,1200,0)}{foot(fg)}""")
IM=[
 page(1350,G2,f"""{bracket(GOLD)}{kick('Imigração · Saúde',GOLD)}
 {title(f'Sem residência legal na Espanha? {hl("Veja como pedir saúde pública",GOLD)}',IV,165,76,920)}
 {body('O que dizem o Ministério da Saúde e o RD 180/2026.',SAND,535,34,900)}
 <div class=abs style="left:40px;top:610px;width:1000px;height:590px;border-radius:500px 500px 30px 30px;background:{SAND}"></div>{full(centro(),600,610)}{foot(IV)}{swipe(GOLD,1215)}"""),
 islide(0,IV,G,TERRA,'Quem pode pedir','Estrangeiros sem residência legal, sem cobertura obrigatória por outra via, sem cobertura exportável do país de origem e sem terceiro obrigado a pagar.',a_quem(),SAND),
 islide(1,SAND,G,TERRA,'O que apresentar','Passaporte ou outro documento, declaração responsável e prova de residência habitual: empadronamiento ou outros meios, como matrícula escolar ou contas em seu nome.',a_docs(),G2),
 islide(2,G,IV,GOLD,'Atenção, brasileiros','Como há convênio de Seguridade Social, pede-se certificado da instituição brasileira confirmando que a cobertura não se exporta. Informe-se no consulado.',a_br(),SAND),
 islide(3,TERRA,IV,SAND,'Onde pedir','No centro de saúde mais próximo. O documento provisório dá acesso desde o pedido. A administração tem até três meses para decidir.',a_balcao(),IV),
 islide(4,IV,G,TERRA,'Atenção garantida','Menores de 18 anos, grávidas, vítimas de violência de gênero, sexual ou tráfico e solicitantes de proteção, independentemente da situação administrativa.',a_grupos(),SAND),
 closing(1350,SAND,G,TERRA,'Fontes: Ministerio de Sanidad (acesso universal e nota<br>do RD 180/2026). Consulta em 16/12/2026.',top=.09)]

# ---------- REEL: Els Enfarinats d'Ibi ----------
def egg(x,y,s=1,rot=0): return rr(x,y,s,P('M0 -52C30 -52 44 -6 44 14C44 42 24 56 0 56C-24 56 -44 42 -44 14C-44 -6 -30 -52 0 -52Z',IV,G,7),rot)
def puff(x,y,s=1,c=IV): return rr(x,y,s,C(-44,10,40,c)+C(0,-20,58,c)+C(52,6,44,c)+C(10,30,46,c)+C(100,-30,12,c)+C(-96,-36,16,c)+C(60,-78,9,c))
def farinheiro(x,y,s,c=G2,hat=G):
    g=P('M-90 150C-90 -30 90 -30 90 150Z',c,G,8)+C(0,-72,66,SAND,G,8)
    g+=R(-52,-236,104,110,hat,8,GOLD,6)+R(-86,-136,172,24,hat,10,GOLD,6)+star(0,-184,22,GOLD)
    g+=C(-22,-82,8,G)+C(22,-82,8,G)+P('M-30 -44Q0 -20 30 -44',st=G,w=7)+C(-38,-58,20,IV)+C(34,-96,15,IV)+C(28,-50,9,IV)
    return rr(x,y,s,g)
def c1():
    g=R(60,0,960,780,SAND,480)
    g+=R(240,240,600,460,IV,6,G,9)+P('M210 240L540 90L870 240Z',TERRA,G,9)+C(540,185,34,IV,G,7)+P('M540 165V185H558',st=G,w=6)
    g+=''.join(R(290+i*185,300,110,130,G2,50,G,7) for i in range(3))+R(470,500,140,200,G,70)+R(60,700,960,30,G,8)
    g+=farinheiro(540,590,1.15)+puff(200,520,1,IV)+puff(880,480,1.1,IV)+egg(160,330,.9,-25)+egg(940,310,.8,30)
    return g
def c2():
    g=R(40,10,1000,780,G2,40,GOLD,9)
    g+=farinheiro(230,540,1.2,TERRA)+farinheiro(850,540,1.2,GOLD,G)
    g+=puff(540,330,2.1)+egg(400,150,1.1,-30)+egg(700,190,1,40)+egg(560,540,.9,100)
    g+=P('M330 660L520 600M750 660L580 600',st=GOLD,w=12,extra='stroke-dasharray="4 26"')
    g+=star(120,110,24,GOLD)+star(960,100,30,GOLD)+star(540,80,18,GOLD)
    return g
def c3():
    g=rr(230,370,1,R(-60,-330,120,660,GOLD,14,G,9)+''.join(P(f'M-60 {-290+i*45}H{-10 if i%2 else 10}',st=G,w=7) for i in range(14))+tx(0,310,'1 m',30,G,900,0),-8)
    g+=rr(660,240,1,R(-280,-160,560,320,IV,20,G,9)+tx(0,-85,'MULTA',80,TERRA,900,14)+P('M-200 -30H200M-200 15H200M-200 60H80',st=G,w=11,extra='opacity=".35"')+C(190,90,48,TERRA,G,6)+star(190,90,26,IV),5)
    g+=P('M660 420V500M625 465L660 505L695 465',st=G,w=14)
    g+=rr(660,660,1.35,P('M0 80C-150 -10 -120 -130 -55 -130C-20 -130 0 -100 0 -80C0 -100 20 -130 55 -130C120 -130 150 -10 0 80Z',TERRA,G,6))+coin(610,620,36)+coin(700,605,30)+coin(665,680,42)
    return g
def c4():
    g=R(40,10,1000,780,G,40,GOLD,9)+P('M150 400H930',st=GOLD,w=10)
    for x,y,a,b,c in [(210,400,'anos 1950','parou',TERRA),(540,400,'1981','voltou',G2),(870,400,'2009','reconhecida',GOLD)]:
        g+=C(x,y,40,c,IV,9)+serif(x,y-90,a,52 if len(a)>5 else 70,IV)+tx(x,y+105,b,34,SAND,800,1)
    g+=puff(210,640,.8)+egg(540,650,1.2,-12)+star(870,640,70,GOLD)
    g+=''.join(C(x,y,9,c) for x,y,c in [(120,100,GOLD),(330,150,IV),(470,70,TERRA),(690,130,GOLD),(820,80,IV),(960,180,TERRA)])
    return g
def creel(bg,acc,fg,tt,txt,art,by,ay=860):
    return reel(bg,acc,fg,title(tt,fg,240,82,900)+body(txt,fg,by,46)+full(art,800,ay))
CC=[
 creel(TERRA,SAND,IV,f'A cidade onde o poder muda de mãos {hl("por um dia",SAND)}','Em Ibi, Alicante, no dia 28 de dezembro.',c1(),640,880),
 creel(IV,TERRA,G,f'A batalha dos {hl("Enfarinats",TERRA)}','Eles assumem simbolicamente a prefeitura e enfrentam a oposição com farinha, ovos e fogos.',c2(),480),
 creel(SAND,TERRA,G,f'Multas que viram {hl("solidariedade",TERRA)}','O grupo cobra “impostos” e multas do comércio. O dinheiro vai para o lar de idosos San Joaquín.',c3(),520),
 creel(G2,GOLD,IV,f'Uma tradição {hl("recuperada",GOLD)}','Interrompida nos anos 1950, voltou em 1981. Em 2009, virou Festa de Interesse Turístico Autonômico.',c4(),520),
 closing(1920,G,IV,GOLD,'Fonte: Ayuntamiento de Ibi, Fiestas de invierno.<br>Consulta em 16/12/2026.',logo=460,serif_sz=88,top=.17)]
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
