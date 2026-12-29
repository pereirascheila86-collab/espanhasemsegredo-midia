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
# ================= 29/12/2026 =================
def pin(x,y,c,s=1,inner=IV):
    return rr(x,y,s,P('M0 70L-56 -22A64 64 0 1 1 56 -22Z',c,G,6)+C(0,-58,24,inner,G,4))
def starring(x,y,r,c,sz=9,n=12): return ''.join(star(x+math.cos(i*2*math.pi/n-math.pi/2)*r,y+math.sin(i*2*math.pi/n-math.pi/2)*r,sz,c) for i in range(n))
# ---------- NOTÍCIA: pensões 2027 ----------
def n_cover():
    g=sun_(900,120,46)
    g+=R(60,430,960,10,GOLD,5)
    g+=R(180,330,430,24,TERRA,6,IV,4)+R(190,262,410,18,TERRA,6,IV,4)+R(205,354,16,76,IV)+R(560,354,16,76,IV)+R(190,262,12,92,IV)+R(588,262,12,92,IV)
    g+=person(300,318,SAND,1.0)+person(460,318,IV,1.0)
    g+=P('M520 330C520 300 556 300 556 330V400',st=GOLD,w=8)
    g+=rr(830,330,1,C(0,0,118,GOLD,IV,6)+serif(0,-2,'+3,5%',74,G)+tl(0,44,'PENSÕES 2027',20,G,900,3))
    return g
def n_geral():
    g=''
    for i in range(4):
        x=110+i*190; h=90+i*80
        g+=R(x,500-h,190,h,IV if i%2==0 else SAND,0,G,6)
    g+=P('M110 500H1010',st=G,w=8)
    g+=person(790,108,GOLD,1.15)
    g+=P('M140 260C300 250 560 190 820 80M770 70L830 78L806 132',st=GOLD,w=12)
    g+=rr(300,250,1,R(-104,-44,208,88,G,44,GOLD,6)+serif(0,16,'3,5%',56,GOLD))
    return g
def n_min():
    g=P('M130 360H950',st=IV,w=6)
    g+=R(250,360-160,200,160,GOLD,10,IV,5)+serif(350,360-62,'8,8%',60,G)
    g+=R(630,360-270,200,270,IV,10,GOLD,5)+serif(730,360-110,'14,2%',60,G)
    g+=tl(350,404,'PENSÕES MÍNIMAS',20,IV,900,2)+tl(730,402,'COM CÔNJUGE A CARGO',19,IV,900,2)+tl(730,428,'E VIÚVAS COM ENCARGOS',19,IV,900,2)
    g+=P('M130 360V40',st=IV,w=3,extra='stroke-dasharray="4 12"')
    g+=star(730,60,22,GOLD)+star(350,150,16,SAND)
    return g
def n_num():
    g=''
    for r in range(3):
        for c in range(9):
            x=105+c*108; y=170+r*115
            g+=person(x,y,GOLD if (r*9+c)%4==0 else IV,.62)
    g+=rr(540,500,1,R(-300,-50,600,100,G,50,GOLD,6)+serif(-70,18,'12,8',64,GOLD)+tl(150,6,'MILHÕES DE',22,IV,900,3)+tl(150,34,'PENSÕES',22,IV,900,3))
    return g
def n_norma():
    doc=R(-130,-190,260,340,IV,14,G,7)+R(-130,-190,260,64,G,14)+R(-130,-160,260,34,G)+serif(0,-138,'BOE',48,GOLD)+P('M-86 -80H86M-86 -44H86M-86 -8H86M-86 28H30',st=G,w=7)+C(70,100,38,GOLD,G,5)+star(70,100,24,G)+P('M52 134L42 178L70 160L98 178L88 134',TERRA,G,4)
    g=rr(270,250,1.0,doc,-4)
    g+=R(520,330,500,10,G,5)
    sun=''.join(P(f'M{math.cos(a)*100:.0f} {-math.sin(a)*100:.0f}L{math.cos(a)*150:.0f} {-math.sin(a)*150:.0f}',st=TERRA,w=9) for a in [i*math.pi/6 for i in range(1,6)])
    g+=rr(770,330,1,P('M-85 0A85 85 0 0 1 85 0Z',TERRA,G,6)+sun)
    g+=serif(770,410,'2027',66,G)
    g+=tl(770,448,'EM VIGOR EM 1º DE JANEIRO',21,G,900,3)
    return g
