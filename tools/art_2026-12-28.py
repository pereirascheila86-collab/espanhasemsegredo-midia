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


def sl2(i,n,bg,fg,acc,k,tt,txt,art,band,tsz=66,h=580):
    dots=''.join(R(80+j*58,1196,46 if j==i else 30,10,acc if j==i else fg,5) for j in range(n))
    return page(1350,bg,f"""{bracket(acc)}{kick(k,acc)}
    <div class=abs style="left:0;top:160px;width:1080px;height:610px;background:{band};clip-path:polygon(0 0,100% 9%,100% 100%,0 91%)"></div>{full(art,580,148)}
    {title(tt,fg,812,tsz,920)}{rule(tsz>60 and 990 or 960,acc)}{body(txt,fg,1020,35,920)}{foot(fg)}""")

def slB(bg,fg,acc,k,tt,txt,art,band,tsz=70,ah=470):
    top=1210-ah
    return page(1350,bg,f"""{bracket(acc)}{kick(k,acc)}
    {title(tt,fg,165,tsz,920)}{body(txt,fg,150+tsz*2+72,38,920)}
    <div class=abs style="left:0;top:{top-20}px;width:1080px;height:{ah+40}px;background:{band};clip-path:polygon(0 8%,100% 0,100% 92%,0 100%)"></div>{full(art,ah,top)}{foot(fg)}""")

def jr(bg,acc,fg,tt,txt,art,by=470,ay=880):
    return reel(bg,acc,fg,title(tt,fg,240,76,900)+body(txt,fg,by,42)+full(art,800,ay))



def tx(x,y,t,fs,c,w=800,ls=3): return T(x,y,t,fs,c,'Inter',w,ls)
def serif(x,y,t,fs,c,ls=0): return T(x,y,t,fs,c,'Lora',700,ls)
def full(art,h,y=0,w=1080): return svg(f'0 0 {w} {h}',art,w,h,f'left:0;top:{y}px')
def rr(x,y,s,inner,rot=0): return g_(x,y,s,inner,rot)
def swipe(c,y=1262): return at(790,y,f'<span class=kick style="color:{c};font-size:25px">Deslize →</span>',240)
def hl(t,c): return f'<span style="color:{c};font-style:italic">{t}</span>'
def E_(x,y,rx,ry,fill,st=None,w=0,rot=0):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" transform="rotate({rot} {x} {y})" fill="{fill}"'+(f' stroke="{st}" stroke-width="{w}"' if st else '')+'/>'
def sun_(x,y,r):
    g=C(x,y,r,GOLD)
    for i in range(10):
        a=i*math.pi/5
        g+=P(f'M{x+math.cos(a)*r*1.3:.0f} {y+math.sin(a)*r*1.3:.0f}L{x+math.cos(a)*r*1.65:.0f} {y+math.sin(a)*r*1.65:.0f}',st=GOLD,w=7)
    return g
def sl2(i,n,bg,fg,acc,k,tt,txt,art,band,tsz=66):
    dots=''.join(R(80+j*58,1196,46 if j==i else 30,10,acc if j==i else fg,5) for j in range(n))
    return page(1350,bg,f"""{bracket(acc)}{kick(k,acc)}
    <div class=abs style="left:0;top:160px;width:1080px;height:610px;background:{band};clip-path:polygon(0 0,100% 9%,100% 100%,0 91%)"></div>{full(art,580,148)}
    {title(tt,fg,812,tsz,920)}{rule(990,acc)}{body(txt,fg,1020,35,920)}{foot(fg)}""")
def slB(bg,fg,acc,k,tt,txt,art,band,tsz=70,ah=470):
    top=1210-ah
    return page(1350,bg,f"""{bracket(acc)}{kick(k,acc)}
    {title(tt,fg,165,tsz,920)}{body(txt,fg,150+tsz*2+72,36,920)}
    <div class=abs style="left:0;top:{top-20}px;width:1080px;height:{ah+40}px;background:{band};clip-path:polygon(0 8%,100% 0,100% 92%,0 100%)"></div>{full(art,ah,top)}{foot(fg)}""")
