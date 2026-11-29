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

# ============ NOTICIA: depois do voto (hemiciclo + trilha do calendário) ============
def hemi(cx,cy,r0,gap,counts,dr,cols):
    g=''
    for k,n in enumerate(counts):
        r=r0+k*gap
        for i in range(n):
            a=math.pi-(math.pi*i/(n-1)); f=i/(n-1)
            c=cols[int((f*7+k%2)) % len(cols)]
            g+=C(f'{cx+r*math.cos(a):.1f}',f'{cy-r*math.sin(a):.1f}',dr,c)
    return g
# 350 assentos
SEATS=[22,25,28,31,34,37,40,42,44,47]
assert sum(SEATS)==350
def trail(on,fg,acc,bg):
    labs=['29/11','23/12','Proposta','Votação','Governo']
    g=P('M70 40H838',st=acc,w=6)
    for i,l in enumerate(labs):
        x=70+i*192
        g+=C(x,40,26 if i==on else 15,acc if i<=on else bg,acc,6)
        g+=T(x,108,l,30 if i==on else 26,fg,'Inter',800 if i==on else 500)
    return svg('0 0 920 130',g,920,130,'left:80px;top:1085px')
def nart_cal():
    g=R(250,30,420,370,IV,34,GOLD,10)+P('M250 64Q250 30 284 30H636Q670 30 670 64V125H250Z',TERRA)
    for x in (340,580): g+=R(x-13,2,26,76,GOLD,13)
    g+=T(460,100,'DEZEMBRO',40,IV,'Inter',800,6)+T(460,290,'23',170,G,'Lora')+T(460,365,'10h',54,TERRA,'Lora')
    for x in (110,810):
        g+=P(f'M{x-80} 190L{x} 135L{x+80} 190Z',GOLD)+''.join(R(x-62+i*50,205,24,150,SAND,6) for i in range(3))+R(x-80,368,160,26,GOLD,8)
    return g
def nart_crown():
    g=P('M300 235L270 70L375 145L460 35L545 145L650 70L620 235Z',GOLD)+R(300,245,320,52,GOLD,10)
    for x,y in [(270,70),(460,35),(650,70)]: g+=C(x,y,20,IV)
    for x in (380,460,540): g+=C(x,271,14,TERRA)
    for i,c in enumerate([G,G2,TERRA,G,G2]): g+=person(140+i*160,360,c,.9)
    g+=P('M120 420H800',st=G,w=10)
    return g
def nart_major():
    g=''
    for x,n,l1,l2,c in [(40,'176','1ª VOTAÇÃO','maioria absoluta',G),(520,'Sim &gt; Não','48 HORAS DEPOIS','maioria simples',G2)]:
        g+=R(x,40,360,360,c,36,GOLD,8)+T(x+180,115,l1,28,IV,'Inter',800,3)+T(x+180,265,n,130 if n=='176' else 58,GOLD,'Lora')+T(x+180,355,l2,32,IV,'Inter',600)
    g+=P('M418 220H500M470 188L504 220L470 252',st=TERRA,w=14)
    return g
def nart_hour():
    g=R(110,30,300,34,G,14)+R(110,376,300,34,G,14)+P('M140 64H380C380 150 292 175 285 220C292 265 380 290 380 376H140C140 290 228 265 235 220C228 175 140 150 140 64Z',IV,G,10)
    g+=P('M170 120H350C330 165 275 180 260 212C245 180 190 165 170 120Z',GOLD)+P('M165 372C185 300 335 300 355 372Z',GOLD)+P('M260 212V330',st=GOLD,w=7)
    g+=T(650,225,'2',230,IV,'Lora')+T(650,310,'meses',70,SAND,'Lora')
    g+=P('M500 380H800',st=GOLD,w=8)
    return g
def nart_acting():
    g=R(190,70,440,320,SAND,26)+R(150,360,520,46,TERRA,14)
    g+=P('M230 140H590',st=G,w=14)+P('M230 190H500M230 235H540',st=GOLD,w=12)
    g+=C(720,200,120,IV,GOLD,14)+P('M720 125V200L775 235',st=G,w=16)
    g+=R(260,285,300,62,G,12)+T(410,328,'EM FUNÇÕES',34,IV,'Inter',800,3)
    return g
def nslide(bg,fg,acc,k,art,tt,tx,step,tsz=70):
    inner=f"""{bracket(acc)}{kick(k,acc)}
    {svg('0 0 920 440',art,920,440,'left:80px;top:190px')}
    {title(tt,fg,655,tsz,920)}{rule(770,acc)}{body(tx,fg,808,42)}
    {trail(step,fg,acc,bg)}{foot(fg)}"""
    return page(1350,bg,inner)
