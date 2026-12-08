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

# ======================= NOTÍCIA 08/12: chegadas irregulares até 30/11 =======================
def compass(x,y,r,c,a):
    g=C(0,0,r,'none',c,5)+C(0,0,r*.8,'none',c,2)
    for i in range(32):
        an=i*math.pi/16
        g+=P(f'M{math.cos(an)*r*.8:.0f} {math.sin(an)*r*.8:.0f}L{math.cos(an)*r*(.9 if i%4 else 1):.0f} {math.sin(an)*r*(.9 if i%4 else 1):.0f}',st=c,w=3)
    for k in range(4):
        g+=f'<g transform="rotate({k*90})">'+P(f'M0 {-r*.74}L{r*.14} 0H0Z',a)+P(f'M0 {-r*.74}L{-r*.14} 0H0Z',c)+'</g>'
    for k in range(4):
        g+=f'<g transform="rotate({45+k*90})">'+P(f'M0 {-r*.46}L{r*.09} 0H{-r*.09}Z',c)+'</g>'
    return g_(x,y,1,g+C(0,0,r*.08,a))
def chart(c):  # grade de carta náutica
    g=''
    for x in range(0,1081,135): g+=P(f'M{x} 0V1350',st=c,w=1.5)
    for y in range(0,1351,135): g+=P(f'M0 {y}H1080',st=c,w=1.5)
    return svg('0 0 1080 1350',g,1080,1350,'left:0;top:0;opacity:.13')
def n_cover():
    g=compass(700,230,200,GOLD,TERRA)+waves(470,GOLD,5,42,6)
    inner=f"""{chart(IV)}{bracket(GOLD)}{kick('Notícia · Migração',GOLD)}
    {title('Chegadas irregulares à Espanha sobem',IV,180,84,760)}
    {at(70,470,f'<div class=serif style="font-size:250px;line-height:1;font-weight:700;color:{GOLD}">44%</div>',620)}
    {sv(g,80,560,920,650,'0 0 920 650')}
    {body('Balanço de 1º de janeiro a 30 de novembro de 2026.',SAND,780,42,450)}
    {foot(IV)}{deslize(GOLD)}"""
    return page(1350,G,inner)
def sheet(bg,fg,acc,k,tt,art,tx):
    inner=f"""{chart(fg)}{bracket(acc)}{kick(k,acc)}
    {title(tt,fg,170,74,860)}
    {sv(art,80,430,920,500,'0 0 920 500')}
    {rule(962,acc)}
    {body(tx,fg,1005,43,920)}
    {foot(fg)}"""
    return page(1350,bg,inner)
def a_buoys():
    g=''
    for x,h,c,n,yr in [(230,250,G2,'34.251','2025'),(690,360,TERRA,'49.410','2026')]:
        top=420-h
        g+=P(f'M{x-110} 420L{x-70} {top+70}H{x+70}L{x+110} 420Z',c,G,6)+R(x-44,top+30,88,44,GOLD,8,G,5)+P(f'M{x-30} {top+30}Q{x} {top-18} {x+30} {top+30}Z',G)
        g+=R(x-118,350,236,56,IV,10,G,4)+T(x,392,n,48,G,'Lora')+T(x,488,yr,34,G,'Inter',800,6)
    g+=waves(420,G,2,24,7,0,920)
    g+=P('M360 190C430 110 500 80 560 80',st=TERRA,w=9,extra='stroke-dasharray="3 20"')+P('M530 55L572 80L532 110',st=TERRA,w=10)
    return g
def boat(x,y,s=1,hull=TERRA):
    g=P('M-120 0H120L84 54H-84Z',hull,GOLD,6)+R(-40,-46,80,46,IV,8,GOLD,5)+R(-24,-34,18,18,G,3)+R(8,-34,18,18,G,3)+P('M40 -46V-90',st=GOLD,w=7)+P('M40 -90L82 -78L40 -64Z',GOLD)
    return g_(x,y,s,g)
def a_sea():
    g=R(0,0,920,500,G2,30)+sun_(760,100,48)+boat(250,205,1.35,TERRA)+boat(660,260,.9,G)+waves(290,SAND,2,36,6,14,880)
    g+=T(460,440,'44.612',110,IV,'Lora')+T(460,482,'POR VIA MARÍTIMA',24,GOLD,'Inter',800,7)
    return g
