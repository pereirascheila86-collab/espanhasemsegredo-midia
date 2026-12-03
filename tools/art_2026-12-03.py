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

import math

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

# ======================= NOTÍCIA 03/12: Ceuta, balanço oficial =======================
def waves(y,c,amp=18,n=8,w=920,sw=8,op=1):
    d=f'M0 {y}'
    seg=w/n
    for i in range(n): d+=f' q{seg/4:.0f} {-amp} {seg/2:.0f} 0 t{seg/2:.0f} 0'
    return P(d,st=c,w=sw,extra=f'opacity="{op}"')
def tetra(x,y,s=1,c=SAND,st=G):
    return f'<g transform="translate({x} {y}) scale({s})">'+P('M0 -40L34 20L-34 20Z',c,st,5)+P('M0 -40L0 6M0 6L34 20M0 6L-34 20',st=st,w=4)+'</g>'
def c_cover():
    g=R(0,0,920,620,G2,40)
    g+=C(800,120,60,GOLD)+waves(400,IV,20,8,920,7,.5)+waves(450,IV,16,9,920,6,.35)
    # quebra-mar com tetrápodes
    g+=P('M0 520L360 470L520 520L920 500V620H0Z',SAND)
    for i,(x,y) in enumerate([(60,505),(130,490),(200,480),(270,472),(340,468),(100,540),(180,530),(260,520),(330,510),(410,500),(470,512)]):
        g+=tetra(x,y,.95)
    # farol
    g+=R(560,250,64,240,IV,4,G,5)+R(560,300,64,30,TERRA)+R(560,380,64,30,TERRA)+P('M548 250H636L620 215H564Z',G)+R(574,180,36,36,GOLD,6)
    # contador
    g+=R(40,40,330,170,IV,24,GOLD,6)+T(205,120,'BALANÇO',30,TERRA,'Inter',800,6)+T(205,180,'1º/12/2026',50,G,'Lora')
    return g
def n_cover():
    inner=f"""{bracket(GOLD)}{kick('Notícia · Imigração',GOLD)}
    {title(f'Ceuta: os números oficiais da <span style="color:{GOLD};font-style:italic">crise migratória</span>',IV,175,90)}
    {body('Balanço apresentado pelo Governo após o Conselho de Ministros de 1º/12.',SAND,500,42,860)}
    {sv(c_cover(),80,640,920,510,'0 0 920 620')}
    {foot(IV)}{at(780,1190,f'<span class=kick style="color:{GOLD};font-size:26px">Deslize →</span>',240)}"""
    return page(1350,G,inner)
def beds():
    g=''
    for r in range(3):
        for c in range(4):
            x=c*220+10; y=r*120
            g+=R(x,y+40,190,50,[SAND,IV][(r+c)%2],12,G,5)+R(x+8,y+22,50,32,IV,10,G,4)+R(x,y+88,14,26,G)+R(x+176,y+88,14,26,G)
    return g
def boat_route():
    g=P('M40 330Q300 120 600 300',st=GOLD,w=8,extra='stroke-dasharray="4 22"')+P('M575 268L612 305L562 318',st=GOLD,w=8)
    g+=P('M80 360H260L230 410H110Z',TERRA,G,5)+R(140,320,70,40,IV,6,G,4)+P('M160 320V290',st=G,w=6)
    g+=P('M620 380L700 230L780 300L860 220L900 380Z',SAND,G,5)+waves(420,G2,14,7,920,7,.8)
    g+=C(720,120,58,G)+T(720,138,'MA',44,IV,'Inter',800,4)
    return g
def kids():
    g=R(0,300,920,24,GOLD,12)
    for i,(x,s,c) in enumerate([(120,1.1,G),(260,.8,TERRA),(380,.95,G2),(540,.75,G),(680,1.05,TERRA),(810,.85,G2)]):
        g+=person(x,250,c,s)+R(x-22*s,215,44*s,50*s,GOLD,10)
    g+=P('M460 20C410 -20 350 40 460 120C570 40 510 -20 460 20Z',TERRA)
    return g
