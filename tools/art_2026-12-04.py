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

# ======================= NOTÍCIA 04/12: TIE em Madri (rede e horários) =======================
def fingerprint(x,y,s=1,c=G,w=7):
    g=f'<g transform="translate({x} {y}) scale({s})">'
    for r in range(1,7):
        g+=P(f'M{-12*r} {10*r*.4}C{-12*r} {-16*r} {12*r} {-16*r} {12*r} {10*r*.4}',st=c,w=w)
    g+=P('M0 -8V40',st=c,w=w)+'</g>'
    return g
def nc_art():
    # cartão com impressão digital + calendário com SÁB destacado + sol/lua
    g=R(40,120,470,300,IV,30,GOLD,8)+R(80,170,150,190,SAND,16)+fingerprint(155,290,1.05,G,6)
    g+=P('M270 190H470M270 240H440M270 290H400',st=G,w=12,extra='opacity=".3"')+T(370,385,'NIE · TIE',34,TERRA,'Inter',800,4)
    g+=R(560,60,330,380,G2,24,GOLD,6)+R(560,60,330,80,GOLD,24)+R(560,110,330,30,GOLD)+T(725,122,'SÁBADO',36,G,'Inter',800,6)
    g+=C(725,270,80,IV)+P('M725 210V270L770 300',st=G,w=12)+T(725,405,'MANHÃ',30,IV,'Inter',800,8)
    return g
def n_cover():
    inner=f"""{bracket(GOLD)}{kick('Notícia · Madri',GOLD)}
    {title(f'TIE em Madri: mais unidades e <span style="color:{GOLD};font-style:italic">atendimento aos sábados</span>',IV,175,86)}
    {body('A Jefatura Superior de Policía de Madrid ampliou a rede e os horários para impressões digitais e entrega da TIE.',SAND,560,40,880)}
    <div class=abs style="left:80px;top:760px;width:920px;height:420px;border-radius:36px;background:{G2}"></div>
    {sv(nc_art(),110,770,860,400,'0 40 920 430')}
    {foot(IV)}{at(780,1240,f'<span class=kick style="color:{GOLD};font-size:26px">Deslize →</span>',240)}"""
    return page(1350,G,inner)
def pins():
    g=P('M120 380C60 300 140 120 300 140C420 60 600 90 700 170C820 180 880 300 800 400C700 470 520 440 420 460C300 480 180 450 120 380Z',SAND,G,6)
    pts=[(220,300),(300,220),(380,330),(460,200),(520,300),(600,240),(660,340),(330,400),(560,400),(720,280)]
    for x,y in pts: g+=P(f'M{x} {y}c-22 -26 -22 -58 0 -58s22 32 0 58Z',G)+C(x,y-36,8,IV)
    g+=P('M640 140c-40 -46 -40 -110 0 -110s40 64 0 110Z',TERRA,G,5)+C(640,70,16,IV)+R(560,0,0,0,IV)
    g+=R(40,30,250,90,TERRA,45)+T(165,90,'+1 NOVA',36,IV,'Inter',800,4)
    return g
def daynight():
    g=R(40,60,400,360,IV,30,G,6)+C(240,220,80,GOLD)
    for i in range(8):
        a=i*math.pi/4; g+=P(f'M{240+105*math.cos(a):.0f} {220+105*math.sin(a):.0f}L{240+135*math.cos(a):.0f} {220+135*math.sin(a):.0f}',st=GOLD,w=12)
    g+=T(240,395,'MANHÃ',32,G,'Inter',800,8)
    g+=R(480,60,400,360,G,30,GOLD,6)+P('M720 140A90 90 0 1 0 760 310A110 110 0 1 1 720 140Z',SAND)
    for x,y in [(580,140),(820,120),(600,300),(840,320)]: g+=C(x,y,8,GOLD)
    g+=T(680,395,'TARDE',32,IV,'Inter',800,8)
    return g