def sun_(x,y,r):
    g=C(x,y,r,GOLD)
    for i in range(10):
        a=i*math.pi/5
        g+=P(f'M{x+math.cos(a)*r*1.3:.0f} {y+math.sin(a)*r*1.3:.0f}L{x+math.cos(a)*r*1.65:.0f} {y+math.sin(a)*r*1.65:.0f}',st=GOLD,w=7)
    return g
def isle(x,y,rx,ry,rot=0,fill=GOLD):
    pts=[]
    for i in range(11):
        a=i*2*math.pi/11; k=1+.18*math.sin(i*2.7)
        pts.append((math.cos(a)*rx*k,math.sin(a)*ry*k))
    d='M'+' L'.join(f'{p:.0f} {q:.0f}' for p,q in pts)+'Z'
    return f'<g transform="translate({x} {y}) rotate({rot})">'+P(d,fill,IV,6)+'</g>'
def a_canary():
    g=''
    for x,y,rx,ry,rot in [(60,170,30,38,0),(150,260,26,26,0),(150,110,34,56,25),(300,170,70,58,0),(450,230,56,58,0),(640,170,36,90,38),(770,70,34,60,40)]:
        g+=isle(x,y+40,rx,ry,rot)
    g+=T(330,40,'CANÁRIAS',34,IV,'Inter',800,10)
    g+=R(230,350,460,148,IV,24)+T(460,436,'29.081',88,TERRA,'Lora')+T(460,478,'EM 2025: 16.807',28,G,'Inter',800,4)
    return g
def a_pen():
    d='M90 60L220 40L330 55L470 70L560 80L610 110L580 140L540 150L520 200L480 250L500 290L440 340L400 390L300 400L230 410L180 440L150 400L110 380L130 300L140 230L120 190L140 120L80 110Z'
    g=P(d,G,GOLD,8)+isle(690,300,52,38,10,TERRA)+isle(790,260,28,18,0,TERRA)+isle(610,370,18,20,0,TERRA)
    g+=C(350,210,96,IV,GOLD,6)+T(350,228,'8.102',56,G,'Lora')+T(350,265,'PENÍNSULA',18,TERRA,'Inter',800,3)
    g+=C(775,130,90,IV,GOLD,6)+T(775,146,'7.403',52,G,'Lora')+T(775,182,'BALEARES',18,TERRA,'Inter',800,3)
    return g
def a_scale():
    g=R(445,80,30,340,G,8)+R(340,410,240,36,G,12)+C(460,70,30,GOLD,G,6)+P('M150 130L770 90',st=G,w=18)
    for x,y,lab in [(150,130,'DADO'),(770,90,'DIREITO')]:
        g+=P(f'M{x-100} {y+170}L{x} {y}L{x+100} {y+170}',st=GOLD,w=6)+P(f'M{x-120} {y+170}H{x+120}C{x+90} {y+240} {x-90} {y+240} {x-120} {y+170}Z',TERRA,G,6)+T(x,y+296,lab,32,G,'Inter',800,5)
    return g
NOT=[n_cover(),
 sheet(IV,G,TERRA,'O total','Até 30 de novembro',a_buoys(),'Foram <b>49.410 pessoas</b>, contra 34.251 no mesmo período de 2025. A alta é de 44,3%.'),
 sheet(SAND,G,TERRA,'Por onde','A maioria chegou pelo mar',a_sea(),'Foram <b>44.612 pessoas</b> por via marítima, 45,4% a mais que no mesmo período do ano anterior.'),
 sheet(TERRA,IV,SAND,'Arquipélago','Canárias concentra a alta',a_canary(),'As ilhas receberam <b>29.081 pessoas</b>, cerca de 73% a mais que no mesmo período de 2025.'),
 sheet(G,IV,GOLD,'Mediterrâneo','Península e Baleares',a_pen(),'Por mar, somaram <b>15.505 chegadas</b>, uma alta de 11,9% em relação ao mesmo período de 2025.'),
 sheet(IV,G,TERRA,'Como ler o dado','Número não é decisão',a_scale(),'O balanço conta entradas. Ele <b>não altera requisitos</b> de autorizações nem define a situação jurídica de nenhuma pessoa.'),
 closing(1350,G2,IV,GOLD,'Fontes: Ministerio del Interior, informe quincenal (dados até 30/11/2026),<br>conforme Europa Press/Infobae (02/12) e El Diario de Madrid (06/12).<br>Consulta em 08/12/2026.')]

