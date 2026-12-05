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


# ======================= NOTÍCIA 05/12: Critério de Gestão 4/2026 =======================
def scales(x=460,y=60,s=1,pan_l=G,pan_r=TERRA):
    g=f'<g transform="translate({x} {y}) scale({s})">'
    g+=R(-12,40,24,330,G)+R(-110,360,220,40,G,12)+C(0,40,26,GOLD,G,5)
    g+=P('M-230 90L230 50',st=G,w=12)
    g+=P('M-230 90L-290 230M-230 90L-170 230M230 50L170 190M230 50L290 190',st=GOLD,w=5)
    g+=P('M-310 230Q-230 300 -150 230Z',pan_l,G,5)+P('M150 190Q230 260 310 190Z',pan_r,G,5)
    g+='</g>'
    return g
def doc(x,y,w,h,label,c=IV,lc=G):
    return R(x,y,w,h,c,18,G,6)+R(x,y,w,64,lc,18)+R(x,y+40,w,24,lc)+T(x+w/2,y+46,label,30,IV,'Inter',800,4)+P(f'M{x+40} {y+120}H{x+w-40}M{x+40} {y+170}H{x+w-70}M{x+40} {y+220}H{x+w-110}',st=G,w=10,extra='opacity=".3"')
def gavel(x,y,s=1):
    return f'<g transform="translate({x} {y}) rotate(-35) scale({s})">'+R(-90,-40,180,80,TERRA,16,G,6)+R(-110,-50,30,100,G,8)+R(80,-50,30,100,G,8)+R(-14,40,28,200,GOLD,10,G,5)+'</g>'
def nc2_art():
    g=doc(60,60,330,380,'CRITÉRIO 4/2026')+C(320,380,56,GOLD,G,6)+T(320,394,'30/11',30,G,'Inter',800,1)
    g+=gavel(700,220,1.15)+R(520,390,360,40,G,12)
    return g
def n_cover2():
    inner=f"""{bracket(GOLD)}{kick('Notícia · Extranjería',GOLD)}
    {title(f'O que muda após a <span style="color:{GOLD};font-style:italic">decisão do Supremo</span> sobre o Regulamento',IV,175,84)}
    {body('Extranjería publicou o Critério de Gestão 4/2026 com três ajustes na aplicação do Regulamento de Extranjería.',SAND,560,40,900)}
    <div class=abs style="left:0;top:770px;width:1080px;height:440px;background:{G2}"></div>
    <div class=abs style="left:0;top:764px;width:1080px;height:6px;background:{GOLD}"></div>
    {sv(nc2_art(),110,780,860,420,'0 40 920 450')}
    {foot(IV)}{at(780,1240,f'<span class=kick style="color:{GOLD};font-size:26px">Deslize →</span>',240)}"""
    return page(1350,G,inner)
def magnifier_case():
    g=R(60,60,380,360,IV,26,G,6)+person(250,260,G,1.6)+R(100,340,300,50,SAND,25)
    g+=C(640,210,140,'none',G,22)+C(640,210,118,SAND)+P('M740 310L860 430',st=G,w=34)
    g+=T(640,190,'CASO',44,G,'Inter',800,6)+T(640,245,'A CASO',44,TERRA,'Inter',800,6)
    return g
def plane_home():
    g=P('M80 400L80 240L220 140L360 240V400Z',SAND,G,6)+R(180,300,80,100,TERRA,6)+R(110,260,50,50,IV,4,G,4)+R(280,260,50,50,IV,4,G,4)
    g+=P('M380 300Q560 80 760 200',st=GOLD,w=7,extra='stroke-dasharray="4 20"')+P('M760 200Q820 300 700 400',st=GOLD,w=7,extra='stroke-dasharray="4 20"')
    g+=f'<g transform="translate(700 150) rotate(20)">'+P('M-110 0L110 0L136 -12L110 -26H-54L-110 -64H-136L-100 -12Z',IV,G,5)+P('M-18 -12L-62 44H-26L36 -12Z',SAND,G,5)+'</g>'
    g+=R(560,370,300,70,G,35)+T(710,418,'IDA E VOLTA',30,IV,'Inter',800,4)
    return g