def jr(bg,acc,fg,tt,txt,art,by=470,ay=880):
    return reel(bg,acc,fg,title(tt,fg,240,76,900)+body(txt,fg,by,42)+full(art,800,ay))


def docico(x,y,s,c,acc=None,fold=IV):
    return rr(x,y,s,P('M-30 -40H12L30 -22V40H-30Z',c)+P('M12 -40V-22H30Z',acc or c,extra='opacity=".55"')+P('M-18 -4H18M-18 12H18M-18 28H4',st=fold,w=5))

def tl(x,y,t,fs,c,w=900,ls=3): return T(x,y,t,fs,c,'Inter',w,ls)
def tL(x,y,t,fs,c,w=900,ls=3): return T(x,y,t,fs,c,'Inter',w,ls,'start')
def bill(x,y,s,rot,main,txtc,label,sub=None):
    inner=R(-190,-105,380,210,main,18,G,7)+R(-166,-82,332,164,'none',10,txtc,3)+C(-120,0,34,txtc)+tl(-120,12,'€',40,main,900,0)+serif(40,22,label,64,txtc)
    if sub: inner+=tl(40,60,sub,20,txtc,800,3)
    return rr(x,y,s,inner,rot)
def arrow_up(x,y,s,c): return rr(x,y,s,P('M0 60V-50M-34 -16L0 -56L34 -16',st=c,w=14))
# ================= 28/12/2026 =================
# ---------- NOTÍCIA: SMI 2027 ----------
def n_cover():
    g=stack(190,430,2)+stack(330,430,3)+stack(470,430,5)+arrow_up(470,150,1.1,GOLD)
    g+=bill(790,250,1,-6,IV,G,'1.286','EUROS POR MÊS')
    g+=R(660,330,260,64,GOLD,32,G,5)+tl(790,372,'SMI 2027',28,G,900,4)
    return g
def n_valor():
    g=bill(540,255,1.55,-4,IV,G,'1.286','POR MÊS')
    g+=rr(900,120,1,C(0,0,70,GOLD,G,7)+tl(0,-6,'+65 €',38,G,900,0)+tl(0,28,'POR MÊS',18,G,900,2))
    g+=rr(150,470,1,R(-100,-34,200,68,TERRA,34,IV,5)+tl(0,10,'+5,3%',34,IV,900,1))
    g+=rr(910,480,1,R(-110,-30,220,60,G,30,GOLD,5)+tl(0,8,'ANO 2027',24,GOLD,900,3))
    return g
def n_vigor():
    cal=R(-150,-170,300,340,IV,22,G,8)+R(-150,-170,300,84,TERRA,22,G,8)+R(-150,-120,300,34,TERRA)+tl(0,-110,'JANEIRO',32,IV,900,6)+serif(0,60,'1',190,G)+tl(0,128,'2027',34,G,900,6)+C(-80,-178,13,G)+C(80,-178,13,G)
    cal2=R(-110,-110,220,220,SAND,18,G,6)+R(-110,-110,220,56,G,18)+R(-110,-80,220,26,G)+tl(0,-70,'DEZEMBRO',24,IV,900,4)+serif(0,52,'31',100,G)+tl(0,92,'2027',26,G,900,4)
    g=rr(250,225,1,cal,-5)+rr(830,225,1,cal2,5)
    g+=P('M400 225H650M610 190L652 225L610 260',st=G,w=12)
    g+=tl(540,300,'VIGÊNCIA',24,G,900,5)+tl(540,336,'12 meses',26,G,800,1)
    return g
def n_dia():
    g=tl(270,95,'POR DIA',30,IV,900,6)+rr(270,280,1.15,coin(0,0,110))+tl(270,475,'42,87 €',54,GOLD,900,1)
    g+=tl(830,95,'POR ANO',30,IV,900,6)+R(700,140,260,330,GOLD,16,IV,5)
    g+=tl(830,290,'18.004 €',50,G,900,0)+tl(830,334,'PISO ANUAL',22,G,900,5)+tl(830,500,'PARA FINS DE COMPARAÇÃO',18,IV,800,2)
    return g