# ======================= IMIGRAÇÃO 08/12: Hoja 45 (escolarização) =======================
def pencil(x,y,s,rot,c=GOLD):
    g=R(-18,-150,36,260,c,4,G,5)+P('M-18 110L0 160L18 110Z',SAND,G,5)+P('M-7 140L0 160L7 140Z',G)+R(-18,-184,36,34,TERRA,10,G,5)
    return g_(x,y,s,g,rot)
def globe(x,y,r):
    g=C(0,0,r,G2,G,7)
    g+=P(f'M{-r*.6} {-r*.5}C{-r*.1} {-r*.75} {r*.1} {-r*.35} {-r*.15} {-r*.15}C{-r*.05} {r*.1} {-r*.45} {r*.2} {-r*.5} {r*.55}C{-r*.8} {r*.2} {-r*.55} {-r*.1} {-r*.82} {-r*.15}Z',GOLD)
    g+=P(f'M{r*.25} {-r*.55}C{r*.6} {-r*.6} {r*.85} {-r*.2} {r*.6} 0C{r*.75} {r*.35} {r*.35} {r*.7} {r*.2} {r*.3}C0 {r*.1} {r*.05} {-r*.35} {r*.25} {-r*.55}Z',GOLD)
    g+=E_(0,0,r*.45,r,'none',IV,3)+P(f'M{-r} 0H{r}',st=IV,w=3)
    g+=P(f'M{r*.55} {-r*1.08}A{r*1.22} {r*1.22} 0 0 1 {-r*.1} {r*1.22}',st=TERRA,w=14)+P(f'M{-r*.1} {r*1.22}V{r*1.55}',st=G,w=16)+R(-r*.7,r*1.52,r*1.2,28,G,12)
    return g_(x,y,1,g)
def books(x,y,s=1):
    g=''
    for i,(w,c) in enumerate([(300,TERRA),(260,G),(280,GOLD)]):
        yy=-i*58
        g+=R(-w/2,yy,w,54,c,10,G,5)+R(-w/2+24,yy+10,w-34,34,IV,4)+R(-w/2,yy,34,54,c,8,G,5)
    return g_(x,y,s,g)
def notebook(inner,bg,paper,acc,foot_c,k,kc):
    lines=''.join(P(f'M130 {y}H1020',st=G,w=2) for y in range(280,1160,62))
    rings=''.join(R(46,y,84,22,GOLD,11,G,3)+C(116,y+11,9,G) for y in range(240,1140,100))
    return page(1350,bg,f"""{bracket(acc)}{kick(k,kc)}
    <div class=abs style="left:90px;top:180px;width:910px;height:1010px;background:{paper};border-radius:24px;box-shadow:18px 18px 0 {acc}"></div>
    {svg('0 0 1080 1350',lines,1080,1350,'left:0;top:0;opacity:.09;clip-path:inset(200px 100px 180px 130px)')}
    {svg('0 0 1080 1350',rings,1080,1350,'left:0;top:0')}
    {inner}{foot(foot_c)}""")
def note(bg,paper,fg,acc,foot_c,k,kc,tt,art,tx):
    inner=f"""{at(180,230,f'<div class=serif style="font-size:62px;line-height:1.12;font-weight:700;color:{fg}">{tt}</div>',760)}
    {sv(art,190,420,720,380,'0 0 720 380')}
    {at(180,825,'',130,f'height:5px;background:{TERRA if paper!=TERRA else SAND}')}
    {at(180,865,f'<div style="font-size:39px;line-height:1.45;color:{fg}">{tx}</div>',760)}"""
    return notebook(inner,bg,paper,acc,foot_c,k,kc)