def works():
    g=waves(330,G2,16,8,920,8,.8)+P('M0 300L920 250V420H0Z',SAND)
    for i in range(8): g+=tetra(70+i*110,300-i*6,1.1,IV)
    g+=P('M600 260V80H760',st=G,w=14)+P('M760 80V150',st=G,w=5)+R(735,150,50,40,GOLD,4)+R(560,250,110,40,TERRA,6)
    g+=R(80,40,300,140,IV,20,GOLD,6)+T(230,105,'25,6 mi',62,G,'Lora')+T(230,152,'EUROS',28,TERRA,'Inter',800,8)
    return g
def shop():
    g=R(120,150,520,300,IV,10,G,6)
    for i in range(6): g+=P(f'M{120+i*86.7:.0f} 150h86.7v60a43.35 43.35 0 0 1 -86.7 0Z',[TERRA,IV][i%2],G,4)
    g+=R(170,260,150,190,G2,6)+R(380,250,210,120,SAND,6,G,4)
    for x,y in [(730,330),(790,260),(760,400)]: g+=C(x,y,62,GOLD,G,5)+T(x,y+22,'€',62,G,'Lora')
    g+=P('M80 450H880',st=GOLD,w=12)
    return g
def stat(bg,fg,acc,k,num,unit,art,tt,tx,panel):
    inner=f"""{bracket(acc)}{kick(k,acc)}
    {at(80,150,f'<div class=serif style="font-size:150px;line-height:1;font-weight:700;color:{acc}">{num}</div><div style="font-size:34px;font-weight:700;letter-spacing:.12em;color:{fg};margin-top:10px;text-transform:uppercase">{unit}</div>')}
    <div class=abs style="left:80px;top:420px;width:920px;height:420px;border-radius:36px;background:{panel}"></div>
    {sv(art,110,440,860,380,'0 0 920 460')}
    {title(tt,fg,890,60)}{body(tx,fg,975,38)}{foot(fg)}"""
    return page(1350,bg,inner)
NOT=[n_cover(),
 stat(IV,G,TERRA,'Adultos','4.900','acolhidos, aproximadamente',beds(),'Vagas de atenção temporária','Habilitadas pelo Estado. Até agora, 7.314 adultos passaram pelo procedimento de triagem.',SAND),
 stat(G,IV,GOLD,'Retornos','17.016','retornos a Marrocos',boat_route(),'Como se dividem','16.167 voluntários, 326 expulsões e 523 devoluções, segundo o balanço oficial.',G2),
 stat(SAND,G,TERRA,'Menores','3.835','no acolhimento de Ceuta',kids(),'398 já estão na península','182 por reagrupação familiar e 216 transferidos a outras comunidades. Foram enviados 198 processos de repatriação a Marrocos.',IV),
 stat(TERRA,IV,SAND,'Emergência','25,6 mi €','Ministério do Interior',works(),'Emergência e obras','Declaração de emergência para Ceuta e Melilla. Seguem as obras do quebra-mar de Tarajal e Benzú.',IV),
 stat(IV,G,TERRA,'Ajudas diretas','1.730','pedidos aprovados',shop(),'Empresários e autônomos','Até 26/11, foram 2.362 pedidos e 14,76 milhões de euros aprovados.',SAND),
 closing(1350,G,IV,GOLD,'Fontes: La Moncloa, rueda de prensa e referencia do Conselho de Ministros<br>de 1º/12/2026. Consulta em 03/12/2026.')]

# ======================= IMIGRAÇÃO 03/12: Hoja 41 (menor nascido na Espanha) =======================
def crib(x=0,y=0,c=G):
    g=f'<g transform="translate({x} {y})">'+P('M40 120H520',st=c,w=14)+P('M40 60V300M520 60V300',st=c,w=16)
    for i in range(9): g+=P(f'M{90+i*50} 120V260',st=c,w=8)
    g+=R(60,230,440,46,SAND,14,c,5)+C(200,215,34,IV,c,5)+P('M220 200Q330 170 440 210L440 240H210Z',GOLD,c,5)
    g+=P('M40 300H520',st=c,w=14)+P('M120 300L90 330M440 300L470 330',st=c,w=10)+'</g>'
    return g
def i_cover():
    g=crib(180,140)+C(140,110,60,GOLD)+P('M140 70L150 100H182L156 118L166 150L140 130L114 150L124 118L98 100H130Z',IV)
    for x,y in [(820,90),(860,190),(760,40)]: g+=C(x,y,10,GOLD)
    return g