def n_casos():
    g=rr(270,205,1.0,P('M-150 0L0 -130L150 0Z',TERRA,IV,7)+R(-120,0,240,150,IV,0,G,7)+R(-30,60,60,90,G,28)+C(0,-50,46,IV,G,6)+P('M0 -50V-76M0 -50L18 -40',st=G,w=7)+R(-100,25,56,52,SAND,4,G,5)+R(44,25,56,52,SAND,4,G,5))
    g+=tl(270,395,'10,06 € / HORA',30,IV,900,2)+tl(270,427,'EMPREGADOS DE HOGAR',18,SAND,800,3)
    ear=''.join(E_(-26,-96+i*44,16,34,GOLD,IV,4,-32)+E_(26,-96+i*44,16,34,GOLD,IV,4,32) for i in range(4))+E_(0,-150,16,36,GOLD,IV,4)+P('M0 -120V130',st=IV,w=8)
    g+=sun_(850,95,32)+rr(800,235,.95,ear)+rr(900,265,.75,ear)
    g+=tl(830,395,'60,88 € / JORNADA',30,IV,900,2)+tl(830,427,'CONTRATO DE ATÉ 120 DIAS',18,SAND,800,3)
    return g
NT=[
 page(1350,G,f"""{bracket(GOLD)}{kick('Notícia · Trabalho',GOLD)}
 {title(f'Salário mínimo em 2027: {hl("1.286 euros por mês",GOLD)}',IV,165,68,920)}
 {body('O que fixa o Real Decreto 1013/2026, publicado no BOE em 19/11/2026. Consulta em 28/12/2026.',IV,445,34,900)}
 <div class=abs style="left:0;top:690px;width:1080px;height:570px;background:{TERRA};clip-path:polygon(0 0,100% 6%,100% 100%,0 94%)"></div>{full(n_cover(),520,730)}{foot(IV)}{swipe(IV,1262)}"""),
 sl2(1,6,IV,G,TERRA,'Valor mensal','1.286 euros por mês','O Real Decreto 1013/2026 fixa o salário mínimo interprofissional de 2027 em 1.286 euros por mês. O Governo informou alta de 5,3%, ou 65 euros a mais por mês.',n_valor(),G,62),
 slB(SAND,G,TERRA,'Vigência','Vale a partir de 1º de janeiro','O decreto entra em vigor em 1º de janeiro de 2027 e cobre o período até 31 de dezembro de 2027. Segundo o Governo, a medida alcança cerca de 2,7 milhões de assalariados.',n_vigor(),G2,62,470),
 sl2(3,6,G,IV,GOLD,'Por dia e por ano','42,87 euros por dia','Quando o pagamento é diário, o valor é de 42,87 euros por dia. O decreto também prevê, para fins de comparação, um piso anual de 18.004 euros.',n_dia(),TERRA,62),
 slB(IV,G,TERRA,'Casos específicos','Temporários e empregados de hogar','Contratos temporários de até 120 dias com o mesmo empregador: 60,88 euros por jornada legal. Empregados de hogar pagos por hora: 10,06 euros por hora efetivamente trabalhada.',n_casos(),G,60,470),
 closing(1350,TERRA,IV,'#F3D79A','Fontes: BOE, Real Decreto 1013/2026 (BOE de 19/11/2026); La Moncloa, Consejo de Ministros de 17/11/2026. Consulta em 28/12/2026.',top=.09)]