def i_cover():
    g=globe(340,205,190)+books(720,440,1.05)+pencil(650,170,1.0,24)+pencil(760,190,.85,-14,TERRA)+P('M40 500H880',st=G,w=10)
    inner=f"""{bracket(GOLD)}{kick('Imigração · Menores',TERRA)}
    {title(f'Menor estrangeiro em <span style="color:{TERRA};font-style:italic">escola</span> na Espanha',G,180,88,880)}
    {body('Programa humanitário: o que prevê a Hoja 45.',INK,520,40,900)}
    {sv(g,80,620,920,560,'0 -20 920 560')}
    {foot(G)}{deslize(TERRA)}"""
    return page(1350,SAND,inner)
def a_school():
    g=R(110,150,500,210,SAND,6,G,7)+P('M280 150V90L360 30L440 90V150Z',IV,G,7)+C(360,100,28,GOLD,G,5)+P('M360 100V84M360 100H373',st=G,w=5)
    g+=P('M90 156L190 108H280V156ZM630 156L530 108H440V156Z',TERRA,G,6)+R(325,260,70,100,G,34)
    for x in (140,225,440,525): g+=R(x,200,55,70,G2,26,G,4)
    g+=P('M30 362H690',st=G,w=9)+C(655,100,52,TERRA,G,5)+T(655,118,'12+',46,IV,'Lora')
    return g
def a_prom():
    g=P('M60 330V150H260V330Z',IV,G,7)+P('M40 156L160 60L280 156Z',G)
    for x in (92,150,208): g+=R(x,190,26,140,G2,4)
    g+=R(440,60,220,290,SAND,16,G,7)+T(550,130,'INFORME',30,G,'Inter',800,4)+P('M480 175H620M480 215H620M480 255H575',st=G,w=9,extra='opacity=".4"')+check(620,320,52,TERRA,IV)
    g+=P('M290 220H405',st=GOLD,w=14)+P('M378 190L412 220L378 250',st=GOLD,w=14)+P('M30 352H300',st=G,w=9)
    return g
def a_glass():
    g=R(80,30,220,24,G,10)+R(80,330,220,24,G,10)+P('M105 54H275C275 140 215 165 200 192C215 219 275 244 275 330H105C105 244 165 219 180 192C165 165 105 140 105 54Z',IV,G,7)
    g+=P('M130 100H250C235 135 205 155 190 175C175 155 145 135 130 100Z',GOLD)+P('M120 325C130 275 170 262 190 262C210 262 250 275 260 325Z',GOLD)+P('M190 180V262',st=GOLD,w=5)
    g+=R(380,40,290,140,G,22,GOLD,6)+T(525,125,'3 a 4',74,IV,'Lora')+T(525,160,'MESES ANTES',22,GOLD,'Inter',800,5)
    g+=R(380,210,290,140,TERRA,22,GOLD,6)+T(525,295,'1 mês',70,IV,'Lora')+T(525,330,'PARA RESOLVER',22,IV,'Inter',800,4)
    return g
def a_folder():
    g=P('M120 80H280L320 120H600V350H120Z',TERRA,G,7)+R(170,40,190,230,IV,10,G,6)+R(330,60,200,230,SAND,10,G,6)
    g+=T(265,100,'EX-25',34,G,'Inter',800,2)+P('M195 135H335M195 170H320',st=G,w=9,extra='opacity=".4"')
    g+=R(375,90,110,130,G,12,GOLD,5)+C(430,140,26,'none',GOLD,5)+P('M400 190H460',st=GOLD,w=6)
    g+=P('M90 170H570L630 350H150Z',GOLD,G,7)+check(560,150,46,G,IV)+person(360,285,G,1.0)
    return g
def a_year():
    g=P('M60 200H660',st=GOLD,w=14)
    for i in range(10):
        x=90+i*60
        g+=C(x,200,15,IV if i<9 else TERRA,G,6)
    g+=P('M630 200V60',st=G,w=10)+P('M630 62H716L690 92L716 122H630Z',TERRA,G,5)
    g+=books(130,310,.55)+T(360,150,'ANO LETIVO',40,IV,'Inter',800,8)
    g+=P('M630 232C560 330 400 345 300 305',st=IV,w=9,extra='stroke-dasharray="4 20"')+P('M330 290L292 303L312 340',st=IV,w=10)
    return g
