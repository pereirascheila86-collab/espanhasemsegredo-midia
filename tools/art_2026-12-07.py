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

# ======================= NOTÍCIA 07/12: afiliação de estrangeiros =======================
def worker(x,y,c,hat=None,s=1):
    g=C(0,-92,24,c)+P('M-36 0V-34C-36 -76 36 -76 36 -34V0Z',c)
    if hat=='helm': g+=P('M-30 -98C-30 -134 30 -134 30 -98Z',GOLD)+R(-36,-102,72,9,GOLD,4)
    if hat=='chef': g+=R(-20,-140,40,34,IV,6,G,3)+C(-14,-140,14,IV,G,3)+C(14,-140,14,IV,G,3)+C(0,-148,16,IV)
    if hat=='apron': g+=P('M-18 -58H18L24 0H-24Z',SAND)
    if hat=='tie': g+=P('M0 -64L10 -44L0 -8L-10 -44Z',GOLD)
    return g_(x,y,s,g)
def rise():
    g=''
    cols=[(70,90,G2,'apron'),(230,150,G,'chef'),(390,215,TERRA,'helm'),(550,285,G2,'tie'),(710,360,G,'helm')]
    for x,h,c,hat in cols:
        g+=R(x,520-h,130,h,c,14)+worker(x+65,520-h-4,c,hat)
    g+=P('M40 524H880',st=GOLD,w=10)
    g+=P('M80 250C260 220 440 150 700 20',st=GOLD,w=9,extra='stroke-dasharray="4 22"')+P('M652 6L708 16L690 68',st=GOLD,w=11)
    return g
def n_cover():
    inner=f"""{bracket(TERRA)}{kick('Notícia · Seguridade Social',TERRA)}
    {title(f'Estrangeiros passam de <span style="color:{TERRA};font-style:italic">3,7 milhões</span> de afiliados',G,180,88,900)}
    {body('Dados oficiais de novembro de 2026.',INK,520,42)}
    {sv(rise(),80,620,920,576,'0 -30 920 576')}
    {foot(G)}{deslize(TERRA)}"""
    return page(1350,IV,inner)
def band(bg,fg,acc,bandc,k,tt,art,tx,vb='0 0 920 420'):
    inner=f"""{bracket(acc)}{kick(k,acc)}
    {title(tt,fg,170,76,900)}
    <div class=abs style="left:0;top:440px;width:1080px;height:500px;background:{bandc};border-top:7px solid {acc};border-bottom:7px solid {acc}"></div>
    {sv(art,80,480,920,420,vb)}
    {body(tx,fg,1000,43,920)}
    {foot(fg)}"""
    return page(1350,bg,inner)
def a_total():
    g=T(460,230,'3.717.166',170,G,'Lora',700)+T(460,310,'MÉDIA DE NOVEMBRO',34,TERRA,'Inter',800,8)
    for i in range(15): g+=person(70+i*56,396,G2 if i%5 else TERRA,.5)
    return g
def a_growth():
    g=R(40,60,400,300,IV,28)+T(240,225,'+17.288',90,G,'Lora')+T(240,290,'EM UM MÊS',30,TERRA,'Inter',800,6)
    g+=R(480,20,400,380,G,28,GOLD,7)+T(680,200,'+631.723',86,IV,'Lora')+T(680,280,'EM UM ANO',30,GOLD,'Inter',800,6)
    g+=P('M640 100L680 55L720 100M680 60V120',st=GOLD,w=11)+P('M215 112L240 84L265 112M240 88V132',st=TERRA,w=9)
    return g
def a_donut():
    cx,cy,r=210,210,150; c=2*math.pi*r
    g=C(cx,cy,r,'none',IV,70)+f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{GOLD}" stroke-width="70" stroke-dasharray="{c*.164:.1f} {c:.1f}" transform="rotate(-90 {cx} {cy})"/>'
    g+=T(cx,cy+24,'16,4%',70,IV,'Lora')
    g+=T(660,160,'22.613.129',74,IV,'Lora')+T(660,215,'AFILIADOS NO TOTAL',28,GOLD,'Inter',800,4)
    g+=P('M470 260H850',st=GOLD,w=5)+T(660,320,'-11.036 no mês',44,SAND,'Inter',600)+T(660,380,'+787.895 no ano',44,SAND,'Inter',600)
    return g