# ---------- CULTURA: Salamanca (reel 1080x1920) ----------
def c_cover():
    g=sun_(850,150,60)
    g+=P('M0 560H1080V800H0Z',G2)
    # skyline: cathedral towers + dome
    g+=R(120,360,120,200,IV,0,GOLD,5)+P('M110 360L180 270L250 360Z',TERRA,GOLD,5)
    g+=R(300,300,130,260,IV,0,GOLD,5)+P('M290 300L365 190L440 300Z',TERRA,GOLD,5)
    g+=P('M470 560V400C470 300 650 300 650 400V560Z',IV,GOLD,5)+R(540,260,20,60,GOLD)+R(525,274,50,12,GOLD)
    g+=P('M505 330C520 270 600 270 615 330',st=GOLD,w=5)
    g+=R(690,330,120,230,IV,0,GOLD,5)+P('M680 330L750 250L820 330Z',TERRA,GOLD,5)
    g+=R(850,420,130,140,IV,0,GOLD,5)
    for x,w_ in [(150,60),(330,70),(720,60),(880,70)]:
        g+=P(f'M{x} 540V470C{x} 440 {x+w_} 440 {x+w_} 470V540Z',G,None)
    g+=P('M520 560V470C520 440 600 440 600 470V560Z',G)
    g+=tl(540,665,'CIDADE VELHA',34,GOLD,900,8)+tl(540,722,'SALAMANCA',58,IV,900,6)
    return g
def c_unesco():
    g=C(540,330,230,G,GOLD,8)+C(540,330,200,'none',IV,3)
    for i in range(24):
        a=i*math.pi/12
        g+=C(540+math.cos(a)*215,330+math.sin(a)*215,6,GOLD)
    g+=serif(540,350,'1988',120,GOLD)+tl(540,400,'PATRIMÔNIO MUNDIAL',24,IV,900,4)+tl(540,262,'INSCRIÇÃO',24,IV,900,6)
    for i,t in enumerate(['(i)','(ii)','(iv)']):
        x=330+i*210
        g+=C(x,640,56,GOLD,IV,5)+serif(x,656,t,44,G)
    g+=tl(540,745,'CRITÉRIOS',22,IV,900,6)
    return g
def c_hist():
    # left: ancient wall (3rd c. BC), right: open book (university)
    g=P('M60 700V440H110V400H150V440H210V400H250V440H300V700Z',SAND,IV,5)+''.join(R(80+i*70,520,30,60,TERRA,4) for i in range(3))+P('M60 460H300',st=G,w=3)
    g+=tl(180,330,'SÉC. III a.C.',34,GOLD,900,3)+tl(180,370,'cartagineses',26,IV,800,0)
    g+=P('M330 560H750',st=GOLD,w=6,extra='stroke-dasharray="4 16"')+P('M720 530L760 560L720 590',st=GOLD,w=8)
    book=P('M-170 -90C-90 -120 -30 -100 0 -70C30 -100 90 -120 170 -90V100C90 70 30 90 0 120C-30 90 -90 70 -170 100Z',IV,GOLD,7)+P('M0 -70V120',st=GOLD,w=5)+''.join(P(f'M{-140+0} {-50+k*34}H-30',st=G,w=5)+P(f'M30 {-50+k*34}H140',st=G,w=5) for k in range(3))
    g+=rr(850,520,1.15,book)+tl(850,330,'UNIVERSIDADE',34,GOLD,900,3)+tl(850,370,'entre as mais antigas da Europa',22,IV,800,0)
    return g
def c_plaza():
    g=R(60,420,960,300,IV,0,GOLD,6)
    # arcade top and bottom
    for i in range(8):
        x=90+i*115
        g+=P(f'M{x} 560V520C{x} 455 {x+80} 455 {x+80} 520V560Z',G)
    for i in range(8):
        x=90+i*115
        g+=P(f'M{x} 710V640C{x} 575 {x+80} 575 {x+80} 640V710Z',G)
    g+=P('M60 420L540 300L1020 420Z',TERRA,GOLD,6)+C(540,370,34,IV,GOLD,5)+P('M540 370V348M540 370L556 378',st=G,w=5)
    g+=R(60,720,960,24,GOLD)
    g+=''.join(person(150+i*130,770,GOLD if i%2 else SAND,.5) for i in range(7))
    g+=tl(540,150,'PLAZA MAYOR',44,GOLD,900,8)+tl(540,205,'galerias e arcadas',30,IV,800,1)
    return g