def week():
    g=''; days=['SEG','TER','QUA','QUI','SEX','SÁB']
    for i,d in enumerate(days):
        x=20+i*150; hi=(d=='SÁB')
        g+=R(x,80,130,200,TERRA if hi else IV,18,G,6)+T(x+65,140,d,32,IV if hi else G,'Inter',800,4)
        g+=C(x+65,215,30,GOLD if hi else SAND)
    g+=R(130,330,660,90,G,45)+T(460,390,'20 DE 22 UNIDADES',38,IV,'Inter',800,4)
    return g
def nailhand():
    g=R(60,40,380,400,IV,30,G,6)+fingerprint(250,240,2.2,G,7)
    g+=R(500,90,380,240,G2,26,GOLD,8)+R(530,120,110,140,SAND,12)+C(585,180,30,G)+P('M550 250C550 212 620 212 620 250Z',G)
    g+=P('M670 140H850M670 185H820M670 230H780',st=SAND,w=11)+T(690,305,'TIE',40,GOLD,'Inter',800,8)
    g+=R(500,360,380,80,TERRA,40)+T(690,412,'CITA PRÉVIA',32,IV,'Inter',800,6)
    return g
def nslide(bg,fg,acc,panel,k,big,art,tt,tx,big_sz=120):
    inner=f"""{bracket(acc)}{kick(k,acc)}
    {at(80,150,f'<div class=serif style="font-size:{big_sz}px;line-height:1.02;font-weight:700;color:{acc}">{big}</div>')}
    <div class=abs style="left:80px;top:400px;width:920px;height:440px;border-radius:36px;background:{panel}"></div>
    {sv(art,110,420,860,400,'0 0 920 470')}
    {title(tt,fg,880,58)}{body(tx,fg,960,38)}{foot(fg)}"""
    return page(1350,bg,inner)
NOT=[n_cover(),
 nslide(IV,G,TERRA,SAND,'A rede','22 unidades',pins(),'Uma unidade nova','Com a nova unidade de San Sebastián de los Reyes, a rede de documentação de estrangeiros na Comunidade de Madri passa de 21 para 22 unidades.'),
 nslide(SAND,G,TERRA,IV,'Dias úteis','Manhã e tarde',daynight(),'Segunda a sexta','A partir de dezembro, o horário geral da rede passa a ser de segunda a sexta, de manhã e à tarde.'),
 nslide(G,IV,GOLD,G2,'Sábados','Sábado de manhã',week(),'Exceções: Alcalá e Colmenar','20 das 22 unidades abrem aos sábados de manhã. Ficam de fora Alcalá de Henares, por obras, e Colmenar Viejo.',110),
 nslide(TERRA,IV,SAND,IV,'Para que serve','Mais citas',nailhand(),'Impressões digitais e TIE','O objetivo é ampliar a oferta de citas para a toma de huellas e a retirada da TIE. Confira horários e unidade ao marcar.'),
 closing(1350,G,IV,GOLD,'Fontes: ICAM, notícia de 02/12/2026, com base em comunicação da<br>Jefatura Superior de Policía de Madrid; ARC Legal Abogados (02/12/2026).<br>Consulta em 04/12/2026.')]

# ======================= IMIGRAÇÃO 04/12: Hoja 42 (menor não nascido na Espanha) =======================
def plane_family():
    g=P('M60 420Q300 260 520 320T880 200',st=GOLD,w=7,extra='stroke-dasharray="6 20"')
    g+=f'<g transform="translate(700 120) rotate(-18)">'+P('M-120 0L120 0L150 -14L120 -28H-60L-120 -70H-150L-110 -14Z',IV,G,5)+P('M-20 -14L-70 50H-30L40 -14Z',SAND,G,5)+'</g>'
    g+=R(110,250,150,170,TERRA,18,G,5)+R(150,220,70,40,'none',10,G,8)+P('M110 320H260',st=G,w=5)+C(140,430,12,G)+C(230,430,12,G)
    g+=person(360,370,G,1.25)+person(450,395,G2,.8)+P('M392 360L430 380',st=G,w=10)
    return g