def birthcert():
    g=R(80,20,420,440,IV,20,G,8)+T(290,90,'CERTIDÃO',34,G,'Inter',800,6)+P('M130 140H450M130 190H450M130 240H380',st=G,w=10,extra='opacity=".35"')
    g+=C(400,360,62,TERRA)+C(400,360,44,'none',IV,4)+T(400,374,'RC',40,IV,'Lora')
    g+=C(690,230,150,SAND,G,8)+C(690,200,48,G)+P('M610 330C610 270 770 270 770 330',G)+P('M600 110L640 140M780 110L740 140',st=GOLD,w=8)
    return g
def sixmonths():
    g=''
    for i in range(6):
        x=40+i*145; full=True
        g+=R(x,110,120,140,IV,14,G,6)+R(x,110,120,40,[G,G2][i%2],14)+R(x,135,120,15,[G,G2][i%2])+T(x+60,220,str(i+1),64,G,'Lora')
    g+=P('M60 330H880',st=GOLD,w=10)+P('M850 300L890 330L850 360',st=GOLD,w=10)
    g+=R(250,370,420,74,TERRA,37)+T(460,420,'ATÉ 6 MESES',38,IV,'Inter',800,6)
    return g
def folder():
    g=P('M80 80H300L340 120H760V440H80Z',GOLD,G,6)+R(130,140,280,330,IV,10,G,6)+T(270,210,'EX-25',56,G,'Lora')+P('M170 270H370M170 320H370M170 370H310',st=G,w=9,extra='opacity=".35"')
    g+=R(440,170,260,170,G2,16)+C(510,240,36,SAND)+P('M560 220H670M560 260H640',st=SAND,w=9)+R(470,370,230,90,TERRA,12)+T(585,428,'790 · 052',36,IV,'Inter',800,2)
    return g
def office():
    g=P('M60 160L250 60L440 160Z',G)+R(80,160,340,260,IV,0,G,6)
    for x in (110,200,290,370): g+=R(x,200,40,160,SAND,4,G,4)
    g+=R(60,410,380,24,G)
    g+=R(520,120,340,220,G2,16,GOLD,6)+R(545,145,290,170,IV,8)+P('M600 230L650 270L780 180',st=TERRA,w=14)+P('M480 360H900L870 400H510Z',GOLD)
    return g
def tiecard():
    g=R(80,60,460,300,G,26,GOLD,8)+R(120,110,130,160,SAND,14)+C(185,170,34,G2)+P('M140 255C140 210 230 210 230 255Z',G2)+P('M290 130H500M290 180H470M290 230H420',st=SAND,w=12)+T(310,320,'TIE',44,GOLD,'Inter',800,8)
    g+=C(720,220,140,TERRA)+C(720,220,112,'none',IV,5)+T(720,250,'5',110,IV,'Lora')+T(720,300,'ANOS',32,IV,'Inter',800,8)
    return g
def band(bg,fg,acc,circ,k,art,tt,tx,flip=False,tsz=66):
    cx=80 if not flip else 520
    tx_x=80
    inner=f"""<div class=abs style="left:0;top:0;width:1080px;height:640px;background:{circ}"></div>
    <div class=abs style="left:0;top:636px;width:1080px;height:10px;background:{acc}"></div>
    {bracket(acc)}{kick(k,IV if circ in (G,G2,TERRA) else G)}
    {sv(art,80,170,920,440,'0 0 920 480')}
    {title(tt,fg,710,tsz)}{body(tx,fg,820,42)}{foot(fg)}"""
    return page(1350,bg,inner)
def h_cover():
    inner=f"""{bracket(GOLD)}{kick('Imigração · Família',GOLD)}
    {title(f'Seu filho nasceu na Espanha? <span style="color:{GOLD};font-style:italic">Veja a autorização de residência</span>',IV,175,82)}
    <div class=abs style="left:80px;top:620px;width:920px;height:560px;border-radius:280px 280px 36px 36px;background:{IV}"></div>
    {sv(i_cover(),110,680,860,480,'0 0 920 520')}
    {foot(IV)}{at(780,1190,f'<span class=kick style="color:{GOLD};font-size:26px">Deslize →</span>',240)}"""
    return page(1350,TERRA,inner)