CC=[
 reel(G,GOLD,IV,title(f'Cidade Velha de {hl("Salamanca",GOLD)}',IV,230,100,900)+body('Patrimônio Mundial da UNESCO desde 1988.',IV,640,46,900)+full(c_cover(),800,820)),
 jr(G2,GOLD,IV,'Reconhecida pela UNESCO','A Cidade Velha de Salamanca foi inscrita na lista do Patrimônio Mundial em 1988, pelos critérios (i), (ii) e (iv). A zona protegida tem 50,78 hectares.',c_unesco(),by=480,ay=780),
 jr(TERRA,'#F3D79A',IV,'Uma universidade entre as mais antigas','Segundo a UNESCO, a cidade foi conquistada pelos cartagineses no século III a.C. Sua universidade, uma das mais antigas da Europa, teve o auge na idade de ouro de Salamanca.',c_hist(),by=500,ay=735),
 jr(G,GOLD,IV,'A Plaza Mayor','Com suas galerias e arcadas, a Plaza Mayor é descrita pela UNESCO como particularmente impressionante.',c_plaza(),by=480,ay=760),
 closing(1920,G2,IV,GOLD,'Fonte: UNESCO, Centro do Patrimônio Mundial, Old City of Salamanca (ref. 381rev). Consulta em 28/12/2026.',logo=460,serif_sz=88,top=.2)]

# ---------- IMIGRAÇÃO: Hoja 62 ----------
def card(x,y,s,rot=0):
    inner=R(-190,-120,380,240,IV,22,G,8)+R(-190,-120,380,50,G,22)+R(-190,-95,380,25,G)+tl(-60,-84,'TARJETA DE RESIDENCIA',18,GOLD,900,2)+R(-160,-40,110,130,SAND,10,G,4)+C(-105,0,28,G)+P('M-150 85C-150 40 -60 40 -60 85Z',G)+P('M-10 -20H150M-10 20H150M-10 60H100',st=G,w=8)
    inner+=''.join(star(-175+0,0,0,G) for _ in [0])
    return rr(x,y,s,inner,rot)
def ring_stars(x,y,r,c,sz=14):
    return ''.join(star(x+math.cos(i*math.pi/6-math.pi/2)*r,y+math.sin(i*math.pi/6-math.pi/2)*r,sz,c) for i in range(12))
def i_cover():
    g=ring_stars(300,250,170,GOLD,24)+card(300,250,.82,-4)
    g+=rr(790,250,1,R(-110,-150,220,300,G,16,GOLD,6)+C(0,-40,50,GOLD)+tl(0,-26,'EX',34,G,900,0)+tl(0,50,'19',54,GOLD,900,0)+tl(0,100,'FORMULÁRIO',18,IV,900,3)+tl(0,128,'OFICIAL',18,IV,900,3))
    g+=tl(540,470,'HOJA 62 · MINISTERIO DE INCLUSIÓN',22,IV,900,4)
    return g
def pass_(x,y,c,lab,rot=0,s=1):
    return rr(x,y,s,R(-85,-120,170,240,c,14,G,6)+C(0,-30,38,'none',IV,5)+P('M-38 -30H38M0 -68V8M-20 -62C-10 -40 -10 -20 -20 2M20 -62C10 -40 10 -20 20 2',st=IV,w=3)+tl(0,60,lab,26,IV,900,3)+R(-50,82,100,10,IV,5),rot)
def i_quem():
    g=pass_(250,215,G2,'UE',-6,1.05)+pass_(830,215,TERRA,'NÃO UE',6,1.05)
    g+=rr(540,215,1,R(-90,-34,100,68,'none',34,GOLD,12)+R(-10,-34,100,68,'none',34,GOLD,12))
    g+=tl(250,372,'CIDADÃO UE, EEE, SUÍÇA OU ESPANHOL',17,IV,900,1)+tl(830,372,'FAMILIAR',20,IV,900,3)
    g+=rr(540,465,1,R(-300,-34,600,68,G,34,GOLD,5)+tl(0,9,'MAIS DE 3 MESES NA ESPANHA',24,GOLD,900,2))
    return g