NT=[
 page(1350,IV,f"""{bracket(TERRA)}{kick('Notícia · Pensões',TERRA)}
 {title(f'Pensões em 2027: aumento geral de {hl("3,5%",TERRA)}',G,165,72,920)}
 {body('O que prevê o Real Decreto-ley aprovado pelo Governo, em vigor a partir de 1º de janeiro de 2027. Consulta em 29/12/2026.',G,445,34,900)}
 <div class=abs style="left:0;top:690px;width:1080px;height:660px;background:{G};clip-path:polygon(0 6%,100% 0,100% 100%,0 100%)"></div>{full(n_cover(),520,740)}{foot(IV)}{swipe(IV,1262)}"""),
 sl2(1,6,G,IV,GOLD,'Reajuste geral','3,5% nas pensões contributivas','Alta geral de 3,5% nas pensões contributivas da Seguridade Social e das Clases Pasivas do Estado, a partir de 1º de janeiro de 2027.',n_geral(),TERRA,62),
 slB(SAND,G,TERRA,'Pensões mínimas','Mínimas sobem de 8,8% a 14,2%','Segundo o Ministério de Inclusão, as pensões mínimas sobem cerca de 8,8%. O aumento chega a 14,2% nas pensões com cônjuge a cargo e nas viúvas com encargos familiares.',n_min(),G2,62,470),
 sl2(3,6,TERRA,IV,'#F3D79A','Alcance','Cerca de 12,8 milhões de pensões','Segundo o Ministério de Inclusão, cerca de 12,8 milhões de pensões são revalorizadas com a medida.',n_num(),G,62),
 slB(IV,G,TERRA,'A norma','Real Decreto-ley, em vigor em 1º de janeiro','O Conselho de Ministros aprovou o decreto-lei em 15/12/2026, publicado no BOE de 16/12. Segundo La Moncloa, em 17/12 ele ainda dependia de convalidação pelo Congresso.',n_norma(),SAND,60,470),
 closing(1350,G,IV,GOLD,'Fontes: La Moncloa, nota do Ministério de Inclusão (17/12/2026); Ministério de Inclusão, Seguridade Social e Migrações. Consulta em 29/12/2026.',top=.09)]

# ---------- CULTURA: El Escorial ----------
def c_cover():
    g=P('M0 470L150 330L260 410L420 250L560 380L700 270L860 400L1000 330L1080 400V800H0Z',G2)
    g+=R(0,620,1080,180,G)
    # towers at corners
    for x in (110,850):
        g+=R(x,360,120,300,IV,0,G,5)+P(f'M{x-12} 360L{x+60} 250L{x+132} 360Z',G2,G,5)+C(x+60,238,12,GOLD)+R(x+34,430,18,36,G)+R(x+68,430,18,36,G)
    g+=R(230,470,620,190,IV,0,G,5)
    for r in range(3):
        for c in range(14):
            g+=R(250+c*43,490+r*52,18,28,G,3)
    # church
    g+=R(410,340,260,320,SAND,0,G,5)+P('M410 340H670L540 250Z',IV,G,5)
    g+=P('M440 340C440 250 640 250 640 340Z',TERRA,G,5)+R(528,196,24,64,GOLD)+R(512,210,56,12,GOLD)
    g+=P('M500 660V540C500 500 580 500 580 540V660Z',G)
    for x in (440,600): g+=R(x,380,40,70,G,20)
    g+=R(60,660,960,12,GOLD,4)
    g+=tl(540,740,'SAN LORENZO DE EL ESCORIAL · MADRI',26,GOLD,900,5)
    return g
