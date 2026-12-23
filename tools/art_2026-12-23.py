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
def chip(x,y,t,fs,bg,fg,st=GOLD,pad=26,cw=0.62):
    w=int(len(t)*fs*cw+pad*2)
    return R(x-w/2,y-fs,w,fs*2,bg,fs,st,4)+T(x,y+fs*.36,t,fs,fg,'Inter',800,1),w


# ===================== NOTÍCIA: Ceuta, fim da Situação de Interesse =====================
def torre(x,y,s,c=IV):
    g=R(-40,-120,80,120,c,4,G,6)+''.join(R(-40+k*30,-140,20,24,c,2,G,5) for k in range(3))+R(-14,-60,28,60,G,14)+R(-8,-96,16,22,G,3)
    return rr(x,y,s,g)
def escudo(x,y,s,fillc=G2,acc=GOLD):
    return rr(x,y,s,P('M0 -80L64 -52V6Q64 52 0 84Q-64 52 -64 6V-52Z',fillc,acc,8)+star(0,-4,30,acc))
def barco(x,y,s):
    return rr(x,y,s,P('M-110 0H110L84 46H-84Z',TERRA,G,6)+R(-60,-46,100,46,IV,6,G,5)+''.join(R(-48+k*28,-34,18,18,SAND,3,G,3) for k in range(3))+R(52,-36,28,36,GOLD,4,G,5)+P('M-130 62Q-90 40 -50 62T30 62T110 62',st=SAND,w=6))
def chave(x,y,s,c=GOLD,rot=0):
    return rr(x,y,s,C(-70,0,40,'none',c,16)+P('M-30 0H110M70 0V34M100 0V26',st=c,w=16),rot)
def n_cover():
    g=R(0,0,1080,520,G2)+star(120,70,14,GOLD)+star(560,50,10,GOLD)+star(960,60,13,GOLD)
    g+=sun_(880,130,44)
    g+=R(0,330,1080,190,G)+P('M0 330H1080',st=GOLD,w=6)+waves(372,SAND,3,40,5,0,1080)
    g+=P('M560 340C640 260 700 190 800 176C880 190 930 270 1010 340Z',SAND,G,7)+torre(800,200,1.2)+torre(900,280,.7,IV)
    g+=barco(300,420,1.15)
    g+=calendar(190,170,1.15,TERRA,'31')+tx(190,170-72*1.15+10,'DEZ',27,IV,900,5)
    return g
def n_2():
    g=R(380,500,320,26,G,8)+P('M390 500H690L664 300H416Z',IV,G,7)+R(404,282,272,26,GOLD,8,G,6)
    g+=serif(540,430,'21/12',96,G)+tx(540,474,'ANÚNCIO',24,TERRA,900,5)
    g+=P('M540 282V200',st=SAND,w=10)+R(520,106,40,92,GOLD,20,G,6)+P('M498 142Q498 214 540 214Q582 214 582 142',st=IV,w=8)
    for k,r in enumerate((54,90,126)):
        g+=P(f'M{540-r} 150A{r} {r} 0 0 1 {540-r} 150',st=GOLD,w=0)
        g+=P(f'M{540-r*.9:.0f} {150-r*.45:.0f}Q{540-r*1.15:.0f} 150 {540-r*.9:.0f} {150+r*.45:.0f}',st=IV,w=6,extra=f'opacity="{1-k*.28}"')
        g+=P(f'M{540+r*.9:.0f} {150-r*.45:.0f}Q{540+r*1.15:.0f} 150 {540+r*.9:.0f} {150+r*.45:.0f}',st=IV,w=6,extra=f'opacity="{1-k*.28}"')
    g+=R(60,300,250,150,IV,18,GOLD,6)+tx(185,360,'14.º COMITÊ',28,G,900,3)+tx(185,396,'DE SITUAÇÃO',28,TERRA,900,3)
    g+=escudo(890,370,1.5,G,GOLD)+tx(890,520,'SEGURANÇA NACIONAL',22,IV,900,3)
    return g