def i_req():
    g=''
    items=[(190,'TRABALHO','conta alheia ou própria'),(540,'RECURSOS','+ seguro de saúde'),(890,'ESTUDOS','matrícula + seguro')]
    for i,(x,a,b) in enumerate(items):
        g+=C(x,170,105,G2 if i!=1 else G,GOLD,6)
        if i==0: g+=rr(x,170,1,R(-52,-20,104,66,GOLD,8,IV,4)+R(-22,-42,44,24,'none',6,IV,5)+P('M-52 8H52',st=IV,w=4))
        if i==1: g+=rr(x,170,1,coin(-26,18,34)+P('M26 -52L58 -40V-4C58 24 40 40 26 48C12 40-6 24 -6 -4V-40Z',TERRA,IV,5)+P('M16 -4L24 6L40 -16',st=IV,w=6))
        if i==2: g+=rr(x,170,1,P('M0 -48L66 -16L0 16L-66 -16Z',GOLD,IV,5)+P('M-38 -2V30C-20 52 20 52 38 30V-2',st=IV,w=6)+P('M66 -16V30',st=IV,w=5)+C(66,36,7,IV))
        g+=tl(x,340,a,30,IV,900,3)+tl(x,376,b,22,SAND,700,0)
    g+=P('M190 290V300M540 290V300M890 290V300',st=GOLD,w=4)
    g+=rr(540,445,1,R(-330,-30,660,60,G,30,GOLD,4)+tl(0,8,'UMA DAS TRÊS CONDIÇÕES DO CIDADÃO DA UE',20,GOLD,900,2))
    return g
def i_par():
    g=P('M540 90V160M300 160H780M300 160V220M780 160V220M540 160V220',st=IV,w=6)
    # couple rings at top
    g+=rr(540,70,1,R(-52,-30,60,60,'none',30,GOLD,9)+R(-8,-30,60,60,'none',30,GOLD,9))
    nodes=[(300,265,'FILHOS','menores de 21 ou a cargo',G2),(540,265,'ASCENDENTES','a cargo',TERRA),(780,265,'OUTROS','a cargo ou 24 meses de convivência',G2)]
    for x,_y,a,b,c in nodes:
        g+=C(x,262,64,c,GOLD,5)+person(x,282,IV,.75)
        g+=tl(x,372,a,24,IV,900,3)+tl(x,402,b,18,SAND,700,0)
    g+=tl(540,28,'CÔNJUGE OU PARCEIRO REGISTRADO',20,GOLD,900,3)
    g+=rr(540,450,1,R(-330,-28,660,56,G,28,GOLD,4)+tl(0,8,'PARCEIRO NÃO REGISTRADO: UM ANO CONTÍNUO DE CONVIVÊNCIA',17,GOLD,900,1))
    return rr(0,34,1,g)
def i_pedir():
    h=470
    g=R(60,60,520,330,IV,0,G,7)+R(60,60,520,70,G)+tl(320,108,'OFICINA DE EXTRANJERÍA',24,GOLD,900,3)
    g+=R(110,170,160,120,SAND,6,G,4)+R(300,170,220,120,SAND,6,G,4)+C(190,200,16,G)+P('M160 270C160 230 220 230 220 270Z',G)+R(80,300,460,34,GOLD,0,G,5)
    g+=P('M110 350H520',st=G,w=5)
    g+=tl(320,372,'OU COMISARÍA DE POLICÍA',20,G,900,3)
    # stamp + form
    g+=rr(800,200,1,R(-120,-130,240,300,IV,14,G,6)+tl(0,-70,'EX-19',48,TERRA,900,2)+tl(0,-34,'(ou EX-24)',22,G,800,1)+P('M-80 0H80M-80 36H80M-80 72H40',st=G,w=6))
    g+=rr(860,330,1,R(-70,-14,140,28,TERRA,6,G,4)+R(-34,-60,68,48,TERRA,10,G,4)+tl(0,8,'SELO',16,IV,900,3))
    g+=tl(800,440,'PRESENCIAL',22,G,900,5)
    return g