def c_unesco():
    g=P('M180 700V230C180 90 900 90 900 230V700Z',G2,GOLD,8)+P('M215 700V232C215 125 865 125 865 232V700Z','none',IV,3)
    g+=tl(540,200,'INSCRIÇÃO',24,IV,900,8)+serif(540,330,'1984',130,GOLD)+tl(540,380,'PATRIMÔNIO MUNDIAL',24,IV,900,4)
    for i,(a,b) in enumerate([('(i)','OBRA-PRIMA DO GÊNIO CRIATIVO'),('(ii)','INTERCÂMBIO DE VALORES HUMANOS'),('(vi)','LIGADO A GRANDES PERSONAGENS')]):
        y=450+i*78
        g+=R(250,y,580,62,G,31,GOLD,4)+C(285,y+31,24,GOLD)+serif(285,y+42,a,26,G)+tL(325,y+38,b,22,IV,900,1)
    return g
def c_hist():
    crown=R(-120,10,240,50,GOLD,6,G,6)+P('M-120 10L-130 -90L-62 -30L0 -120L62 -30L130 -90L120 10Z',GOLD,G,6)+''.join(C(x,y,12,TERRA,G,4) for x,y in [(-130,-100),(0,-132),(130,-100)])+''.join(C(x,35,9,IV,G,3) for x in (-80,0,80))
    g=rr(270,300,1.15,crown)
    grill=R(-110,-150,220,260,'none',14,GOLD,10)+''.join(P(f'M{x} -150V110',st=GOLD,w=9) for x in (-66,-22,22,66))+R(-18,110,36,150,GOLD,10)+C(0,278,20,GOLD)
    g+=rr(810,260,1.0,grill,18)
    g+=P('M390 330H600',st=G,w=5,extra='stroke-dasharray="3 14"')
    g+=serif(540,400,'1563',70,TERRA)
    g+=tl(270,520,'FILIPE II',34,GOLD,900,6)+tl(810,590,'TRAÇADO EM GRELHA',26,GOLD,900,4)
    g+=P('M130 650H950',st=G,w=3)+tl(540,720,'MONUMENTO VOTIVO E PANTEÃO REAL',24,G,900,5)
    return g
def c_arch():
    g=R(110,80,860,520,'none',8,GOLD,7)
    k=0
    for r in range(3):
        for c in range(4):
            x=160+c*205; y=130+r*155
            if (r,c)==(1,1) or (r,c)==(1,2):
                if (r,c)==(1,1): g+=R(x,y,410,125,TERRA,6,IV,5)+tl(x+205,y+74,'IGREJA',26,IV,900,6)
                continue
            g+=R(x,y,180,125,G2,6,IV,4)+R(x+40,y+30,100,65,'none',2,GOLD,3); k+=1
    g+=tl(540,640,'ONZE PÁTIOS PRINCIPAIS',26,GOLD,900,5)
    g+=tl(270,712,'TOLEDO',30,IV,900,6)+P('M370 704H500M470 686L502 704L470 722',st=GOLD,w=7)+tl(790,712,'HERRERA',30,IV,900,6)
    return g
CC=[
 reel(TERRA,'#F3D79A',IV,title(f'O Monastério de {hl("El Escorial",G)}',IV,230,100,900)+body('Patrimônio Mundial da UNESCO desde 1984.',IV,640,46,900)+full(c_cover(),800,820)),
 jr(G,GOLD,IV,'Reconhecido pela UNESCO','O Monastério e Sítio de El Escorial, em Madri, foi inscrito em 1984 pelos critérios (i), (ii) e (vi). A zona central tem 94,11 hectares.',c_unesco(),by=480,ay=800),
 jr(SAND,TERRA,G,'Filipe II e a grelha','Segundo a UNESCO, Filipe II o fundou em 1563 como monumento votivo e panteão real. Diz-se que o traçado em grelha lembra o martírio de São Lourenço.',c_hist(),by=480,ay=820),
 jr(G2,GOLD,IV,'Arquitetura que fez escola','Juan Bautista de Toledo o projetou e Juan de Herrera o concluiu. Monastério, igreja, palácio, escola, seminário e biblioteca real se organizam em torno de onze pátios.',c_arch(),by=480,ay=830),
 closing(1920,G,IV,GOLD,'Fonte: UNESCO, Centro do Patrimônio Mundial, Monasterio y sitio de El Escorial en Madrid (ref. 318). Consulta em 29/12/2026.',logo=460,serif_sz=88,top=.2)]