def n_cover():
    h=hemi(460,455,150,31,SEATS,10.2,[G,TERRA,G2,GOLD])
    h+=T(460,420,'350',96,G,'Lora')+T(460,462,'DEPUTADOS',24,TERRA,'Inter',800,5)
    inner=f"""{bracket(TERRA)}{kick('Notícia · Espanha · 29/11',TERRA)}
    {title(f'A Espanha vota hoje.<br><span style="color:{TERRA};font-style:italic">E o que acontece depois?</span>',G,185,86)}
    {body('O caminho até o novo Governo',G,535,42)}
    {svg('0 0 920 480',h,980,511,'left:50px;top:640px')}
    {foot(G)}{at(780,1190,f'<span class=kick style="color:{TERRA};font-size:26px">Deslize →</span>',240)}"""
    return page(1350,IV,inner)
NOT=[n_cover(),
 nslide(G,IV,GOLD,'Novas Câmaras',nart_cal(),'Sessão constitutiva','Congresso e Senado se constituem em <b>23 de dezembro, às 10h</b>. A Constituição manda convocar o Congresso em até 25 dias após a eleição.',1),
 nslide(IV,G,TERRA,'Candidato',nart_crown(),'O Rei propõe um nome','Antes, ele consulta representantes dos grupos com assento no Parlamento. A proposta passa pelo presidente do Congresso.',2),
 nslide(TERRA,IV,SAND,'Investidura',nart_major(),'Duas chances de voto','Primeiro, maioria absoluta: <b>176 de 350</b>. Sem ela, nova votação 48 horas depois, e basta maioria simples.',3),
 nslide(G2,IV,GOLD,'Sem acordo',nart_hour(),'E se ninguém passar?','Podem vir novas propostas. Dois meses após a primeira votação sem investidura, o Rei dissolve as Câmaras e há novas eleições.',3),
 nslide(IV,G,TERRA,'Enquanto isso',nart_acting(),'Quem governa até lá','O Governo cessa após as eleições, mas <b>continua em funções</b> até a posse do novo Governo.',4),
 closing(1350,G,IV,GOLD,'Fontes: Constitución Española, arts. 68, 99 e 101 (Senado de España);<br>Real Decreto 806/2026, conforme Estrella Digital (28/11) e Demócrata;<br>Infobae (29/11). Consulta em 29/11/2026.')]

# ============ IMIGRACAO: mudança para não lucrativa (janela em arco) ============
def arch(inner,bg_arch,line):
    g=P('M60 640V330C60 150 240 40 460 40S860 150 860 330V640Z',bg_arch)+P('M36 640V330C36 135 228 16 460 16S884 135 884 330V640',st=line,w=5)
    return g+f'<g transform="translate(23 135) scale(.95)">{inner}</g>'+P('M10 640H910',st=line,w=8)
def card(x,y,c,lbl1,lbl2,rot):
    return f'<g transform="rotate({rot} {x+130} {y+90})">'+R(x,y,260,180,c,22,GOLD,7)+C(x+62,y+70,28,SAND)+P(f'M{x+24} {y+146}C{x+24} {y+92} {x+100} {y+92} {x+100} {y+146}Z',SAND)+T(x+180,y+76,lbl1,24,IV,'Inter',800)+T(x+180,y+112,lbl2,24,IV,'Inter',800)+P(f'M{x+130} {y+142}H{x+230}',st=GOLD,w=9)+'</g>'
def i_swap():
    g=card(120,150,TERRA,'CARTÃO','FAMILIAR',-7)+card(540,230,G,'NÃO','LUCRATIVA',6)
    g+=P('M400 145C500 70 640 100 680 190',st=GOLD,w=16)+P('M642 168L682 196L704 150',st=GOLD,w=16)
    return g
def i_family():
    g=P('M460 135V190M250 190H670M250 190V225M670 190V225',st=GOLD,w=9)+person(460,100,G,1.3)+person(250,310,TERRA,1.3)+person(670,310,G2,1.3)
    g+=R(150,390,200,60,TERRA,30)+T(250,430,'UE',36,IV,'Inter',800,4)+R(540,390,260,60,G,30)+T(670,430,'ESPANHOL',30,IV,'Inter',800,3)
    return g