IMG=[h_cover(),
 band(IV,G,TERRA,SAND,'Para quem é',birthcert(),'Nascido na Espanha','Menor estrangeiro inscrito no Registro Civil, filho de pai ou mãe com autorização de residência válida. Não vale para o regime de cidadão da UE.'),
 band(G,IV,GOLD,G2,'Quem pede e quando',sixmonths(),'Um dos pais pede','Prazo: até 6 meses após o nascimento ou após o progenitor obter a residência, se o menor não saiu da Espanha.'),
 band(SAND,G,TERRA,IV,'Documentos',folder(),'O que apresentar','Formulário EX-25, passaportes do menor e do progenitor, certidão de nascimento, prova da residência do progenitor e, em idade escolar, matrícula. Taxa: modelo 790, código 052.',tsz=62),
 band(IV,G,TERRA,G,'Onde pedir',office(),'Presencial ou on-line','Oficina de Extranjería da província do domicílio do menor ou sede eletrônica de Política Territorial. A ficha oficial prevê resolução em 1 mês.'),
 band(TERRA,IV,SAND,SAND,'Depois da concessão',tiecard(),'Validade e TIE','Vale por 5 anos. Na idade laboral, o titular pode trabalhar sem outro trâmite. Em até 1 mês, pedir a TIE na polícia, com um dos pais.'),
 closing(1350,G,IV,GOLD,'Fonte: Ministerio de Inclusión, Seguridad Social y Migraciones,<br>Hoja informativa 41 (atualizada em maio de 2025).<br>Consulta em 03/12/2026.')]

# ======================= REEL 03/12: Tió de Nadal =======================
def tio(x,y,s=1,face=True,blanket=True,cap=True,capc=TERRA):
    g=f'<g transform="translate({x} {y}) scale({s})">'
    g+=P('M-260 60L-300 230M260 60L300 230',st='#6B4A2E',w=26)  # patas
    g+=R(-300,-80,560,200,'#8A5A36',100,G,6)+'<ellipse cx="260" cy="20" rx="70" ry="100" fill="#C99A68" stroke="'+G+'" stroke-width="6"/>'
    g+='<ellipse cx="260" cy="20" rx="44" ry="66" fill="none" stroke="#8A5A36" stroke-width="6"/><ellipse cx="260" cy="20" rx="20" ry="32" fill="none" stroke="#8A5A36" stroke-width="5"/>'
    for dx in (-200,-90,30,140): g+=P(f'M{dx} -60Q{dx+20} 0 {dx} 60',st='#6B4A2E',w=7,extra='opacity=".6"')
    if face:
        g+=C(200,-10,16,INK)+C(300,-10,16,INK)+C(206,-16,5,IV)+C(306,-16,5,IV)+P('M225 50Q250 75 275 50',st=INK,w=8)+C(250,22,14,TERRA)
    if cap:
        g+=P('M170 -80Q190 -190 330 -150Q300 -110 320 -60Q250 -90 170 -80Z',capc,G,5)+C(330,-150,16,IV,G,4)
    if blanket:
        g+=P('M-320 -40Q-180 -100 -20 -40V160Q-170 190 -320 140Z',SAND,G,5)
        for i in range(5): g+=P(f'M{-300+i*55} -40V150',st=TERRA,w=5,extra='opacity=".55"')
    g+='</g>'
    return g
def sweets(x,y,s=1):
    g=f'<g transform="translate({x} {y}) scale({s})">'
    g+='<ellipse cx="85" cy="10" rx="230" ry="62" fill="#F5F1E8" stroke="#0F3D3A" stroke-width="5"/>'
    g+=P('M-90 0L-58 -20V20Z',GOLD,G,3)+R(-60,-20,80,40,TERRA,18,G,4)+P('M50 0L18 -20V20Z',GOLD,G,3)
    g+=R(90,-30,110,60,SAND,8,G,4)+P('M100 -10H190M100 10H190',st=GOLD,w=5)
    g+=C(260,0,30,G2,GOLD,5)+'</g>'
    return g
def r1():
    return tio(440,260,1.15)+C(120,60,14,GOLD)+C(800,40,10,GOLD)+C(720,120,7,GOLD)+P('M60 560H840',st=GOLD,w=10)