# ---------- IMIGRAÇÃO: Hoja 51 ----------
def ldcard(x,y,s,rot=0):
    return rr(x,y,s,R(-170,-105,340,210,G2,20,GOLD,7)+starring(-95,0,52,GOLD,10)+C(-95,0,36,G,GOLD,4)+tl(-95,8,'LD',26,GOLD,900,1)+tL(-10,-30,'RESIDENTE DE',17,IV,900,2)+tL(-10,-6,'LONGA DURAÇÃO',17,IV,900,2)+P('M-10 24H140M-10 52H100',st=IV,w=6),rot)
def i_cover():
    g=P('M240 250Q540 20 840 250',st=GOLD,w=6,extra='stroke-dasharray="3 16"')+P('M806 214L842 252L790 262',st=GOLD,w=8)
    g+=pin(240,260,IV,1.0,G2)+pin(840,260,GOLD,1.0,TERRA)
    g+=ldcard(540,130,.62,-4)
    g+=tl(240,370,'OUTRO PAÍS DA UE',22,IV,900,4)+tl(840,370,'ESPANHA',22,GOLD,900,6)
    g+=rr(540,450,1,R(-300,-34,600,68,TERRA,34,GOLD,5)+tl(0,9,'HOJA 51 · MINISTERIO DE INCLUSIÓN',22,IV,900,3))
    return g
def i_quem():
    g=person(210,290,IV,2.0)+ldcard(330,400,.55,-6)
    g+=tl(230,525,'JÁ É RESIDENTE LD-UE',20,IV,900,3)
    for i,t in enumerate(['UE','EEE','SUÍÇA']):
        y=120+i*120
        g+=R(620,y-40,340,80,IV,40,G,5)+cross(668,y,28)+tL(715,y+11,t,34,G,900,2)
    g+=tl(790,66,'NÃO PODE SER CIDADÃO DE',17,IV,900,2)
    return g
def i_req():
    g=R(220,40,640,410,IV,20,G,7)+R(220,40,640,66,G,20)+R(220,80,640,26,G)+tl(540,86,'CONDIÇÕES',24,GOLD,900,6)
    for i,t in enumerate(['LONGA DURAÇÃO-UE EM OUTRO PAÍS','MEIOS E ALOJAMENTO OU TRABALHO','TAXA PAGA']):
        y=170+i*100
        g+=check(290,y,30,G,IV)+tL(345,y+8,t,21,G,900,1)+P(f'M260 {y+50}H830',st=SAND,w=3)
    return g
def i_doc():
    g=''
    for i,(t,rot,x,c) in enumerate([('PASSAPORTE',-12,260,IV),('EX-11',-3,470,SAND),('TAXA 790',7,680,IV),('TRADUÇÃO',14,880,SAND)]):
        g+=rr(x,230,1,R(-95,-140,190,280,c,12,G,6)+R(-95,-140,190,50,TERRA,12)+R(-95,-110,190,20,TERRA)+tl(0,-104,t,26,IV,900,2)+P('M-60 -50H60M-60 -14H60M-60 22H60M-60 58H20',st=G,w=6),rot)
    g+=rr(540,345,1,C(0,0,56,GOLD,G,6)+tl(0,-6,'APOSTILA',20,G,900,1)+tl(0,20,'OU LEGAL.',18,G,900,1))
    g+=tl(540,440,'TRADUÇÃO POR TRADUTOR JURAMENTADO',20,G,900,3)
    return g