IM=[i_cover(),
 note(G,IV,G,GOLD,IV,'Quem',GOLD,'A partir de 12 anos',a_school(),'Deslocamento temporário para estudar, em programa humanitário ligado, por exemplo, a guerra, desastres ou campos de refugiados. É uma estância por estudos.'),
 note(TERRA,SAND,G,G,IV,'Quem promove',IV,'Entidade habilitada',a_prom(),'Administração pública ou associação ou fundação sem fins lucrativos registrada. É preciso um informe prévio favorável da Delegação ou Subdelegação do Governo.'),
 note(IV,G,IV,GOLD,G,'Prazos',TERRA,'Comece cedo',a_glass(),'O informe é pedido entre três e quatro meses antes da viagem. A ficha oficial prevê um mês para a resolução.'),
 note(G2,IV,G,TERRA,IV,'Documentos',GOLD,'Um pedido por menor',a_folder(),'Entre outros: passaporte, autorização dos pais ou tutores, informe do órgão de proteção de menores, compromisso de retorno e cobertura de saúde.'),
 note(SAND,TERRA,IV,G,G,'Duração',TERRA,'Até o fim do curso',a_year(),'A estância termina com o ano letivo. Para continuar estudando, o menor precisa entrar em um novo programa, com novo informe.'),
 closing(1350,G,IV,GOLD,'Fonte: Ministerio de Inclusión, Seguridad Social y Migraciones,<br>Hoja informativa 45 (atualizada em agosto de 2025).<br>Consulta em 08/12/2026.')]

# ======================= REEL 08/12: Mazapán de Toledo =======================
def almond(x,y,s=1,rot=0,peeled=True):
    c=SAND if peeled else TERRA
    g=P('M0 -70C46 -40 54 26 0 62C-54 26 -46 -40 0 -70Z',c,G,6)+P('M-4 -48C14 -14 14 14 -2 42',st=GOLD,w=5)
    return g_(x,y,s,g,rot)
def spiral_pts(cx,cy,r0,r1,turns,n=260):
    pts=[]
    for i in range(n+1):
        t=i/n; a=t*turns*2*math.pi; r=r0+(r1-r0)*t
        pts.append((cx+math.cos(a)*r,cy+math.sin(a)*r,a,r))
    return pts
def anguila(cx,cy,s=1):
    pts=spiral_pts(0,0,60,300,2.6)
    d='M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y,_,_ in pts)
    g=C(0,0,392,IV,GOLD,12)+C(0,0,366,'none',GOLD,4)
    g+=P(d,st=G,w=96)+P(d,st=GOLD,w=82)+P(d,st=SAND,w=34,extra='opacity=".65"')
    for k,i in enumerate(range(20,250,13)):
        x,y,a,r=pts[i]
        g+=(C(x,y,15,TERRA,G,4) if k%2 else E_(x,y,22,10,G2,IV,3,math.degrees(a)+40))
    x,y,a,r=pts[-1]
    g+=E_(x+4,y+30,56,66,GOLD,G,7)+C(x-14,y+46,9,G)+C(x+24,y+46,9,G)+P(f'M{x+4} {y+92}V{y+112}l-16 18M{x+4} {y+112}l16 18',st=TERRA,w=8)
    return g_(cx,cy,s,g)
def seal(cx,cy,s=1):
    g=''
    for i in range(24):
        a=i*math.pi/12
        g+=C(math.cos(a)*190,math.sin(a)*190,34,GOLD)
    g+=C(0,0,196,GOLD)+C(0,0,164,G)+C(0,0,148,'none',GOLD,4)
    g+=T(0,36,'IGP',118,IV,'Lora')+T(0,-70,'MAZAPÁN',32,GOLD,'Inter',800,6)+T(0,98,'DE TOLEDO',28,GOLD,'Inter',800,5)
    g+=P('M-70 170L-120 330L-62 300L-30 350L10 190Z',TERRA,G,6)+P('M70 170L120 330L62 300L30 350L-10 190Z',TERRA,G,6)
    return g_(cx,cy,s,g)
def c2():
    g=P('M60 520L130 380L100 300L210 250L250 150L390 190L520 130L610 200L760 190L860 290L790 380L840 470L700 520L640 640L500 590L380 660L300 560L170 600Z',SAND,G,8)
    g+=waves(405,G2,1,0,12,150,680)
    g+=seal(460,300,.85)+T(460,735,'PROVÍNCIA DE TOLEDO',40,G,'Inter',800,6)
    return g