def harvest():
    g=''
    for i,(lab,c) in enumerate([('PRI',G2),('VER',GOLD),('OUT',TERRA),('INV',G)]):
        x=40+i*110; g+=R(x,40,90,120,c,14)+T(x+45,115,lab,28,IV,'Inter',800,2)
    g+=P('M40 260H480V420H40Z',SAND,G,6)+P('M40 310H480M40 360H480',st=G,w=5)
    for x in (110,200,290,380): g+=C(x,240,34,TERRA,G,4)+P(f'M{x} 206q8 -22 22 -26',st=G2,w=8)
    g+=R(560,120,320,300,IV,20,G,6)+R(560,120,320,70,G,20)+R(560,160,320,30,G)+T(720,170,'ETT',40,IV,'Inter',800,8)
    for r in range(2):
        for c_ in range(3): g+=R(600+c_*95,220+r*90,70,60,SAND,8)
    return g
def stamp_doc():
    g=doc(80,40,380,400,'INSTRUÇÃO',IV,G2)
    g+=C(620,170,120,'none',TERRA,12)+C(620,170,92,'none',TERRA,5)+T(620,160,'NÃO MUDA',30,TERRA,'Inter',800,2)+T(620,200,'O TEXTO',30,TERRA,'Inter',800,2)
    g+=R(520,340,360,90,GOLD,45)+T(700,398,'APLICAÇÃO',36,G,'Inter',800,6)
    return g
def nslide2(bg,fg,acc,panel,k,tt,tx,art):
    inner=f"""{bracket(acc)}{kick(k,acc)}
    {title(tt,fg,160,72,860)}{rule(400,acc)}{body(tx,fg,440,40,900)}
    <div class=abs style="left:80px;top:760px;width:920px;height:440px;border-radius:36px 36px 0 0;background:{panel};border-bottom:8px solid {acc}"></div>
    {sv(art,110,770,860,420,'0 20 920 450')}
    {foot(fg)}"""
    return page(1350,bg,inner)
NOT=[n_cover2(),
 nslide2(IV,G,TERRA,SAND,'Antecedentes penais','Sem negação automática','Para familiares de espanhóis, ter antecedentes penais não leva, por si só, à negação da residência. A Administração deve avaliar cada caso individualmente.',scales()),
 nslide2(SAND,G,TERRA,IV,'Menor nascido na Espanha','Saídas justificadas','Cai a exigência de que o menor nunca tenha saído da Espanha. Exige-se residência efetiva e habitual desde o nascimento; ausências temporárias e justificadas são avaliadas caso a caso.',plane_home()),
 nslide2(G,IV,GOLD,G2,'Trabalho de temporada','ETT podem contratar','As empresas de trabalho temporário (ETT) podem ser titulares de autorizações de residência e trabalho para atividades de temporada, cumprindo os requisitos do Regulamento.',harvest()),
 nslide2(TERRA,IV,SAND,IV,'Em resumo','Uma instrução interna','O critério orienta como as oficinas aplicam o Regulamento após a sentença do Supremo de 8 de julho de 2026. Cada caso depende da análise da Administração.',stamp_doc()),
 closing(1350,G,IV,GOLD,'Fontes: Ministerio de Inclusión, Criterios de gestión (lista oficial);<br>Poder Judicial, nota de 13/07/2026; ICAM (02/12/2026).<br>Consulta em 05/12/2026.')]

# ======================= IMIGRAÇÃO 05/12: Hoja 43 (tratamento médico de menores) =======================
def hospital():
    g=R(120,140,420,300,IV,10,G,6)+R(250,60,160,100,TERRA,10,G,6)+P('M330 80V140M300 110H360',st=IV,w=16)
    for r in range(2):
        for c_ in range(4): g+=R(150+c_*95,200+r*90,60,55,SAND,6,G,3)
    g+=R(290,370,80,70,G2,6)
    g+=P('M600 420Q700 200 860 150',st=GOLD,w=7,extra='stroke-dasharray="4 20"')
    g+=f'<g transform="translate(800 170) rotate(-25)">'+P('M-90 0L90 0L112 -10L90 -22H-44L-90 -54H-112L-82 -10Z',IV,G,5)+'</g>'
    g+=person(650,420,G,.9)+person(720,435,GOLD,.6)
    return g