def a_card():
    g=R(60,50,420,300,IV,26,G,7)+R(60,50,420,80,G,26)+R(60,100,420,30,G)+T(270,105,'ALTA',36,IV,'Inter',800,10)
    g+=person(150,250,G2,1.1)+P('M240 200H440M240 245H420M240 290H380',st=G,w=11,extra='opacity=".3"')+check(450,340,54,GOLD,G)
    g+=T(710,200,'544.810',90,G,'Lora')+T(710,262,'EM 30 DE NOVEMBRO',26,TERRA,'Inter',800,3)
    g+=R(560,300,300,10,GOLD,4)
    return g
def a_lens():
    g=R(80,40,380,340,IV,22,G,7)
    for i,h in enumerate([90,140,200,250]): g+=R(125+i*80,340-h,52,h,G2 if i<3 else TERRA,8)
    g+=C(640,190,130,SAND,G,22)+P('M732 282L850 400',st=G,w=36)+T(640,235,'?',140,TERRA,'Lora')
    return g
NOT=[n_cover(),
 band(G,IV,GOLD,SAND,'O número','Marca inédita na Espanha',a_total(),'É a primeira vez que os estrangeiros superam 3,7 milhões na média de afiliados à Seguridade Social.'),
 band(IV,G,TERRA,SAND,'A evolução','Mais estrangeiros registrados',a_growth(),'Em relação a outubro, foram 17.288 afiliados estrangeiros a mais. Em um ano, 631.723.'),
 band(TERRA,IV,SAND,G,'O contexto','Peso no mercado de trabalho',a_donut(),'Os estrangeiros representam 16,4% dos contribuintes, segundo o Ministerio de Inclusión.'),
 band(SAND,G,TERRA,IV,'Regularização','Efeito do processo extraordinário',a_card(),'Em 30 de novembro, havia 544.810 estrangeiros em alta vinculados à regularização extraordinária.'),
 band(G,IV,GOLD,G2,'Como ler o dado','Afiliação não é população',a_lens(),'O número conta registros na Seguridade Social. Não mede todos os estrangeiros no país nem o resultado de cada pedido.'),
 closing(1350,TERRA,IV,SAND,'Fonte: Ministerio de Inclusión, Seguridad Social y Migraciones<br>e La Moncloa, nota de 02/12/2026.<br>Consulta em 07/12/2026.')]

# ======================= IMIGRAÇÃO 07/12: Hoja 44 =======================
def sun(x,y,r,c=GOLD):
    g=C(x,y,r,c)
    for i in range(12):
        a=i*math.pi/6
        g+=P(f'M{x+math.cos(a)*r*1.3:.0f} {y+math.sin(a)*r*1.3:.0f}L{x+math.cos(a)*r*1.7:.0f} {y+math.sin(a)*r*1.7:.0f}',st=c,w=9)
    return g
def kid(x,y,s,shirt=TERRA,pack=True):
    g=P('M-22 60L-30 150M22 60L30 150',st=G,w=20)
    if pack: g+=R(-72,-40,52,90,GOLD,22,G,5)
    g+=P('M-45 70C-45 -50 45 -50 45 70Z',shirt,G,5)+C(0,-70,40,SAND,G,5)+P('M-40 -78C-34 -124 34 -124 40 -78C14 -96 -14 -96 -40 -78Z',G)
    g+=C(-13,-68,4,G)+C(13,-68,4,G)+P('M-13 -50Q0 -40 13 -50',st=G,w=4)
    return g_(x,y,s,g)
def kite(x,y,s):
    g=P('M0 -90L60 0L0 80L-60 0Z',TERRA,G,6)+P('M0 -90V80M-60 0H60',st=IV,w=5)+P('M0 80C40 130 -40 160 0 220',st=G,w=5)
    for yy in (120,170): g+=P(f'M-18 {yy-10}L18 {yy+10}L18 {yy-10}L-18 {yy+10}Z',GOLD)
    return g_(x,y,s,g)
def i_cover():
    arch='M90 620V250C90 20 830 20 830 250V620Z'
    g=P(arch,SAND)+sun(260,230,62)+P('M90 470Q300 400 480 470T830 450V620H90Z',G2)+P('M90 545Q320 500 520 550T830 530V620H90Z',G)
    g+=kite(640,200,1.05)+P('M640 430Q560 470 465 420',st=G,w=4)+kid(420,420,1.1)+P(arch,st=GOLD,w=12)
    inner=f"""{bracket(GOLD)}{kick('Imigração · Menores',GOLD)}
    {sv(g,80,170,920,640,'0 0 920 640')}
    {title(f'Crianças estrangeiras de <span style="color:{GOLD};font-style:italic">férias</span> na Espanha',IV,860,80,900)}
    {body('O que prevê a Hoja 44.',SAND,1130,40)}
    {foot(IV)}{deslize(GOLD)}"""
    return page(1350,G2,inner)