def i_clean():
    g=P('M460 30L680 105V260C680 370 580 435 460 475C340 435 240 370 240 260V105Z',G,GOLD,12)+P('M355 250L430 325L575 180',st=IV,w=38)
    g+=C(710,370,78,TERRA)+T(710,368,'5',72,IV,'Lora')+T(710,410,'anos',28,IV,'Inter',700)
    return g
def i_means():
    g=R(110,150,380,270,G,36)+P('M130 150L420 75Q450 68 456 100V150',G2)+R(360,240,160,96,GOLD,22)+C(405,288,16,G)+T(240,310,'400%',80,IV,'Lora')+T(240,368,'IPREM/mês',30,SAND,'Inter',700)
    g+=R(570,100,240,320,SAND,26,G,9)+R(655,160,70,180,TERRA,10)+R(600,215,180,70,TERRA,10)+T(690,390,'SAÚDE',32,G,'Inter',800,4)
    return g
def i_form():
    g=f'<g transform="rotate(-5 300 250)">'+R(150,60,300,390,IV,18,G,9)+T(300,150,'EX-26',64,G,'Lora')+''.join(P(f'M195 {y}H405',st=SAND,w=16) for y in (215,265,315,365))+'</g>'
    g+=R(510,170,320,220,G,20)+R(535,195,270,160,IV,8)+P('M470 405H870',st=G,w=26)+T(670,265,'MERCURIO',34,TERRA,'Inter',800,2)+T(670,325,'790 · 052',36,G,'Lora')
    return g
def i_time():
    g=C(260,240,170,IV,TERRA,18)+T(260,262,'1',170,G,'Lora')+T(260,340,'mês',52,G,'Lora')+P('M455 240H515M492 215L520 240L492 265',st=GOLD,w=12)
    g+=R(540,140,320,210,G,24,GOLD,8)+T(620,205,'TIE',50,GOLD,'Lora')+R(575,235,80,85,SAND,10)+P('M685 250H825M685 285H795',st=IV,w=12)
    return g
def islide(bg,fg,acc,archbg,k,art,tt,tx,tsz=66):
    inner=f"""{bracket(acc)}{kick(k,acc)}
    {svg('0 0 920 660',arch(art,archbg,acc),860,617,'left:110px;top:170px')}
    <div class=abs style="left:80px;right:80px;top:812px;text-align:center"><div class=serif style="font-size:{tsz}px;line-height:1.12;font-weight:700;color:{fg}">{tt}</div><div style="width:120px;height:5px;background:{acc};margin:26px auto 28px"></div><div style="font-size:40px;line-height:1.42;color:{fg}">{tx}</div></div>{foot(fg)}"""
    return page(1350,bg,inner)
def i_cover():
    inner=f"""{bracket(TERRA)}{kick('Imigração',TERRA)}
    <div class=abs style="left:80px;right:80px;top:185px"><div class=serif style="font-size:76px;line-height:1.12;font-weight:700;color:{G}">Do cartão de familiar à residência <span style="color:{TERRA};font-style:italic">não lucrativa</span>: quando dá para mudar?</div></div>
    {svg('0 0 920 660',arch(i_swap(),G2,GOLD),920,660,'left:80px;top:545px')}
    {foot(G)}{at(780,1190,f'<span class=kick style="color:{TERRA};font-size:26px">Deslize →</span>',240)}"""
    return page(1350,SAND,inner)
IMG=[i_cover(),
 islide(G,IV,GOLD,SAND,'Quem a ficha abrange',i_family(),'Ponto de partida','Quem <b>deixou de ser titular</b> de cartão de familiar de cidadão da UE ou de autorização de familiar de espanhol.'),
 islide(IV,G,TERRA,SAND,'Requisitos',i_clean(),'Antecedentes','Sem antecedentes penais na Espanha e nos países de residência nos últimos 5 anos, nem ameaça à ordem pública.'),
 islide(TERRA,IV,SAND,IV,'Meios e seguro',i_means(),'Renda e saúde','<b>400% do IPREM</b> mensal para o titular e 100% por familiar. Seguro de saúde público ou privado autorizado na Espanha.'),
 islide(G2,IV,GOLD,SAND,'Como pedir',i_form(),'Oficina ou internet','Na Oficina de Extranjería ou pela sede Mercurio: formulário EX-26 e taxa 790, código 052, em 10 dias úteis após a admissão.'),
 islide(IV,G,TERRA,G2,'Depois do pedido',i_time(),'Prazos da ficha','Ela prevê resolução em 1 mês. A validade depende do documento anterior. TIE: até 1 mês após a notificação.'),
 closing(1350,G,IV,GOLD,'Fonte: Ministerio de Inclusión, Seguridad Social y Migraciones,<br>Hoja 57 (atualizada em setembro de 2025).<br>Consulta em 29/11/2026.')]