def h43_cover():
    inner=f"""<div class=abs style="left:0;top:0;width:1080px;height:640px;background:{IV}"></div>
    {bracket(TERRA)}{kick('Imigração · Menores',TERRA)}
    {sv(hospital(),80,140,920,480,'0 40 920 460')}
    <div class=abs style="left:0;top:636px;width:1080px;height:8px;background:{GOLD}"></div>
    {title(f'Menor estrangeiro em <span style="color:{GOLD};font-style:italic">tratamento médico</span> na Espanha: como funciona',IV,700,76)}
    {body('Hoja 43 do Ministerio de Inclusión.',SAND,1060,38)}
    {foot(IV)}{at(780,1240,f'<span class=kick style="color:{GOLD};font-size:26px">Deslize →</span>',240)}"""
    return page(1350,G,inner)
def v_clock():
    g=C(230,230,190,IV,G,8)+T(230,250,'90',120,G,'Lora')+T(230,320,'DIAS',36,TERRA,'Inter',800,8)
    for i in range(12):
        a=i*math.pi/6; g+=P(f'M{230+160*math.cos(a):.0f} {230+160*math.sin(a):.0f}L{230+178*math.cos(a):.0f} {230+178*math.sin(a):.0f}',st=G,w=6)
    return g
def v_heart():
    g=C(230,230,190,SAND)+P('M230 360C100 270 70 190 110 140C150 90 210 110 230 150C250 110 310 90 350 140C390 190 360 270 230 360Z',TERRA,G,6)
    g+=P('M150 220H200L215 190L240 260L260 220H310',st=IV,w=10)
    return g
def v_org():
    g=P('M60 420V200L230 90L400 200V420Z',IV,G,6)+R(60,190,340,24,GOLD)
    for x in (100,180,260,340): g+=R(x-12,240,24,160,SAND,4,G,3)
    g+=C(230,150,30,TERRA)
    return g
def v_pact():
    g=R(40,60,380,320,IV,20,G,6)+P('M90 130H360M90 180H330M90 230H290',st=G,w=10,extra='opacity=".3"')
    g+=P('M90 320Q140 270 180 320T270 320',st=TERRA,w=7)
    g+=C(360,330,50,GOLD,G,5)+P('M335 330L352 348L385 312',st=G,w=9)
    return g
def v_calendar():
    g=R(40,60,380,340,IV,22,G,6)+R(40,60,380,80,G2,22)+R(40,110,380,30,G2)+T(230,118,'ANTES DA VIAGEM',28,IV,'Inter',800,3)
    g+=T(230,280,'3 a 4',100,G,'Lora')+T(230,350,'MESES',34,TERRA,'Inter',800,8)
    return g
def v_extend():
    g=R(40,80,380,90,SAND,45)+R(40,80,250,90,G,45)+T(165,138,'ESTADIA',28,IV,'Inter',800,3)
    g+=P('M300 125H400',st=GOLD,w=10)+P('M385 105L410 125L385 145',st=GOLD,w=10)
    g+=doc(80,220,300,220,'RELATÓRIO',IV,TERRA)
    return g
def hslide(bg,fg,acc,panel,k,art,tt,tx,tsz=64):
    inner=f"""<div class=abs style="left:0;top:0;width:470px;height:1350px;background:{panel}"></div>
    <div class=abs style="left:466px;top:0;width:8px;height:1350px;background:{acc}"></div>
    {bracket(acc)}
    {sv(art,10,420,450,460,'0 0 460 470')}
    {at(530,110,f'<span class=kick style="color:{acc}">{k}</span>',440)}
    <div class=abs style="left:530px;top:300px;width:470px;height:880px;display:flex;flex-direction:column;justify-content:center">
      <div class=serif style="font-size:{tsz}px;line-height:1.1;font-weight:700;color:{fg}">{tt}</div>
      <div style="width:110px;height:5px;background:{acc};margin:40px 0"></div>
      <div style="font-size:42px;line-height:1.45;color:{fg}">{tx}</div></div>
    <div class=foot style="left:530px"><div class=l><img src="{LOGO}"><span class=n style="color:{fg};font-size:26px">Espanha Sem Segredo</span></div></div>"""
    return page(1350,bg,inner)