def sackbowl():
    g=P('M120 190C60 320 50 470 130 520H370C450 470 440 320 380 190Z',SAND,G,8)+P('M150 190C170 120 330 120 350 190Z',SAND,G,8)+R(130,182,240,26,TERRA,12,G,5)
    g+=T(250,390,'AÇÚCAR',46,G,'Inter',800,6)
    for x,y,r,s in [(600,330,-30,1.15),(690,300,8,1.25),(780,340,36,1.1),(645,370,60,1.0),(740,375,-55,1.05)]:
        g+=almond(x,y,s,r)
    g+=P('M500 400H890C870 520 790 560 695 560C600 560 520 520 500 400Z',TERRA,G,8)+P('M540 450H850',st=GOLD,w=10)
    g+=T(460,330,'+',90,GOLD,'Lora')+almond(480,100,1.1,-35)+almond(600,60,.8,25,False)+almond(380,70,.7,50)
    return g
def c4():
    g=C(460,220,215,IV,GOLD,10)
    for i,m in enumerate(['JAN','FEV','MAR','ABR','MAI','JUN','JUL','AGO','SET','OUT','NOV','DEZ']):
        an=-math.pi/2+(i+1)*math.pi/6
        x,y=460+math.cos(an)*165,220+math.sin(an)*165
        if m=='DEZ': g+=C(x,y,42,TERRA,G,5)
        g+=T(f'{x:.0f}',f'{y+9:.0f}',m,26,IV if m=='DEZ' else G,'Inter',800,1)
    g+=almond(460,220,1.35,0)
    # árvore de Natal de figuras
    for x in (80,840):
        g+=P(f'M{x} 60L{x+70} 200H{x+30}L{x+90} 330H{x-90}L{x-30} 200H{x-70}Z',G2,GOLD,6)+R(x-18,330,36,60,TERRA,4)+star(x,48,30,GOLD)
    g+=P('M0 520H920',st=GOLD,w=10)
    for i,x in enumerate(range(90,860,150)):
        if i%2: g+=C(x,590,44,GOLD,IV,5)+almond(x,590,.45)
        else: g+=P(f'M{x-46} 615C{x-60} 555 {x+60} 555 {x+46} 615Z',GOLD,IV,5)+P(f'M{x-18} 580l8 22M{x+4} 575l6 24M{x+24} 584l4 18',st=TERRA,w=6)
    return g
CC=[
 reel(G,GOLD,IV,title(f'Em Toledo, há uma <span style="color:{GOLD};font-style:italic">enguia</span> feita de mazapán',IV,240,88)+body('A <i>anguila</i> é uma das apresentações mais características do doce.',SAND,640,54)+sv(anguila(460,420,1.05),80,860,920,880,'0 0 920 880')),
 reel(IV,TERRA,G,title(f'Um nome <span style="color:{TERRA};font-style:italic">protegido</span>',G,240,100)+body('“Mazapán de Toledo” é uma Indicação Geográfica Protegida. A zona de produção é a província de Toledo.',INK,520,54)+sv(c2(),80,960,920,780,'0 0 920 780')),
 reel(TERRA,SAND,IV,title(f'Amêndoa e <span style="color:{SAND};font-style:italic">açúcar</span>',IV,240,100)+body('Uma massa fina de amêndoas cruas, peladas e moídas, com açúcar. A amêndoa é no mínimo metade do peso.',IV,520,54)+sv(sackbowl(),80,1020,920,620,'0 0 920 620')),
 reel(G2,GOLD,IV,title(f'Natal, e <span style="color:{GOLD};font-style:italic">o ano todo</span>',IV,240,100)+body('Na Espanha, é consumido principalmente no Natal. Em Toledo, é feito e vendido durante o ano inteiro. A <i>anguila</i> leva frutas cristalizadas.',SAND,520,54)+sv(c4(),80,1040,920,660,'0 0 920 660')),
 closing(1920,G,IV,GOLD,'Fontes: MAPA (pliego da IGP Mazapán de Toledo), ICEX Foods &amp; Wines<br>from Spain e Turismo de Castilla-La Mancha. Consulta em 08/12/2026.',logo=460,serif_sz=88,top=.17)]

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