def h_cover():
    inner=f"""{bracket(GOLD)}{kick('Imigração · Família',GOLD)}
    {title(f'Seu filho não nasceu na Espanha? <span style="color:{SAND};font-style:italic">Veja a residência do menor acompanhado</span>',IV,175,80)}
    <div class=abs style="left:0;top:690px;width:1080px;height:520px;background:{SAND}"></div>
    <div class=abs style="left:0;top:684px;width:1080px;height:8px;background:{GOLD}"></div>
    {sv(plane_family(),100,720,880,470,'0 40 920 470')}
    {foot(IV)}{at(780,1240,f'<span class=kick style="color:{GOLD};font-size:26px">Deslize →</span>',240)}"""
    return page(1350,G2,inner)
def three_cases():
    g=''
    for i,(lab,c) in enumerate([('FILHO MENOR',G),('COM DEFICIÊNCIA',G2),('SOB TUTELA',TERRA)]):
        x=20+i*300
        g+=R(x,40,270,400,IV,24,c,6)+person(x+95,230,c,1.2)+person(x+185,262,GOLD,.75)
        g+=R(x+20,350,230,60,c,30)+T(x+135,390,lab,19 if len(lab)>14 else 24,IV,'Inter',800,2)
    return g
def hourglass():
    g=R(60,40,520,170,IV,20,G,6)+R(60,250,520,170,IV,20,G,6)
    for row,(y,yr) in enumerate([(40,'1º ANO'),(250,'2º ANO')]):
        g+=T(160,y+100,yr,34,TERRA,'Inter',800,4)
        for j in range(6): g+=R(260+j*50,y+60,36,60,G if True else SAND,6)
    g+=P('M680 40H860M680 420H860M700 40C700 170 840 170 840 230C840 290 700 290 700 420M840 40C840 170 700 170 700 230C700 290 840 290 840 420',st=G,w=10)
    g+=P('M730 380H810L770 330Z',GOLD)+P('M740 90H800L770 150Z',GOLD)
    return g
def handhold():
    g=C(260,250,200,SAND)+person(200,280,G,2.2)+person(380,330,TERRA,1.3)+P('M270 300Q320 330 350 320',st=G,w=18)
    g+=R(560,90,320,300,IV,24,G,6)+T(720,170,'EM TRÂMITE',30,TERRA,'Inter',800,4)+P('M610 240H830M610 290H790',st=G,w=12,extra='opacity=".3"')+C(820,350,42,GOLD)+P('M800 350L815 365L842 335',st=G,w=8)
    return g
def schoolbag():
    g=R(60,120,260,300,TERRA,40,G,6)+P('M120 120V80A70 70 0 0 1 260 80V120',st=G,w=12)+R(100,250,180,110,SAND,20,G,5)
    g+=R(380,60,230,320,IV,14,G,6)+T(495,140,'EX-25',48,G,'Lora')+P('M420 200H570M420 250H570M420 300H520',st=G,w=9,extra='opacity=".35"')
    g+=P('M680 250L780 170L880 250V420H680Z',G2,G,5)+R(755,330,50,90,GOLD,6)
    for i in range(3): g+=C(700+i*40,110,30,GOLD,G,4)
    return g
def pin_calendar():
    g=P('M220 430C110 300 90 220 90 170A130 130 0 0 1 350 170C350 220 330 300 220 430Z',G,GOLD,6)+C(220,170,60,IV)+T(220,190,'EX',40,G,'Inter',800,2)
    g+=R(430,60,440,360,IV,24,G,6)+R(430,60,440,90,TERRA,24)+R(430,120,440,30,TERRA)+T(650,124,'VIGÊNCIA',34,IV,'Inter',800,6)
    g+=T(650,330,'5 anos',110,G,'Lora')
    return g
def islide(bg,fg,acc,top,k,art,tt,tx,tsz=64):
    inner=f"""<div class=abs style="left:0;top:0;width:1080px;height:660px;background:{top}"></div>
    <div class=abs style="left:80px;top:656px;width:200px;height:10px;background:{acc}"></div>
    {bracket(acc)}{kick(k,IV if top in (G,G2,TERRA) else G)}
    {sv(art,80,170,920,460,'0 0 920 480')}
    {title(tt,fg,720,tsz)}{body(tx,fg,820,40)}{foot(fg)}"""
    return page(1350,bg,inner)