IMG=[h43_cover(),
 hslide(IV,G,TERRA,G2,'O que é',v_clock(),'Viagem curta para se tratar','Deslocamento temporário de menor estrangeiro à Espanha, por até 90 dias, para tratamento médico, dentro de um programa humanitário. Pai, mãe ou tutor pode acompanhar.'),
 hslide(SAND,G,TERRA,G,'Quem promove',v_org(),'Entidade sem fins lucrativos ou poder público','Administração pública, associação ou fundação inscrita em registro público. É necessário relatório do órgão autonômico de proteção de menores.',56),
 hslide(G,IV,GOLD,SAND,'Compromissos',v_pact(),'Autorização e retorno','Quem tem a guarda autoriza expressamente. A entidade se compromete por escrito a facilitar o retorno. A família acolhedora declara que a estadia não visa adoção.'),
 hslide(IV,G,TERRA,TERRA,'Como pedir',v_calendar(),'De 3 a 4 meses antes','A entidade apresenta o EX-25 na Oficina de Extranjería ou na sede eletrônica. Taxa: modelo 790, código 052. O visto é emitido pelo consulado no país de origem.'),
 hslide(TERRA,IV,SAND,IV,'Se precisar ficar',v_extend(),'Prorrogação','Pede-se antes do fim da estadia, com relatório médico. Pode haver autorização excepcional de residência pelo tempo necessário, até 1 ano renovável.'),
 closing(1350,G,IV,GOLD,'Fonte: Ministerio de Inclusión, Seguridad Social y Migraciones,<br>Hoja informativa 43 (atualizada em agosto de 2025).<br>Consulta em 05/12/2026.')]

# ======================= REEL 05/12: Olentzero =======================
def tree(x,y,s=1,c=G2):
    return f'<g transform="translate({x} {y}) scale({s})">'+P('M0 -220L90 -60H50L120 60H-120L-50 -60H-90Z',c,G,5)+R(-14,60,28,60,TERRA)+'</g>'
def charcoal_man(x,y,s=1):
    g=f'<g transform="translate({x} {y}) scale({s})">'
    g+=P('M-90 -40Q0 -90 90 -40L110 200H-110Z',INK,G,5)                  # casaco
    g+=R(-110,90,220,22,GOLD,6)                                          # faixa
    g+=C(0,-110,62,SAND,G,5)+P('M-62 -96Q-50 -20 0 -10Q50 -20 62 -96Q40 -60 0 -60Q-40 -60 -62 -96Z',IV,G,4)  # barba
    g+=C(-22,-124,7,INK)+C(22,-124,7,INK)+P('M-70 -150Q0 -200 70 -150Z',INK,GOLD,4)
    g+=P('M90 -30L170 70',st=INK,w=26)+'<ellipse cx="200" cy="120" rx="80" ry="95" fill="'+SAND+'" stroke="'+G+'" stroke-width="6"/>'+P('M160 40Q200 20 240 40',st=G,w=8)
    g+=P('M-60 200V270M60 200V270',st=INK,w=26)+'</g>'
    return g
def fire(x,y,s=1):
    return f'<g transform="translate({x} {y}) scale({s})">'+P('M0 -140C60 -80 70 -30 40 20C70 0 80 -30 76 -50C110 0 90 80 0 90C-90 80 -110 0 -76 -50C-80 -30 -70 0 -40 20C-70 -30 -60 -80 0 -140Z',TERRA,G,5)+P('M0 -60C30 -20 30 30 0 60C-30 30 -30 -20 0 -60Z',GOLD)+P('M-110 100H110M-80 125H80',st=INK,w=16)+'</g>'
def o1():
    g=tree(120,330,1)+tree(800,320,1.1)+tree(250,400,.7,G2)+charcoal_man(470,380,1.3)
    for x,y in [(80,40),(860,60),(620,20)]: g+=P(f'M{x} {y}l10 24 26 2-20 16 8 26-24-14-24 14 8-26-20-16 26-2Z',GOLD)
    return g
def o2():
    g=C(460,330,300,G2)+tree(250,420,.9,G)+tree(680,420,.9,G)
    g+=P('M380 520Q460 440 540 520Z',SAND,G,5)+C(460,470,36,IV,G,4)+P('M400 520H520',st=G,w=5)
    g+=P('M200 170Q460 40 720 170',st=GOLD,w=8)+C(460,110,40,GOLD)
    for x,y in [(300,200),(620,200),(460,240)]: g+=C(x,y,9,SAND)
    return g