def card(bg,card_c,fg,acc,top_c,k,art,tt,tx):
    inner=f"""{bracket(acc if bg!=IV else GOLD)}{at(80,96,f'<span class=kick style="color:{acc if bg!=IV else TERRA}">{k}</span>')}
    <div class=abs style="left:80px;top:180px;width:920px;height:1010px;border-radius:460px 460px 36px 36px;background:{card_c};overflow:hidden">
      <div style="height:500px;background:{top_c};border-bottom:8px solid {GOLD}"></div></div>
    {sv(art,230,235,620,430,'0 0 620 430')}
    <div class=abs style="left:130px;width:820px;top:700px;height:470px;display:flex;flex-direction:column;justify-content:center;text-align:center">
      <div class=serif style="font-size:60px;line-height:1.12;font-weight:700;color:{fg}">{tt}</div>
      <div style="width:110px;height:5px;background:{GOLD};margin:30px auto"></div>
      <div style="font-size:39px;line-height:1.45;color:{fg}">{tx}</div></div>
    {foot(G if bg in (IV,SAND) else IV)}"""
    return page(1350,bg,inner)
def a_hands():
    g=P('M310 150C270 80 160 100 180 190C195 250 270 300 310 330C350 300 425 250 440 190C460 100 350 80 310 150Z',TERRA,G,7)
    g+=kid(310,215,.55,G2,False)
    g+=P('M60 300C130 280 170 340 250 360C300 372 300 400 250 400C190 400 120 390 60 420Z',SAND,G,7)
    g+=P('M560 300C490 280 450 340 370 360C320 372 320 400 370 400C430 400 500 390 560 420Z',SAND,G,7)
    return g
def a_ages():
    g=kid(170,230,1.25,TERRA)+kid(380,270,1.0,G2,False)
    g+=C(170,45,42,G,GOLD,5)+T(170,62,'8+',44,IV,'Lora')
    g+=C(380,100,42,TERRA,GOLD,5)+T(380,117,'6+',44,IV,'Lora')
    g+=R(470,160,140,160,IV,18,G,6)+T(540,245,'90',70,G,'Lora')+T(540,292,'DIAS',26,TERRA,'Inter',800,4)
    g+=P('M40 410H600',st=GOLD,w=8)
    return g
def a_org():
    g=P('M60 400V170L240 60L420 170V400Z',IV,G,8)+P('M40 180L240 55L440 180',st=TERRA,w=18)
    g+=R(200,290,80,110,G,40)+R(100,220,70,60,G2,8)+R(310,220,70,60,G2,8)+C(240,150,34,GOLD,G,5)
    g+=R(390,200,190,230,SAND,14,G,6)+R(390,200,190,60,G,14)+T(485,242,'EX-25',32,IV,'Inter',800,3)
    g+=P('M420 300H550M420 345H550M420 390H510',st=G,w=9,extra='opacity=".4"')
    return g
def a_suit():
    g=P('M230 130V80C230 60 390 60 390 80V130',st=G,w=22)+R(120,130,380,260,TERRA,40,G,8)
    g+=P('M200 130V390M420 130V390',st=GOLD,w=18)+C(170,410,22,G)+C(450,410,22,G)
    g+=sun(310,220,30,SAND)+R(255,290,110,60,IV,10,G,4)+T(310,330,'VOLTA',24,G,'Inter',800,2)
    g+=P('M530 130C600 190 590 300 520 350',st=GOLD,w=10)+P('M560 340L515 355L525 305',st=GOLD,w=10)
    return g
def a_cal():
    g=R(110,50,400,350,IV,26,G,8)+R(110,50,400,90,G,26)+R(110,110,400,30,G)+R(132,25,24,60,GOLD,8)+R(464,25,24,60,GOLD,8)
    for r in range(3):
        for c in range(5):
            x,y=140+c*72,170+r*70
            g+=R(x,y,52,50,TERRA if (r,c)==(2,3) else SAND,10)
    g+=T(310,115,'3 A 4 MESES ANTES',28,IV,'Inter',800,3)
    g+=g_(540,320,1,P('M-60 10L70 -40L20 60L0 20Z',GOLD,G,6)+P('M0 20L70 -40',st=G,w=5))
    return g