IMG=[h_cover(),
 islide(IV,G,TERRA,SAND,'Para quem é',three_cases(),'Não nascido na Espanha','Filho menor e solteiro de pai ou mãe com residência legal, filho maior com deficiência que não possa prover suas necessidades, ou menor acompanhado pelo tutor legal.'),
 islide(G,IV,GOLD,G2,'Requisito central',hourglass(),'Dois anos na Espanha','Permanência contínua e ininterrupta na Espanha nos dois anos anteriores ao pedido. Em idade de escolarização obrigatória, comprovar a matrícula.'),
 islide(SAND,G,TERRA,IV,'Quem pede',handhold(),'Pai, mãe ou tutor','Um dos progenitores com autorização de residência apresenta o pedido. Pode ser feito enquanto a autorização do progenitor ou tutor ainda está em trâmite.'),
 islide(IV,G,TERRA,G,'Documentos',schoolbag(),'O que apresentar','EX-25, passaportes, certidão de nascimento ou tutela, prova dos dois anos, matrícula, autorização do outro progenitor, meios econômicos e moradia. Taxa: modelo 790, código 052.',60),
 islide(TERRA,IV,SAND,SAND,'Onde pedir e depois',pin_calendar(),'Oficina ou sede eletrônica','Oficina de Extranjería da província ou sede de Política Territorial. A ficha oficial prevê resolução em 1 mês. Vale 5 anos; a TIE se pede em até 1 mês.',60),
 closing(1350,G,IV,GOLD,'Fonte: Ministerio de Inclusión, Seguridad Social y Migraciones,<br>Hoja informativa 42 (atualizada em maio de 2025).<br>Consulta em 04/12/2026.')]

# ======================= REEL 04/12: Los Seises de Sevilha =======================
def dancer(x,y,s=1,body_c=IV,acc=GOLD,arms=1):
    g=f'<g transform="translate({x} {y}) scale({s})">'
    g+=C(0,-150,34,SAND,G,4)+P('M-34 -160Q0 -200 34 -160Q20 -150 0 -150Q-20 -150 -34 -160Z',G)  # cabelo
    g+=P('M-48 -110H48L60 30H-60Z',body_c,G,5)+P('M-60 30L-70 110H-20L0 50L20 110H70L60 30Z',G2,G,5)
    g+=P('M-30 -110L0 -80L30 -110',st=acc,w=8)+R(-60,20,120,14,acc,6)
    if arms: g+=P('M-48 -100L-110 -170M48 -100L110 -170',st=G,w=14)+C(-114,-176,14,TERRA)+C(114,-176,14,TERRA)
    else: g+=P('M-48 -100L-100 -40M48 -100L100 -40',st=G,w=14)
    g+=P('M-40 110V170M40 110V170',st=G,w=14)+P('M-56 175H-26M26 175H56',st=INK,w=12)
    g+='</g>'
    return g
def cathedral():
    g=R(380,40,120,520,SAND,0,G,5)+P('M370 40L440 -60L510 40Z',GOLD,G,5)+R(415,-110,50,50,GOLD,6)
    for y in (100,200,300,400): g+=P(f'M410 {y+60}V{y}A30 30 0 0 1 470 {y}V{y+60}',st=G,w=5)
    g+=R(40,260,340,300,IV,0,G,5)+R(500,260,380,300,IV,0,G,5)
    for x in (80,170,260,540,630,720,810): g+=P(f'M{x} 520V380A30 30 0 0 1 {x+60} 380V520',SAND,G,4)
    g+=P('M40 260L210 180L380 260M500 260L690 180L880 260',st=G,w=6)
    return g
def s1(): return cathedral()+dancer(110,700,.95)+dancer(810,700,.95)+P('M60 760H860',st=GOLD,w=10)
def s2():
    g=''
    for i in range(10):
        x=70+i*86
        g+=dancer(x,300,.5,IV if i%2==0 else SAND,GOLD,0)
    g+=R(250,420,420,130,G,24,GOLD,6)+T(460,505,'9 a 12 anos',64,IV,'Lora')
    return g