def o3():
    g=R(80,160,380,380,SAND,0,G,6)+P('M60 160L270 20L480 160Z',TERRA,G,6)
    for x,y in [(130,230),(330,230),(130,380),(330,380)]: g+=R(x,y,90,90,IV,6,G,4)
    g+=fire(280,150,.75)+charcoal_man(610,300,1.05)
    return g
def candy(x,y,c,rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot})">'+'<ellipse cx="0" cy="0" rx="34" ry="24" fill="'+c+'" stroke="'+G+'" stroke-width="4"/>'+P('M-34 0L-60 -18V18Z',c,G,4)+P('M34 0L60 -18V18Z',c,G,4)+'</g>'
def letter(x,y,rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot})">'+R(-70,-48,140,96,IV,8,G,5)+P('M-70 -48L0 10L70 -48',st=G,w=5)+'</g>'
def o4():
    g=charcoal_man(260,330,1.0)
    g+=f'<g transform="translate(620 330)">'+P('M-80 -30Q0 -80 80 -30L100 200H-100Z',TERRA,G,5)+C(0,-100,56,SAND,G,5)+P('M-60 -110Q0 -190 60 -110Q40 -140 0 -140Q-40 -140 -60 -110Z',INK)+P('M-50 -40Q0 0 50 -40',st=GOLD,w=8)+P('M-60 200V260M60 200V260',st=INK,w=24)+'</g>'
    for i,(x,y,c,r) in enumerate([(420,60,GOLD,-20),(520,20,TERRA,15),(780,80,G2,-10),(120,40,GOLD,20)]): g+=candy(x,y,c,r)
    g+=letter(460,520,-8)+letter(820,520,10)+R(0,580,920,14,GOLD,7)
    return g
def reel(bg,acc,fg,inner):
    return page(1920,bg,f"""{bracket(acc)}{at(80,110,f'<span class=kick style="color:{acc}">VOCÊ SABIA? | ESPANHA</span>')}{inner}
    <div class=foot style="bottom:90px"><div class=l><img src="{LOGO}"><span class=n style="color:{fg}">Espanha Sem Segredo</span></div></div>""")
RR=[
 reel(G,GOLD,IV,title(f'O carvoeiro que <span style="color:{GOLD};font-style:italic">traz presentes</span>',IV,240,104)+body('No País Basco, no Natal, quem leva presentes às crianças é o <b>Olentzero</b>, figura lendária retratada como carvoeiro.',SAND,620,50)+sv(o1(),80,960,920,760,'0 -40 920 720')),
 reel(IV,TERRA,G,title(f'Criado por <span style="color:{TERRA};font-style:italic">Amalur</span>',G,240,104)+body('Segundo a lenda, foi abandonado num bosque ainda bebê. Amalur, a “mãe terra”, o encontrou e o deixou com um casal do campo.',INK,520,50)+sv(o2(),80,940,920,700,'0 20 920 620')),
 reel(TERRA,SAND,IV,title(f'Um herói <span style="color:{SAND};font-style:italic">imortal</span>',IV,240,104)+body('Já adulto, levava presentes aos órfãos. Salvou crianças de um incêndio e, conforme a lenda, Amalur o tornou imortal.',IV,520,50)+sv(o3(),80,940,920,700,'0 0 920 620')),
 reel(G2,GOLD,IV,title(f'Noite de <span style="color:{GOLD};font-style:italic">24 de dezembro</span>',IV,240,104)+body('Olentzero e <b>Mari Domingi</b>, uma pastora da mitologia basca, percorrem as ruas jogando balas, e as crianças entregam suas cartas.',SAND,520,50)+sv(o4(),80,960,920,700,'0 -20 920 640')),
 closing(1920,G,IV,GOLD,'Fonte: Turismo Euskadi (Governo Basco), “Olentzero y Mari Domingi”<br>e “Descubriendo el origen de Olentzero y Mari Domingi”. Consulta em 05/12/2026.',logo=460,serif_sz=88,top=.17)]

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