def i_onde():
    bld=lambda x,lab,sub: rr(x,260,1,P('M-110 -90L0 -160L110 -90Z',IV,G,6)+R(-100,-90,200,20,TERRA)+''.join(R(-90+i*45,-70,22,170,IV,0,G,4) for i in range(4))+R(-120,100,240,26,IV,0,G,5))+tl(x,420,lab,20,IV,900,2)+tl(x,448,sub,17,SAND,800,1)
    g=bld(190,'OFICINA DE EXTRANJERÍA','NA ESPANHA')
    g+=rr(540,255,1.0,R(-150,-100,300,190,IV,12,G,6)+R(-130,-80,260,150,G2,6)+P('M-90 -30H90M-90 8H90M-90 46H30',st=GOLD,w=7)+R(-190,90,380,26,IV,12,G,5)+tl(0,-52,'MERCURIO',22,GOLD,900,4))+tl(540,420,'PEDIDO TELEMÁTICO',20,IV,900,2)+tl(540,448,'NA ESPANHA',17,SAND,800,1)
    g+=rr(890,260,1,P('M-110 -60H110L96 -90H-96Z',GOLD,G,5)+R(-100,-60,200,160,IV,0,G,5)+P('M-30 100V20C-30-14 30-14 30 20V100Z',G)+star(0,-120,22,GOLD)+P('M0 -90V-142',st=G,w=5))+tl(890,420,'CONSULADO ESPANHOL',20,IV,900,2)+tl(890,448,'SE ESTIVER FORA',17,SAND,800,1)
    return g
def i_prazos():
    g=''
    tiles=[(150,'2','MESES','RESOLUÇÃO PREVISTA',TERRA),(400,'10','DIAS ÚTEIS','PARA PAGAR A TAXA',G2),(650,'1','MÊS','PARA PEDIR A TIE',TERRA),(900,'5','ANOS','VALIDADE DA TIE',G2)]
    for x,n,u,l,c in tiles:
        g+=C(x,150,100,c,GOLD,6)+serif(x,176,n,96,GOLD)+tl(x,222,u,16,IV,900,1)+tl(x,300,l,17,IV,900,1)
    g+=rr(540,400,1,R(-340,-34,680,68,G,34,GOLD,5)+tl(0,7,'ENTRAR NA ESPANHA EM ATÉ 3 MESES, SE CONCEDIDA',17,GOLD,900,1))
    return g
IM=[
 page(1350,TERRA,f"""{bracket('#F3D79A')}{kick('Imigração · Residente da UE','#F3D79A')}
 {title(f'Residente de longa duração na UE? {hl("Veja o pedido na Espanha",G)}',IV,165,66,920)}
 {body('O que diz a Hoja 51 do Ministério de Inclusão sobre quem pode pedir, documentos e prazos.',IV,470,34,900)}
 <div class=abs style="left:0;top:690px;width:1080px;height:660px;background:{G};clip-path:polygon(0 0,100% 6%,100% 100%,0 100%)"></div>{full(i_cover(),520,740)}{foot(IV)}{swipe(IV,1262)}"""),
 sl2(1,7,SAND,G,TERRA,'Quem pode pedir','Residentes de longa duração-UE','Pessoa estrangeira que já tenha autorização de residência de longa duração-UE concedida por outro Estado-membro. Não pode ser cidadã da UE, do EEE ou da Suíça.',i_quem(),G,58),
 slB(G,IV,GOLD,'Requisitos','Meios de vida ou trabalho','Além da autorização, é preciso ter meios econômicos e alojamento, ou cumprir os requisitos de trabalho por conta alheia ou própria, ou ser exceptuado dela. A taxa deve ser paga.',i_req(),G2,62,500),
 slB(IV,G,TERRA,'Documentos','Documentos principais','Formulário EX-11, comprovante de residência de longa duração-UE, passaporte completo e comprovante da taxa. Sem atividade lucrativa: meios equivalentes a 400% do IPREM mensal e seguro de saúde.',i_doc(),TERRA,70,470),
 sl2(4,7,G2,IV,GOLD,'Onde e quando','Como apresentar o pedido','Na Espanha: Oficina de Extranjería ou Mercurio (telemático), em até três meses da entrada. De fora: consulado espanhol do lugar de residência anterior na UE, antes de entrar.',i_onde(),TERRA,60),
 slB(SAND,G,TERRA,'Prazos e taxa','O que a ficha oficial prevê','A ficha oficial prevê dois meses para resolver. Taxa: modelo 790, código 052, paga em dez dias úteis após a admissão. A TIE, válida por cinco anos, é pedida em um mês.',i_prazos(),G,62,470),
 closing(1350,IV,G,TERRA,'Fonte: Ministerio de Inclusión, Hoja 51 (atualizada em maio de 2025). Consulta em 29/12/2026.',top=.09)]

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