def n_3():
    g=R(0,0,1080,520,G2)
    g+=P('M80 290H1000',st=IV,w=8)+''.join(P(f'M{x} 274V306',st=IV,w=5) for x in range(120,640,60))
    g+=P('M640 290H980',st=SAND,w=8,extra='stroke-dasharray="6 18"')
    g+=P('M610 160V420',st=GOLD,w=12)+C(610,290,70,GOLD,IV,8)+serif(610,278,'31',64,G)+tx(610,320,'DEZ',24,G,900,4)
    g+=cross(800,290,50)+tx(800,380,'SEM',24,SAND,900,4)+tx(800,410,'PRORROGAÇÃO',24,SAND,900,4)
    g+=tx(320,230,'EM VIGOR',26,GOLD,900,5)+P('M120 400H600',st=TERRA,w=18)+P('M586 376L610 400L586 424',st=TERRA,w=12)
    g+=escudo(180,170,.7,G,GOLD)
    return g
def n_4():
    g=R(0,0,1080,520,G)
    g+=escudo(190,250,1.3,G2,SAND)+tx(190,380,'SITUAÇÃO ESPECIAL',22,SAND,900,3)
    g+=chave(540,230,1.2,GOLD)+P('M420 300H660M636 278L662 300L636 322',st=IV,w=9)
    for k,(bx,hh) in enumerate([(780,150),(880,190),(980,150)]):
        g+=R(bx-42,330-hh,84,hh,IV,6,G,6)+''.join(R(bx-26+(j%2)*30,336-hh+(j//2)*38+14,20,24,SAND,3,G,3) for j in range(4))+R(bx-12,290,24,40,G2,10)
    g+=P('M730 332H1030',st=GOLD,w=8)
    g+=tx(880,400,'ADMINISTRAÇÕES',24,IV,900,3)+tx(880,432,'E ÁREAS RESPECTIVAS',22,GOLD,900,2)
    g+=calendar(540,430,.55,TERRA,'01')+tx(540,430-72*.55+6,'JAN',16,IV,900,3)
    return g
def n_5():
    g=R(0,0,1080,520,TERRA)
    g+=P('M290 400A250 250 0 0 1 790 400',st=IV,w=44,extra='opacity=".35"')
    g+=P('M290 400A250 250 0 0 1 '+f'{540+250*math.cos(math.radians(333)):.0f} {400+250*math.sin(math.radians(333)):.0f}',st=GOLD,w=44)
    g+=serif(540,388,'85%',130,IV)+tx(540,448,'DOS OBJETIVOS',26,IV,900,5)
    g+=''.join(P(f'M{540+290*math.cos(math.radians(a)):.0f} {400+290*math.sin(math.radians(a)):.0f}L{540+316*math.cos(math.radians(a)):.0f} {400+316*math.sin(math.radians(a)):.0f}',st=SAND,w=5) for a in range(180,361,36))
    g+=star(130,90,14,GOLD)+star(960,100,12,GOLD)
    g+=tx(540,490,'SEGUNDO O GOVERNO',22,SAND,900,4)
    return g
NT=[
 page(1350,IV,f"""{bracket(TERRA)}{kick('Notícia · Ceuta',TERRA)}
 {title(f'Ceuta: a Situação de Interesse para a Segurança Nacional {hl("termina em 31 de dezembro",TERRA)}',G,165,64,920)}
 {body('O que o Governo anunciou em 21/12.',G,490,36,900)}
 <div class=abs style="left:0;top:600px;width:1080px;height:640px;background:{G2};clip-path:polygon(0 6%,100% 0,100% 94%,0 100%)"></div>{full(n_cover(),520,650)}{foot(G)}{swipe(G,1262)}"""),
 sl2(1,6,G,IV,GOLD,'O anúncio','Anúncio de 21 de dezembro','O ministro Ángel Víctor Torres anunciou o fim do dispositivo, após o 14.º Comitê de Situação e o Conselho de Segurança Nacional, segundo a RTVCE.',n_2(),G2,66),
 slB(SAND,G,TERRA,'Sem prorrogação','Sem antecipar nem prorrogar','O fim ocorre em 31 de dezembro, sem necessidade de antecipar nem prorrogar a vigência, segundo a RTVCE. A situação foi ativada em agosto, após a entrada massiva de 30 e 31 de julho.',n_3(),G2,66,500),
 sl2(3,6,TERRA,IV,SAND,'Depois do fim','A partir de 1º de janeiro','A responsabilidade passa às diferentes administrações e às suas respectivas áreas, e a gestão volta a ser ordinária, segundo as notícias consultadas.',n_4(),G,66),
 slB(IV,G,TERRA,'Balanço','O balanço do Governo','Segundo o ministro, o plano estatal foi executado em mais de 85%. As notícias consultadas não mencionam mudança em regras de autorização de residência.',n_5(),TERRA,66,520),
 closing(1350,G,IV,GOLD,'Fontes: RTVCE (21/12/2026) e El Periódico de Ceuta (22/12/2026).<br>Consulta em 23/12/2026.',top=.09)]

# ===================== IMIGRAÇÃO: taxas de extranjería =====================
def etiqueta(x,y,s,c,t,fs=40,rot=0):
    return rr(x,y,s,P('M-90 -50H70L120 0L70 50H-90Z',c,G,7)+C(86,0,9,G)+tx(-12,fs*.36,t,fs,G if c!=G else IV,900,2),rot)
def i_cover():
    g=R(0,0,1080,560,G2)+star(100,70,14,GOLD)+star(990,90,12,GOLD)
    g+=R(0,470,1080,90,G)+P('M60 50H1020',st=GOLD,w=6)
    for x,y,c,t,rot in [(250,300,TERRA,'€',-10),(540,330,SAND,'TIE',6),(830,290,GOLD,'€',12)]:
        g+=P(f'M{x+60} 50V{y-70}',st=GOLD,w=4)
        g+=etiqueta(x,y+10,1.8,c,t,44 if t=='TIE' else 56,rot)
    return g
def i_2():
    g=R(260,30,560,500,IV,20,GOLD,8)+R(260,30,560,92,TERRA,20)+R(260,70,560,52,TERRA)
    g+=tx(540,92,'BOLETÍN OFICIAL DEL ESTADO',27,IV,900,4)
    g+=serif(540,200,'Orden PJC/617/2025',50,G)+P('M330 224H750',st=GOLD,w=5)
    g+=''.join(P(f'M330 {262+k*34}H{750-(k%3)*70}',st=G,w=6,extra='opacity=".3"') for k in range(5))
    g+=rr(660,470,1,R(-100,-44,200,88,GOLD,14,G,6)+tx(0,-8,'BOE',26,G,900,5)+tx(0,26,'16/06/2025',30,G,900,1),-6)
    g+=rr(150,300,1,cross(0,0,64)+tx(0,104,'EXCETO',22,IV,900,3)+tx(0,132,'VISTOS',22,IV,900,3))
    g+=star(960,110,14,GOLD)+star(120,100,12,GOLD)
    return g
def i_3():
    g=R(0,0,1080,470,G2)
    g+=R(50,30,640,410,IV,18,GOLD,7)+R(50,30,640,62,G,18)+R(50,60,640,32,G)+tx(370,72,'ANEXO · POR TIPO',26,GOLD,900,4)
    for k,l in enumerate(['AUTORIZAÇÃO INICIAL','RENOVAÇÃO','TRABALHO','TIE']):
        y=140+k*74
        g+=tx(80,y+10,l,25,G,800,2).replace('text-anchor="middle"','text-anchor="start"')
        g+=R(470,y-26,190,52,SAND,26,GOLD,4)+tx(565,y+8,'€ · · ·',30,TERRA,900,2)
        g+=P(f'M70 {y+34}H670',st=G,w=2,extra='opacity=".25"')
    g+=calendar(880,200,1.5,TERRA,'JAN')
    g+=P('M880 300V380M850 340L880 300L910 340',st=GOLD,w=12)
    g+=tx(880,430,'REVISÃO ANUAL',24,IV,900,3)+tx(880,456,'PREVISTA',22,GOLD,900,3)
    return g
def maleta(x,y,s,c=GOLD):
    return rr(x,y,s,R(-70,-42,140,100,c,12,G,7)+P('M-26 -42V-64H26V-42',st=G,w=9)+P('M-70 0H70',st=G,w=6)+R(-12,-10,24,22,IV,4,G,4))
def i_4():
    g=R(0,0,1080,470,SAND)
    g+=person(230,250,G,2.1)+tx(230,415,'PESSOA EM CUJO FAVOR',22,G,900,2)+tx(230,445,'SE TRAMITA',22,TERRA,900,2)
    g+=maleta(850,260,1.9)+tx(850,415,'EMPREGADOR',24,G,900,3)+tx(850,445,'(TRABALHO POR CONTA ALHEIA)',20,TERRA,900,1)
    g+=C(540,230,84,TERRA,IV,8)+serif(540,262,'€',100,IV)
    g+=P('M440 230H400M640 230H680',st=G,w=8,extra='stroke-dasharray="4 14"')
    g+=tx(540,350,'QUEM PAGA?',26,G,900,5)
    g+=star(540,70,16,GOLD)
    return g
def i_5():
    g=R(0,0,1080,470,G)
    cards=[(190,'MODELO OFICIAL','AUTOLIQUIDÁVEL'),(540,'PEDIDO','ELETRÔNICO'),(890,'PAGO NO ATO','DA APRESENTAÇÃO')]
    for k,(x,a,b) in enumerate(cards):
        g+=R(x-150,40,300,300,G2,24,GOLD,6)+tx(x,392,a,24,IV,900,3)+tx(x,424,b,24,GOLD,900,3)
    g+=rr(190,180,1.5,R(-60,-80,120,160,IV,10,G,6)+''.join(P(f'M-38 {-50+k*28}H38',st=G,w=6,extra='opacity=".45"') for k in range(5))+C(30,56,22,TERRA,G,4))
    g+=rr(540,180,1.5,R(-84,-60,168,108,IV,10,G,7)+R(-70,-46,140,80,SAND,4)+P('M-110 62H110L90 82H-90Z',GOLD,G,6)+P('M-40 -10L-16 14L36 -28',st=TERRA,w=9))
    g+=rr(890,180,1.5,C(0,0,70,GOLD,IV,7)+serif(0,26,'€',84,G)+P('M-90 80H90',st=IV,w=0))
    g+=P('M350 190H380M360 172L384 190L360 208',st=GOLD,w=9)+P('M700 190H730M710 172L734 190L710 208',st=GOLD,w=9)
    return g
def i_6():
    g=R(0,0,1080,470,TERRA)
    for k in range(10):
        x=70+(k%5)*92; y=80+(k//5)*118
        g+=R(x,y,78,98,IV,10,G,5)+serif(x+39,y+62,str(k+1),44,G)
    g+=tx(300,350,'DEZ DIAS ÚTEIS',30,IV,900,4)+tx(300,386,'PAGAMENTO VOLUNTÁRIO',22,SAND,900,3)
    for k,l in enumerate(['TIPO DE AUTORIZAÇÃO','QUEM É O SUJEITO PASSIVO','VALOR VIGENTE']):
        y=110+k*110
        g+=R(590,y-46,440,92,IV,20,GOLD,5)+check(640,y,26,G,IV)+tx(690,y+8,l,22,G,900,1).replace('text-anchor="middle"','text-anchor="start"')
    return g
IM=[
 page(1350,G,f"""{bracket(GOLD)}{kick('Imigração · Taxas',GOLD)}
 {title(f'Taxas de extranjería: {hl("quem paga, quando e como",GOLD)}',IV,165,70,920)}
 {body('O que diz a Orden PJC/617/2025 sobre as taxas das autorizações.',IV,420,34,900)}
 <div class=abs style="left:0;top:660px;width:1080px;height:600px;background:{G2};clip-path:polygon(0 6%,100% 0,100% 94%,0 100%)"></div>{full(i_cover(),560,690)}{foot(IV)}{swipe(IV,1262)}"""),
 sl2(1,7,IV,G,TERRA,'O que é','Taxa pela tramitação','A Orden PJC/617/2025 (BOE de 16/06/2025) fixa as taxas de autorizações e documentos de identidade em matéria de imigração e extranjería. Ela não trata dos vistos.',i_2(),G2,66),
 slB(IV,G,TERRA,'Os valores','Valores no anexo','Os valores constam no anexo e variam por tipo de autorização e documento. A Orden prevê aumentos no início de cada exercício. Confira o valor vigente antes de pagar.',i_3(),G2,66,470),
 slB(SAND,G,TERRA,'Quem paga','Quem é o sujeito passivo','Em regra, quem paga é a pessoa em cujo favor se tramita a autorização. No trabalho por conta alheia, é o empregador. A Orden prevê casos de dispensa; confirme o seu.',i_4(),TERRA,66,470),
 sl2(4,7,TERRA,IV,SAND,'Como se paga','Modelo autoliquidável','As taxas de residência, trabalho e TIE têm caráter autoliquidável, com modelo oficial. Nos pedidos eletrônicos, o pagamento é feito no ato da apresentação.',i_5(),G,66),
 slB(G,IV,GOLD,'Antes de pagar','Prazo e conferência','A Orden prevê pagamento voluntário em dez dias úteis. Antes de pagar, confirme o tipo de autorização, quem é o sujeito passivo e o valor vigente, com um advogado de extranjería.',i_6(),TERRA,66,470),
 closing(1350,SAND,G,TERRA,'Fonte: Orden PJC/617/2025 (BOE de 16/06/2025,<br>texto consolidado). Consulta em 23/12/2026.',top=.09)]

# ===================== REEL: Palmeral de Elche =====================
def jr(bg,acc,fg,tt,txt,art,by=470,ay=880):
    return reel(bg,acc,fg,title(tt,fg,240,76,900)+body(txt,fg,by,42)+full(art,800,ay))

def palma(x,y,s,trunk=TERRA,leaf=G2,h=300,lean=0):
    g=P(f'M0 0Q{lean*.5} {-h*.5} {lean} {-h}',st=trunk,w=24)
    for k in range(-4,5):
        a=k*0.36
        dx=math.sin(a)*230; dy=math.cos(a)*-60+abs(k)*34+30
        g+=P(f'M{lean} {-h}Q{lean+dx*.55:.0f} {-h-110+abs(k)*6} {lean+dx:.0f} {-h+dy:.0f}',st=leaf,w=16)
    g+=C(lean-8,-h+14,12,GOLD,G,4)+C(lean+14,-h+20,10,GOLD,G,4)
    return rr(x,y,s,g)
def c1():
    g=R(0,0,1080,800,G2)+sun_(870,140,58)+star(110,80,14,GOLD)+star(560,60,10,GOLD)
    g+=R(0,560,1080,240,SAND)+P('M0 560H1080',st=G,w=7)
    g+=torre(110,560,1.1,IV)
    for x,y,s,l in [(300,640,.7,-30),(470,720,.95,20),(650,650,.75,-14),(820,740,1.05,24),(990,660,.7,-20)]:
        g+=palma(x,y,s,TERRA,G if s<.8 else G2,300,l)
    g+=waves(745,G2,2,30,5,0,1080)
    return g
def c2():
    g=R(0,0,1080,800,IV)+C(540,390,320,SAND,G,8)+estrelas(540,390,350,9,GOLD)
    g+=palma(540,600,1.15,TERRA,G,280,0)
    g+=C(240,150,100,G,GOLD,7)+serif(240,172,'2000',58,GOLD)+tx(240,212,'INSCRITO',20,IV,900,3)
    for x,t in [(300,'(ii)'),(560,'(v)')]:
        pass
    g+=R(360,690,150,64,G,32,GOLD,5)+tx(435,732,'CRITÉRIO (ii)',20,IV,900,1)+R(570,690,150,64,G,32,GOLD,5)+tx(645,732,'CRITÉRIO (v)',20,IV,900,1)
    return g
def c3():
    g=R(0,0,1080,800,G2)
    for k in range(5):
        g+=R(60,150+k*110,960,34,G,17,SAND,4)+P(f'M90 {167+k*110}H990',st=IV,w=4,extra='stroke-dasharray="26 16"')
    for k in range(6):
        g+=R(130+k*160,110,34,560,G,17,SAND,4)
    for k in range(5):
        for j in range(6):
            g+=C(113+j*160+34,132+k*110+60,26,TERRA,IV,4) if (k+j)%2==0 else C(113+j*160+34,132+k*110+60,26,GOLD,G,4)
    g+=torre(960,100,.7,IV)
    g+=C(180,720,64,TERRA,IV,7)+serif(180,742,'X',60,IV)
    g+=TL(270,712,'FIM DO SÉCULO',26,SAND,900,3)+TL(270,748,'IRRIGAÇÃO ELABORADA',26,GOLD,900,3)
    return g
def jarra(x,y,s,c=TERRA):
    return rr(x,y,s,P('M-40 -120H40L36 -90Q96 -50 90 20Q84 100 0 120Q-84 100 -90 20Q-96 -50 -36 -90Z',c,G,8)+P('M-86 0H86M-80 -40H80',st=G,w=6)+''.join(P(f'M{-70+k*35} 36l17 -22l17 22',st=G,w=5) for k in range(4))+P('M-40 -120Q-90 -90 -70 -40M40 -120Q90 -90 70 -40',st=G,w=9))
def c4():
    g=R(0,0,1080,800,G)+star(110,90,14,GOLD)+star(980,130,12,GOLD)
    g+=jarra(250,300,1.7,TERRA)+tx(250,520,'ÉPOCA IBÉRICA',26,SAND,900,4)+tx(250,556,'CERCA DO SÉC. V a.C.',24,GOLD,900,3)
    g+=R(560,70,440,430,G2,28,GOLD,7)
    for k in range(5):
        for j in range(5):
            g+=palma(615+j*82,170+k*80,.14,TERRA,GOLD if (k+j)%2 else SAND,300,0)
    g+=serif(780,590,'200 mil+',84,IV)+tx(780,640,'TAMAREIRAS, SEGUNDO A UNESCO',22,GOLD,900,3)
    return g
CC=[
 jr(G,GOLD,IV,f'O palmeral de Elche é {hl("Patrimônio Mundial",GOLD)}','Em Elche, na província de Alicante, fica um palmeral inscrito pela UNESCO na Lista do Patrimônio Mundial.',c1(),560,900),
 jr(IV,TERRA,G,f'Na lista desde {hl("2000",TERRA)}','A UNESCO inscreveu o Palmeral de Elche em 2000, pelos critérios (ii) e (v).',c2(),500,800),
 jr(TERRA,SAND,IV,f'Irrigação elaborada, no {hl("século X",SAND)}','Segundo a UNESCO, o palmeral foi traçado, com sistemas de irrigação elaborados, quando a cidade muçulmana de Elche foi erguida, no fim do século X.',c3(),560,860),
 jr(SAND,TERRA,G,f'Tamareiras desde a {hl("época ibérica",TERRA)}','Segundo a UNESCO, o cultivo de tamareiras em Elche remonta ao menos à época ibérica, cerca do século V a.C. Mais de 200 mil ainda crescem ali.',c4(),560,880),
 closing(1920,G,IV,GOLD,'Fonte: UNESCO, Centro do Patrimônio Mundial,<br>Palmeral de Elche. Consulta em 23/12/2026.',logo=460,serif_sz=88,top=.17)]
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