IM=[i_cover(),
 card(IV,G,IV,GOLD,SAND,'Do que se trata',a_hands(),'Programas humanitários','A ficha vale para programas ligados a guerra, desastres, campos de refugiados ou falta de tratamento médico especializado no país de origem.'),
 card(TERRA,IV,G,SAND,SAND,'Idade e duração',a_ages(),'A partir de 8 anos','Maiores de 6, excepcionalmente, se acompanhados de irmãos maiores de 8. A permanência é de até 90 dias, sem renovação.'),
 card(SAND,G,IV,TERRA,IV,'Quem pede',a_org(),'A entidade promotora','Quem promove e financia o programa pede um informe prévio, que precisa ser favorável, da Delegação ou Subdelegação do Governo.'),
 card(G,IV,G,GOLD,SAND,'O que se exige',a_suit(),'Consentimento e retorno','Autorização dos pais ou tutores, informe do órgão de proteção de menores, compromisso de retorno e garantias de saúde e proteção.'),
 card(IV,TERRA,IV,GOLD,SAND,'Prazos',a_cal(),'Planeje com antecedência','O pedido é apresentado entre três e quatro meses antes da viagem. A ficha oficial prevê um mês para a resposta.'),
 closing(1350,G,IV,GOLD,'Fonte: Ministerio de Inclusión, Seguridad Social y Migraciones,<br>Hoja informativa 44 (atualizada em agosto de 2025).<br>Consulta em 07/12/2026.')]

# ======================= REEL 07/12: La Encamisá de Torrejoncillo =======================
def lantern(x,y,s=1):
    g=C(0,0,48,GOLD)+C(0,0,70,'none',GOLD,3)+R(-18,-24,36,48,IV,6,G,5)+P('M-24 -24L0 -44L24 -24Z',G)+R(-24,24,48,9,G)+P('M0 -10C10 4 8 14 0 16C-8 14 -10 4 0 -10Z',TERRA)
    return g_(x,y,s,g)
def horse_rider(x,y,s=1,flip=False,coat=TERRA):
    h=P('M-120 -10C-170 -10 -175 70 -150 110C-150 60 -135 40 -110 40Z',G,GOLD,3)
    h+=P('M-90 30L-100 150M-55 40L-35 100L-55 150M55 40L65 150M90 30L135 80L125 130',st=coat,w=22)
    h+=P('M-120 0C-120 -40 -60 -40 0 -34C40 -34 60 -50 80 -90C92 -120 112 -138 130 -134L134 -156L148 -130C170 -112 196 -80 190 -62C182 -46 160 -58 140 -66C130 -30 126 10 98 40C60 66 -60 66 -96 48C-116 38 -120 20 -120 0Z',coat,GOLD,4)
    h+=C(146,-102,5,G)+P('M126 -134C96 -120 84 -90 70 -56',st=G,w=14)
    r=P('M-4 -172C-40 -150 -66 -60 -86 8Q-62 28 -44 8Q-22 30 0 8Q22 30 40 8Q56 24 66 2C54 -60 32 -150 -4 -172Z',IV,G,5)
    r+=C(-4,-188,30,SAND,G,5)+P('M-36 -192C-36 -238 28 -238 28 -192C8 -208 -16 -208 -36 -192Z',IV,G,5)
    r+=P('M20 -112L92 -150',st=IV,w=18)+P('M92 -150V-196',st=GOLD,w=7)+lantern(92,-222,.5)
    return f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">{h}{r}</g>'
def stars_(pts,c=GOLD): return ''.join(star(a,b,r,c) for a,b,r in pts)
def c1():
    g=stars_([(80,60,14),(240,20,9),(420,90,12),(700,30,16),(860,120,10),(560,40,8)])
    g+=C(790,150,60,IV)+C(766,136,54,G)
    g+=horse_rider(250,520,1.15)+horse_rider(660,470,.9,False,G2)
    g+=P('M0 700Q460 650 920 700V760H0Z',G2)+P('M0 700Q460 650 920 700',st=GOLD,w=6)
    return g
def banner(x,y,s=1):
    g=R(-8,-40,16,470,G)+C(0,-52,18,GOLD,G,5)+R(-150,0,300,18,G,8)
    g+=P('M-130 18H130V290L65 250L0 310L-65 250L-130 290Z',IV,GOLD,12)
    g+=C(0,140,78,SAND,GOLD,6)
    g+=P('M0 90C-34 100 -48 170 -52 208H52C48 170 34 100 0 90Z',G2,G,4)+C(0,98,19,IV,G,4)
    for i in range(10):
        a=i*math.pi/5
        g+=star(math.cos(a)*60,128+math.sin(a)*60,8,GOLD)
    return g_(x,y,s,g)
def c2():
    g=P('M130 740V290C130 -20 790 -20 790 290V740Z',G,G,0)+P('M200 740V310C200 70 720 70 720 310V740',st=GOLD,w=14)
    g+=banner(460,210,1.15)
    for x in (70,850): g+=lantern(x,420,1.1)+R(x-5,470,10,270,G)
    g+=R(60,740,800,26,G)
    return g