# ============ REEL: Misteri d'Elx (cúpula e palmeiral) ============
def star(x,y,r,c=GOLD): return f'<path d="M{x} {y-r}Q{x+r*.18} {y-r*.18} {x+r} {y}Q{x+r*.18} {y+r*.18} {x} {y+r}Q{x-r*.18} {y+r*.18} {x-r} {y}Q{x-r*.18} {y-r*.18} {x} {y-r}Z" fill="{c}"/>'
def palm(x,base,h,c=GOLD):
    t=base-h
    g=P(f'M{x} {base}Q{x+22} {base-h/2} {x} {t}',st=SAND,w=18)
    for dx,dy in [(-115,45),(-95,-35),(-30,-80),(50,-75),(105,-30),(118,48)]:
        g+=P(f'M{x} {t}Q{x+dx*.55} {t+dy-35} {x+dx} {t+dy}Q{x+dx*.45} {t+dy*.35} {x} {t}Z',c)
    return g+C(x-14,t+20,13,TERRA)+C(x+14,t+22,13,TERRA)
def pome(x,y,open_=True):
    """esfera dourada que se abre (descida do anjo)"""
    g=''
    for dx,rot in [(-95,-38),(-48,-18),(48,18),(95,38)]:
        g+=f'<ellipse cx="{x+dx}" cy="{y+40}" rx="42" ry="112" fill="{TERRA}" stroke="{GOLD}" stroke-width="9" transform="rotate({-rot} {x+dx} {y+40})"/>'
    g+=P(f'M{x-80} {y-45}Q{x} {y-150} {x+80} {y-45}Z',GOLD)
    # anjo com palma
    g+=P(f'M{x-18} {y+10}C{x-110} {y-30} {x-100} {y+70} {x-25} {y+70}ZM{x+18} {y+10}C{x+110} {y-30} {x+100} {y+70} {x+25} {y+70}Z',IV)
    g+=C(x,y-8,28,SAND)+P(f'M{x-46} {y+132}L{x} {y+22}L{x+46} {y+132}Z',IV)
    g+=P(f'M{x+42} {y+125}Q{x+58} {y+40} {x+40} {y-40}',st=GOLD,w=9)
    for k in range(4): g+=P(f'M{x+50} {y+60-k*28}l34 -26M{x+50} {y+60-k*28}l-20 -30',st=GOLD,w=6)
    return g
def e_cover(y):
    g=P('M40 930V430C40 190 230 40 440 40S840 190 840 430V930Z',G2,GOLD,12)
    for a in (-60,-36,-12,12,36,60):
        g+=P(f'M440 60Q{440+a*5.6:.0f} 200 {440+a*6.4:.0f} 480',st=GOLD,w=4,extra='opacity=".55"')
    g+=C(440,150,78,G,GOLD,10)+P('M405 80V455M475 80V455',st=SAND,w=7)
    g+=pome(440,550)
    for i in range(9):
        x=100+i*85; g+=R(x-9,830,18,100,IV,6)+P(f'M{x} 785C{x+22} 808 {x+16} 828 {x} 828S{x-22} 808 {x} 785Z',GOLD)
    return svg('0 0 880 940',g,880,940,f'left:100px;top:{y}px')
def e_basilica(y):
    g=palm(95,720,380)+palm(795,720,440)+palm(190,720,240,SAND)+palm(690,720,260,SAND)
    g+=R(250,430,380,290,SAND)+P('M300 360C300 130 580 130 580 360Z',G,GOLD,10)
    g+=''.join(P(f'M440 190Q{440+d} 240 {440+d*1.35:.0f} 358',st=GOLD,w=5) for d in (-80,-35,0,35,80))
    g+=R(285,355,310,78,IV,6)+''.join(P(f'M{x} 425V390Q{x+17} 368 {x+34} 390V425Z',TERRA) for x in (305,370,436,502,556) if x<560)+R(420,130,40,52,IV,6)+P('M440 130V80M420 98H460',st=GOLD,w=9)
    g+=P('M385 720V590Q440 520 495 590V720Z',TERRA)+C(440,490,26,G)+P('M30 722H850',st=GOLD,w=10)
    return svg('0 0 880 740',g,880,740,f'left:100px;top:{y}px')