def i_prazos():
    g=rr(230,200,1,R(-130,-120,260,240,IV,18,G,6)+R(-130,-120,260,56,G,18)+R(-130,-90,260,26,G)+tl(0,-82,'3 MESES',28,GOLD,900,4)+serif(0,48,'3',130,TERRA)+tl(0,92,'PARA PEDIR',20,G,900,4))
    g+=rr(620,200,.9,R(-190,-110,380,220,IV,22,G,6)+R(-190,-110,380,44,G,22)+R(-190,-86,380,20,G)+tl(0,-78,'TARJETA',16,GOLD,900,4)+C(-120,10,30,SAND,G,4)+P('M-110 80H100M-110 50H100',st=G,w=6)+serif(80,10,'5',80,TERRA)+tl(80,44,'ANOS',18,G,900,3))
    g+=P('M370 200H400',st=IV,w=6,extra='stroke-dasharray="3 10"')
    g+=rr(540,450,1,R(-290,-38,580,76,G,38,GOLD,5)+tl(0,-2,'EMISSÃO EM ATÉ 3 MESES, SEGUNDO A FICHA',20,GOLD,900,2)+tl(0,22,'TAXA: MODELO 790 · CÓDIGO 052',18,IV,800,3))
    return g
IM=[
 page(1350,SAND,f"""{bracket(TERRA)}{kick('Imigração · Família da UE',TERRA)}
 {title(f'Familiar de cidadão da UE: {hl("cartão de residência",TERRA)}',G,165,70,920)}
 {body('Quem pode pedir, quais documentos e quais prazos, segundo a Hoja 62 do Ministério de Inclusão.',G,440,36,900)}
 <div class=abs style="left:0;top:690px;width:1080px;height:660px;background:{G};clip-path:polygon(0 0,100% 6%,100% 100%,0 100%)"></div>{full(i_cover(),520,740)}{foot(IV)}{swipe(IV,1262)}"""),
 sl2(1,6,IV,G,TERRA,'Quem pode pedir','Familiares que não são da UE','Podem pedir familiares de cidadão espanhol, da UE, do EEE ou da Suíça que não tenham essa nacionalidade, o acompanhem ou se reúnam com ele e residam na Espanha por mais de três meses.',i_quem(),G,58),
 slB(G,IV,GOLD,'Condição do cidadão da UE','Trabalho, recursos ou estudos','O cidadão da UE deve trabalhar na Espanha, por conta alheia ou própria, ou ter recursos suficientes e seguro de saúde, ou ser estudante matriculado com seguro de saúde.',i_req(),G2,60,500),
 slB(TERRA,IV,'#F3D79A','Parentesco','Quem conta como familiar','Cônjuge, parceiro registrado, descendentes (menores de 21 anos, incapazes ou a cargo), ascendentes e outros membros a cargo. Parceiro não registrado: um ano contínuo de convivência, salvo filhos em comum.',i_par(),G,62,560),
 slB(IV,G,TERRA,'Como pedir','Pedido presencial','Pedido pessoal, na Oficina de Extranjería da província ou na Comisaría de Policía, com o formulário EX-19 (ou EX-24). Documentos estrangeiros: tradução juramentada e legalização ou apostila.',i_pedir(),TERRA,70,470),
 sl2(5,6,G,IV,GOLD,'Prazos e validade','O que a ficha oficial prevê','Pedido em até três meses da entrada na Espanha. A ficha prevê a emissão do cartão em três meses, com validade de cinco anos. Taxa pelo modelo 790, código 052.',i_prazos(),TERRA,60),
 closing(1350,G2,IV,GOLD,'Fonte: Ministerio de Inclusión, Hoja 62 (atualizada em maio de 2025). Consulta em 28/12/2026.',top=.09)]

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