def flash(x,y,s=1):
    pts=[]
    for i in range(16):
        a=i*math.pi/8; rr=60 if i%2==0 else 26
        pts.append(f'{math.cos(a)*rr:.1f},{math.sin(a)*rr:.1f}')
    return g_(x,y,s,f'<polygon points="{" ".join(pts)}" fill="{GOLD}"/>'+C(0,0,16,IV))
def shooter(x,y,s=1,flip=False):
    g=P('M-20 40L-34 130M20 40L34 130',st=G,w=22)+P('M-48 56C-48 -70 48 -70 48 56Z',G)+C(0,-76,32,SAND,G,5)+R(-42,-110,84,14,G,6)+R(-26,-134,52,28,G,8)
    g+=P('M10 -20L96 -150',st=INK,w=16)+P('M0 0L46 -70',st=SAND,w=16)+flash(112,-176,.75)
    return f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">{g}</g>'
def c3():
    g=C(600,150,70,IV)+C(670,110,52,IV)+C(250,100,56,IV)+C(300,130,40,IV)
    g+=horse_rider(430,470,1.35,False,G)
    g+=shooter(110,600,1.05)+shooter(830,600,1.05,True)
    g+=P('M0 740H920',st=GOLD,w=10)
    return g
def fire(x,y,s=1):
    g=P('M0 -230C60 -140 130 -110 110 -20C95 55 -95 55 -110 -20C-125 -90 -60 -100 -60 -160C-20 -130 -30 -190 0 -230Z',TERRA,G,5)
    g+=P('M5 -130C40 -80 70 -50 55 -5C40 35 -45 35 -55 -5C-65 -50 -15 -70 5 -130Z',GOLD)+P('M0 -50C20 -20 30 0 18 14C6 28 -18 24 -22 8C-24 -12 -6 -24 0 -50Z',IV)
    g+=P('M-130 70L130 20M-130 20L130 70',st=G,w=30)
    return g_(x,y,s,g)
def c4():
    g=''
    for x,w,h in [(30,190,300),(230,150,240),(540,150,260),(700,190,320)]:
        g+=R(x,620-h,w,h,IV,6,G,6)+P(f'M{x-14} {626-h}L{x+w/2} {540-h}L{x+w+14} {626-h}Z',TERRA,G,6)+R(x+w/2-25,540,50,80,G,24)+R(x+30,660-h,40,48,GOLD,6,G,4)+R(x+w-70,660-h,40,48,GOLD,6,G,4)
    g+=fire(460,600,1.35)+person(190,690,G,1.2)+person(730,690,G,1.2)+P('M0 750H920',st=GOLD,w=10)
    return g+stars_([(120,40,12),(460,90,16),(800,60,10),(300,150,8)])
CC=[
 reel(G,GOLD,IV,title(f'Hoje à noite, cavaleiros <span style="color:{GOLD};font-style:italic">cobertos de lençóis</span> tomam as ruas',IV,240,88)+body('É La Encamisá, em Torrejoncillo (Cáceres), todo 7 de dezembro.',SAND,630,54)+sv(c1(),80,980,920,760,'0 0 920 760')),
 reel(IV,TERRA,G,title(f'O estandarte <span style="color:{TERRA};font-style:italic">sai da igreja</span>',G,240,100)+body('Por volta das 22h, o estandarte da Imaculada é mostrado ao povo pelo mayordomo, que encabeça a procissão.',INK,540,54)+sv(c2(),80,960,920,780,'0 0 920 780')),
 reel(TERRA,SAND,IV,title(f'Lençóis, cavalos e <span style="color:{SAND};font-style:italic">salvas</span>',IV,240,100)+body('A descrição publicada no BOE fala em mais de 300 cavaleiros, entre disparos de escopeta e vivas à Virgem.',IV,540,54)+sv(c3(),80,980,920,760,'0 0 920 760')),
 reel(G2,GOLD,IV,title(f'Uma origem <span style="color:{GOLD};font-style:italic">incerta</span>',IV,240,100)+body('A tradição local a liga à batalha de Pavia, de 1525. Fogueiras nos bairros iluminam e aquecem o percurso.',SAND,540,54)+sv(c4(),80,960,920,780,'0 0 920 770')),
 closing(1920,G,IV,GOLD,'Fonte: BOE-A-2014-10701, Resolução da Consejería de Educación<br>y Cultura da Extremadura (BOE de 21/10/2014). Consulta em 07/12/2026.',logo=460,serif_sz=88,top=.17)]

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