def e_days(y):
    g=''
    for x,d,a,rot in [(40,'14','1º ATO',-4),(470,'15','2º ATO',4)]:
        g+=f'<g transform="rotate({rot} {x+185} 260)">'+R(x,70,370,420,IV,34,GOLD,10)+P(f'M{x} 104Q{x} 70 {x+34} 70H{x+336}Q{x+370} 70 {x+370} 104V170H{x}Z',G)+T(x+185,142,'AGOSTO',40,IV,'Inter',800,6)+T(x+185,345,d,190,G,'Lora')+T(x+185,440,a,40,TERRA,'Inter',800,5)+'</g>'
    for nx,ny in [(170,610),(430,570),(690,615)]:
        g+=f'<ellipse cx="{nx}" cy="{ny+70}" rx="36" ry="27" fill="{SAND}" transform="rotate(-20 {nx} {ny+70})"/>'+P(f'M{nx+31} {ny+60}V{ny-30}Q{nx+80} {ny-18} {nx+82} {ny+22}',st=SAND,w=12)
    return svg('0 0 880 720',g,880,720,f'left:100px;top:{y}px')
def e_stages(y):
    g=C(440,120,150,GOLD)+C(440,120,108,G2)+''.join(star(440+128*math.cos(math.radians(a)),120+128*math.sin(math.radians(a)),13,IV) for a in range(0,360,45))
    g+=P('M405 100V430M475 100V430',st=SAND,w=8)+f'<g transform="translate(440 250) scale(.78) translate(-440 -250)">{pome(440,300)}</g>'
    g+=R(110,500,660,50,SAND,10)+P('M150 550V620M730 550V620M440 550V620',st=SAND,w=22)
    for i,c in enumerate([IV,GOLD,IV,SAND,IV,GOLD,IV]):
        g+=person(170+i*90,455,c,.82)
    g+=T(780,90,'CÉU',34,IV,'Inter',800,4)+T(440,680,'TERRA',34,IV,'Inter',800,6)
    return svg('0 -70 880 760',g,880,760,f'left:100px;top:{y}px')
def reel(bg,acc,fg,inner):
    return page(1920,bg,f"""{bracket(acc)}{at(80,110,f'<span class=kick style="color:{acc}">VOCÊ SABIA? | ESPANHA</span>')}{inner}
    <div class=foot style="bottom:90px"><div class=l><img src="{LOGO}"><span class=n style="color:{fg}">Espanha Sem Segredo</span></div></div>""")
RR=[
 reel(G,GOLD,IV,title(f'Em Elche, um drama <span style="color:{GOLD};font-style:italic">todo cantado</span> ganha vida numa basílica',IV,240,92)+e_cover(740)),
 reel(TERRA,SAND,IV,title(f'O <span style="color:{SAND};font-style:italic">Misteri d’Elx</span>',IV,240,108)+body('Drama sacro musical sobre a morte, a Assunção e a coroação da Virgem Maria. Segundo a UNESCO, é encenado desde meados do século XV.',IV,450,50)+at(60,900,'',960,f'height:820px;border-radius:40px;background:{G}')+e_basilica(935)),
 reel(G2,GOLD,IV,title(f'Dois atos, <span style="color:{GOLD};font-style:italic">dois dias</span>',IV,240,100)+body('Em <b>14 e 15 de agosto</b>, na Basílica de Santa Maria e nas ruas da cidade antiga. É todo cantado, em valenciano, com trechos em latim.',IV,460,50)+e_days(930)),
 reel(G,GOLD,IV,title(f'Entre a terra e o <span style="color:{GOLD};font-style:italic">céu</span>',IV,240,98)+body('Há um palco horizontal e outro vertical, com antigas máquinas aéreas. Mais de 300 voluntários participam. Está na lista da UNESCO desde 2008.',IV,540,48)+e_stages(920)),
 closing(1920,IV,G,TERRA,'Fonte: UNESCO, Patrimônio Cultural Imaterial,<br>“Mystery Play of Elche” (dossiê 00018).<br>Consulta em 29/11/2026.',logo=460,serif_sz=88,top=.17)]

async def main():
    sets={'noticia':(NOT,1350),'imigracao':(IMG,1350),'cultura':(RR,1920)}
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for k,(lst,h) in sets.items():
            pg=await b.new_page(viewport={'width':1080,'height':h})
            for i,htm in enumerate(lst):
                await pg.set_content(htm); await pg.wait_for_timeout(500)
                await pg.screenshot(path=OUT+f'{k}-{i+1}.png')
        await b.close()
asyncio.run(main())