def r2():
    g=R(40,0,300,330,IV,24,G,8)+R(40,0,300,90,TERRA,24)+R(40,60,300,30,TERRA)+T(190,62,'DEZEMBRO',34,IV,'Inter',800,4)+T(190,250,'8',150,G,'Lora')
    for dx in (110,270): g+=R(dx-10,-28,20,70,GOLD,10)
    g+=tio(640,260,.62,True,True,False)
    g+=P('M520 440Q640 400 760 440',st=GOLD,w=6)+R(560,430,160,40,SAND,20,G,4)+C(600,425,14,TERRA)+C(650,422,12,GOLD)
    return g
def r3():
    g=tio(470,300,.95,True,False,True,GOLD)
    g+=P('M40 40L230 230',st='#6B4A2E',w=24)+C(40,40,20,'#6B4A2E')
    for i,(x,y) in enumerate([(620,40),(720,90),(800,30)]): g+=P(f'M{x} {y}q12 -30 24 0t24 0',st=GOLD,w=7)+C(x+50,y-34,9,GOLD)
    g+=sweets(300,560,1.1)
    return g
def r4():
    g=tio(470,210,.75,True,True,True)
    g+=P('M80 470L200 410L320 470L260 540H140Z',INK)+P('M140 470L200 430L260 470',st='#4A5054',w=6)
    g+=R(540,410,300,150,SAND,16,G,6)+R(670,410,40,150,TERRA)+R(540,470,300,30,TERRA)+P('M690 410Q640 350 610 390Q650 420 690 410Q740 350 770 390Q730 420 690 410',GOLD,G,4)
    return g
def reel(bg,acc,fg,inner):
    return page(1920,bg,f"""{bracket(acc)}{at(80,110,f'<span class=kick style="color:{acc}">VOCÊ SABIA? | ESPANHA</span>')}{inner}
    <div class=foot style="bottom:90px"><div class=l><img src="{LOGO}"><span class=n style="color:{fg}">Espanha Sem Segredo</span></div></div>""")
RR=[
 reel(G,GOLD,IV,title(f'O tronco que traz <span style="color:{GOLD};font-style:italic">presentes</span> no Natal',IV,240,104)+body('Na Catalunha, ele se chama <b>tió de Nadal</b>: um tronco “mágico” que faz parte das festas de fim de ano.',SAND,620,50)+sv(r1(),80,1000,920,640,'0 -40 920 640')),
 reel(IV,TERRA,G,title(f'Começa no dia da <span style="color:{TERRA};font-style:italic">Imaculada</span>',G,240,100)+body('Nesse dia, a família começa a “dar de jantar” ao tió e o cobre com uma mantinha para mantê-lo aquecido.',INK,520,50)+sv(r2(),80,900,920,640,'0 -40 920 600')),
 reel(TERRA,SAND,IV,title(f'Na noite de <span style="color:{SAND};font-style:italic">Natal</span>',IV,240,104)+body('Bate-se no tió com um bastão, cantando uma canção tradicional. Debaixo da manta aparecem doces: torrons, caramelos e bombons.',IV,420,50)+sv(r3(),80,800,920,860,'0 -40 920 700')),
 reel(G2,GOLD,IV,title(f'Carvão e <span style="color:{GOLD};font-style:italic">variantes</span>',IV,240,104)+body('Para quem se comportou mal, pode haver carvão. Na Franja, ele se chama <b>tronca de Nadal</b> e hoje também deixa pequenos brinquedos.',SAND,420,50)+sv(r4(),80,900,920,640,'0 0 920 600')),
 closing(1920,G,IV,GOLD,'Fonte: Ajuntament de Barcelona, “Tradicions de Nadal”<br>(barcelona.cat/nadal). Consulta em 03/12/2026.',logo=460,serif_sz=88,top=.17)]

async def main():
    sets={'noticia':(NOT,1350),'imigracao':(IMG,1350),'cultura':(RR,1920)}
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for k,(lst,h) in sets.items():
            pg=await b.new_page(viewport={'width':1080,'height':h})
            for i,htm in enumerate(lst):
                await pg.set_content(htm); await pg.wait_for_timeout(400)
                await pg.screenshot(path=OUT+f'{k}-{i+1}.png')
        await b.close()
asyncio.run(main())