def s3():
    g=R(40,20,300,330,IV,24,G,8)+R(40,20,300,90,TERRA,24)+R(40,80,300,30,TERRA)+T(190,84,'DEZEMBRO',34,IV,'Inter',800,4)+T(190,280,'8',150,G,'Lora')
    for dx in (110,270): g+=R(dx-10,-8,20,70,GOLD,10)
    g+=C(640,330,250,G2)+dancer(640,370,1.15,SAND,GOLD,1)
    for x,y in [(500,80),(800,60),(860,200)]: g+=C(x,y,10,GOLD)
    g+=P('M440 600H860',st=GOLD,w=10)
    return g
def castanet(x,y,s=1,rot=0,c=G2):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'+'<ellipse cx="0" cy="40" rx="90" ry="110" fill="'+c+'" stroke="'+G+'" stroke-width="6"/>'+'<ellipse cx="0" cy="50" rx="50" ry="64" fill="none" stroke="'+GOLD+'" stroke-width="5"/>'+P('M-30 -60Q0 -110 30 -60',st=TERRA,w=12)+C(0,-82,14,TERRA)+'</g>'
def s4():
    g=castanet(300,250,1.25,-14)+castanet(560,260,1.25,14,TERRA)
    for i,(x,y) in enumerate([(160,80),(720,70),(800,200),(120,260)]): g+=P(f'M{x} {y}q14 -30 28 0t28 0',st=GOLD,w=7)
    g+=R(230,520,460,110,IV,55,G,6)+T(460,595,'1667',72,G,'Lora')
    return g
def reel(bg,acc,fg,inner):
    return page(1920,bg,f"""{bracket(acc)}{at(80,110,f'<span class=kick style="color:{acc}">VOCÊ SABIA? | ESPANHA</span>')}{inner}
    <div class=foot style="bottom:90px"><div class=l><img src="{LOGO}"><span class=n style="color:{fg}">Espanha Sem Segredo</span></div></div>""")
RR=[
 reel(TERRA,SAND,IV,title(f'Meninos que dançam <span style="color:{SAND};font-style:italic">dentro da catedral</span>',IV,240,104)+body('Em Sevilha, os <b>Seises</b> dançam diante do altar da Catedral, com castanholas, em festas religiosas do ano.',IV,620,50)+sv(s1(),80,960,920,760,'0 -130 920 920')),
 reel(IV,TERRA,G,title(f'Dez meninos de <span style="color:{TERRA};font-style:italic">9 a 12 anos</span>',G,240,104)+body('Apesar do nome, hoje são dez. Como dançarinos, aparecem em documentos da Catedral desde pelo menos <b>1508</b>.',INK,520,50)+sv(s2(),80,860,920,620,'0 80 920 520')),
 reel(G,GOLD,IV,title(f'Três vezes <span style="color:{GOLD};font-style:italic">por ano</span>',IV,240,104)+body('Na oitava do Corpus, na oitava da Imaculada (8 de dezembro, feriado nacional) e no tríduo de Carnaval. Na Imaculada, o traje é azul-celeste.',SAND,420,50)+sv(s3(),80,820,920,700,'0 -20 920 660')),
 reel(G2,GOLD,IV,title(f'Castanholas <span style="color:{GOLD};font-style:italic">desde 1667</span>',IV,240,104)+body('Os primeiros Seises dançavam com lanças, espadas ou guizos. As castanholas aparecem em 1667; a dança da Imaculada passou a ser custeada em 1655.',SAND,560,50)+sv(s4(),80,1000,920,700,'0 0 920 660')),
 closing(1920,G,IV,GOLD,'Fontes: Catedral de Sevilla, “Los Seises” (catedraldesevilla.es);<br>BOE, festas laborais de 2026 (BOE-A-2025-21667). Consulta em 04/12/2026.',logo=460,serif_sz=88,top=.17)]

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
