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

def doc(x,y,w,h,label,c=IV,lc=G):
    return R(x,y,w,h,c,18,G,6)+R(x,y,w,64,lc,18)+R(x,y+40,w,24,lc)+T(x+w/2,y+46,label,30,IV,'Inter',800,4)+P(f'M{x+40} {y+120}H{x+w-40}M{x+40} {y+170}H{x+w-70}M{x+40} {y+220}H{x+w-110}',st=G,w=10,extra='opacity=".3"')
def nslide2(bg,fg,acc,panel,k,tt,tx,art):
    inner=f"""{bracket(acc)}{kick(k,acc)}
    {title(tt,fg,160,72,860)}{rule(400,acc)}{body(tx,fg,440,40,900)}
    <div class=abs style="left:80px;top:760px;width:920px;height:440px;border-radius:36px 36px 0 0;background:{panel};border-bottom:8px solid {acc}"></div>
    {sv(art,110,770,860,420,'0 20 920 450')}
    {foot(fg)}"""
    return page(1350,bg,inner)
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
def reel(bg,acc,fg,inner):
    return page(1920,bg,f"""{bracket(acc)}{at(80,110,f'<span class=kick style="color:{acc}">VOCÊ SABIA? | ESPANHA</span>')}{inner}
    <div class=foot style="bottom:90px"><div class=l><img src="{LOGO}"><span class=n style="color:{fg}">Espanha Sem Segredo</span></div></div>""")

# ======================= NOTÍCIA 06/12: balanço da Polícia Nacional na Catalunha =======================
def badge_shield(x,y,s=1,c=G,txt='POLICÍA'):
    return f'<g transform="translate({x} {y}) scale({s})">'+P('M0 -150L120 -110V10C120 90 60 140 0 170C-60 140 -120 90 -120 10V-110Z',c,GOLD,8)+star(0,-30,60,GOLD)+T(0,100,txt,30,IV,'Inter',800,5)+'</g>'
def idcard(x,y,w,h,fake=False,rot=0):
    g=f'<g transform="translate({x} {y}) rotate({rot})">'+R(0,0,w,h,IV,16,G,6)+R(26,28,w*.28,h*.5,SAND,10,G,3)+C(26+w*.14,28+h*.2,h*.1,G2)+P(f'M{w*.4} {h*.28}H{w-30}M{w*.4} {h*.46}H{w-60}M{w*.4} {h*.64}H{w-90}',st=G,w=8,extra='opacity=".35"')
    if fake: g+=R(w*.45,h*.55,w*.5,h*.3,'none',8,TERRA,6)+T(w*.7,h*.76,'FALSO',34,TERRA,'Inter',800,5)
    return g+'</g>'
def n6_cover():
    g=badge_shield(230,230,1.5)+idcard(430,90,380,240,False,6)+idcard(470,230,380,240,True,-5)
    inner=f"""{bracket(GOLD)}{kick('Notícia · Polícia Nacional',GOLD)}
    {title(f'Golpes na regularização: o que a <span style="color:{GOLD};font-style:italic">Polícia Nacional</span> informou na Catalunha',IV,175,80,900)}
    {body('Balanço de 2026 divulgado em 5 de dezembro.',SAND,640,40,900)}
    <div class=abs style="left:0;top:770px;width:1080px;height:440px;background:{G2}"></div>
    <div class=abs style="left:0;top:764px;width:1080px;height:6px;background:{GOLD}"></div>
    {sv(g,110,780,860,420,'0 30 900 520')}
    {foot(IV)}{at(780,1240,f'<span class=kick style="color:{GOLD};font-size:26px">Deslize →</span>',240)}"""
    return page(1350,G,inner)
def a200():
    g=T(300,250,'200',230,G,'Lora',700)+T(300,310,'DETIDOS EM 2026',34,TERRA,'Inter',800,5)
    g+=R(580,60,300,150,G,20)+T(730,150,'55',90,IV,'Lora')+T(730,190,'MIGRAÇÃO',24,GOLD,'Inter',800,4)
    g+=R(580,240,300,150,TERRA,20)+T(730,330,'145',90,IV,'Lora')+T(730,370,'DOCUMENTOS',24,IV,'Inter',800,4)
    g+=P('M40 420H520',st=GOLD,w=8)
    return g
def a_pad():
    g=R(60,60,400,330,IV,18,G,6)+R(60,60,400,70,G2,18)+R(60,100,400,30,G2)+T(260,112,'PADRÓN',34,IV,'Inter',800,6)
    g+=P('M100 190H420M100 240H380M100 290H340',st=G,w=9,extra='opacity=".3"')
    g+=C(380,330,70,'none',TERRA,10)+T(380,340,'FALSO',28,TERRA,'Inter',800,3)
    g+=R(540,150,340,150,SAND,20,G,5)+T(710,245,'500–1.000 €',52,G,'Lora')+T(710,285,'COBRADOS NA RUA',22,TERRA,'Inter',800,3)
    g+=person(780,120,G,.8)
    return g
def a_insp():
    g=R(60,50,330,400,IV,18,G,6)+R(150,30,150,50,GOLD,12,G,5)
    for i in range(4): g+=check(120,150+i*70,22)+P(f'M165 {150+i*70}H350',st=G,w=9,extra='opacity=".35"')
    g+=C(620,200,120,'none',G,20)+C(620,200,100,SAND)+P('M705 285L820 400',st=G,w=32)
    g+=T(620,215,'230+',70,G,'Lora')+T(620,250,'INSPEÇÕES',22,TERRA,'Inter',800,3)
    g+=R(700,50,200,80,TERRA,16)+T(800,102,'85 VÍTIMAS',28,IV,'Inter',800,2)
    return g
def a_safe():
    g=P('M230 40L400 100V260C400 370 310 430 230 470C150 430 60 370 60 260V100Z',G,GOLD,8)+check(230,250,90,IV,G)
    g+=R(470,140,400,200,IV,22,G,6)+R(470,140,400,60,G2,22)+R(470,170,400,30,G2)+T(670,185,'SITE OFICIAL',28,IV,'Inter',800,4)
    g+=P('M510 250H830M510 290H780',st=G,w=9,extra='opacity=".3"')+C(850,320,36,GOLD,G,5)+P('M833 320L846 334L870 306',st=G,w=7)
    return g
def n6s(bg,fg,acc,panel,k,tt,tx,art):
    return nslide2(bg,fg,acc,panel,k,tt,tx,art)
NOT=[n6_cover(),
 nslide2(IV,G,TERRA,SAND,'O balanço','200 detidos em 2026','Segundo a Polícia Nacional, 55 por favorecer a migração irregular e 145 por falsificação documental, em 42 e 30 operações na província de Barcelona.',a200()),
 nslide2(SAND,G,TERRA,IV,'Padrón falso','Registro vendido na rua','Seis pessoas foram detidas em L\'Hospitalet e Badalona por oferecer empadronamientos falsos, cobrando de 500 a 1.000 euros para acesso à regularização extraordinária.',a_pad()),
 nslide2(G,IV,GOLD,G2,'Exploração laboral','Mais de 230 inspeções','Em bares, restaurantes, supermercados e construção, a polícia relata 13 detidos e 85 vítimas encontradas em situação irregular e em más condições de trabalho.',a_insp()),
 nslide2(TERRA,IV,SAND,IV,'Como se proteger','Confira na fonte oficial','Antes de pagar por qualquer trâmite, confirme o procedimento no site do Ministerio de Inclusión ou da Administração. Documento comprado na rua não vale.',a_safe()),
 closing(1350,G,IV,GOLD,'Fonte: Polícia Nacional, balanço de 2026 na Catalunha,<br>segundo a agência EFE (publicado em 05/12/2026).<br>Consulta em 06/12/2026.')]

# ======================= IMIGRAÇÃO 06/12: Hoja 55 bis =======================
def swap_cards():
    g=R(40,120,260,160,SAND,14,G,5)+T(170,185,'SEM',34,G,'Inter',800,3)+T(170,225,'TRABALHO',34,G,'Inter',800,3)
    g+=R(660,120,260,160,G,14,GOLD,5)+T(790,185,'COM',34,IV,'Inter',800,3)+T(790,225,'TRABALHO',34,IV,'Inter',800,3)
    g+=P('M320 200H620',st=TERRA,w=12)+P('M590 165L630 200L590 235',st=TERRA,w=12)
    g+=T(470,170,'MODIFICAÇÃO',24,TERRA,'Inter',800,3)
    g+=R(330,310,300,80,IV,14,G,5)+T(480,362,'HOJA 55 bis',32,G,'Inter',800,2)
    return g
def i_cover():
    inner=f"""<div class=abs style="left:0;top:0;width:1080px;height:660px;background:{SAND}"></div>
    {bracket(G)}{kick('Imigração · Trabalho',TERRA)}
    {sv(swap_cards(),80,160,920,480,'0 60 960 380')}
    <div class=abs style="left:0;top:656px;width:1080px;height:8px;background:{TERRA}"></div>
    {title(f'Sua residência não permite trabalhar? Veja a <span style="color:{GOLD};font-style:italic">modificação</span> prevista na ficha oficial',IV,710,70)}
    {body('Hoja 55 bis do Ministerio de Inclusión.',SAND,1090,38)}
    {foot(IV)}{at(780,1240,f'<span class=kick style="color:{GOLD};font-size:26px">Deslize →</span>',240)}"""
    return page(1350,G,inner)
def v_people():
    g=person(150,260,G,1.6)+R(260,380,0,0,G)+person(330,300,TERRA,1.1)+P('M60 410H420',st=GOLD,w=8)
    g+=R(250,40,170,70,IV,14,G,4)+T(335,86,'OU',34,G,'Inter',800,3)
    return g
def v_contract():
    g=doc(60,40,340,380,'CONTRATO',IV,G2)+P('M110 340Q150 290 190 340T290 340',st=TERRA,w=8)+check(340,370,34,TERRA,IV)
    return g
def v_shop():
    g=P('M60 420V210H400V420Z',IV,G,6)+P('M40 210L70 110H390L420 210Z',TERRA,G,6)
    for i in range(4): g+=P(f'M{50+i*90} 210Q{95+i*90} 250 {140+i*90} 210',st=G,w=5)
    g+=R(160,290,120,130,SAND,6,G,4)+R(80,260,60,60,SAND,6,G,4)+R(300,260,60,60,SAND,6,G,4)
    g+=C(230,60,30,GOLD,G,4)+T(230,72,'€',34,G,'Inter',800,0)
    return g
def v_office():
    g=R(40,170,400,260,IV,10,G,6)+R(40,150,400,40,G2,10)
    for i in range(3): g+=R(70+i*125,230,90,110,SAND,8,G,4)+C(115+i*125,270,16,G2)
    g+=R(90,60,160,70,G,12)+T(170,108,'EX-26',32,IV,'Inter',800,3)
    g+=R(280,60,150,70,GOLD,12,G,4)+P('M310 95H400',st=G,w=7)
    return g
def v_time():
    g=C(230,230,180,IV,G,8)+T(230,260,'3',140,G,'Lora')+T(230,320,'MESES',34,TERRA,'Inter',800,8)
    g+=P('M230 70V100M230 360V390M70 230H100M360 230H390',st=G,w=7)
    return g
IM=[i_cover(),
 hslide(IV,G,TERRA,G2,'Quem pede',v_people(),'Quem está na Espanha ou o empregador','O pedido pode ser feito pela pessoa estrangeira residente ou pelo empregador, pessoalmente ou por representante legal habilitado. A ficha trata de residências que não habilitavam a trabalhar.',54),
 hslide(SAND,G,TERRA,G,'Por conta alheia',v_contract(),'Contrato e requisitos','Contrato assinado, empregador em dia com obrigações fiscais e com a Seguridade Social, meios suficientes e qualificação exigida. Considera-se a situação nacional de emprego ou caso previsto na lei.',54),
 hslide(G,IV,GOLD,SAND,'Por conta própria',v_shop(),'Atividade e investimento','Para residência de mais de um ano: requisitos legais da atividade, qualificação ou experiência quando exigido e comprovação da suficiência do investimento e do impacto no emprego.',54),
 hslide(IV,G,TERRA,TERRA,'Onde e como',v_office(),'Presencial ou eletrônico','Na Oficina de Extranjería da província de residência ou pela sede eletrônica (Mercúrio), com formulário EX-26. Documentos estrangeiros: tradução jurada e apostila ou legalização.',54),
 hslide(TERRA,IV,SAND,IV,'Prazo e validade',v_time(),'O que a ficha prevê','A ficha prevê resolução em 3 meses, contados do dia seguinte ao registro. A autorização inicial vale 1 ano e depende da inscrição na Seguridade Social em até 1 mês após a notificação.',52),
 closing(1350,G,IV,GOLD,'Fonte: Ministerio de Inclusión, Seguridad Social y Migraciones,<br>Hoja informativa 55 bis (atualizada em agosto de 2025).<br>Consulta em 06/12/2026.')]

# ======================= REEL 06/12: 8 de dezembro, Inmaculada =======================
def c1():
    g=R(100,60,720,620,IV,36,G,8)+R(100,60,720,150,TERRA,36)+R(100,160,720,50,TERRA)
    g+=T(460,160,'DEZEMBRO',58,IV,'Inter',800,10)+T(460,470,'8',330,G,'Lora',700)+T(460,590,'TERÇA-FEIRA',40,TERRA,'Inter',800,8)
    g+=R(200,20,30,90,GOLD,10)+R(690,20,30,90,GOLD,10)
    return g
def c2():
    g=P('M230 330L260 190L350 270L460 130L570 270L660 190L690 330Z',GOLD,G,7)+R(230,330,460,70,GOLD,12,G,7)
    for x in (300,460,620): g+=C(x,365,16,TERRA,G,4)
    g+=C(260,190,16,GOLD,G,5)+C(460,130,16,GOLD,G,5)+C(660,190,16,GOLD,G,5)
    g+=R(180,470,560,230,IV,18,G,6)+P('M230 540H690M230 590H640M230 640H580',st=G,w=10,extra='opacity=".3"')
    g+=T(460,520,'1760',58,TERRA,'Lora',700)
    g+=C(650,660,54,TERRA,G,5)+star(650,660,30,GOLD)
    return g
def c3():
    g=R(0,300,920,420,G,0)+P('M0 420Q230 380 460 430T920 420V720H0Z',IV,G,5)
    g+=P('M60 470L140 440L200 490M300 540L380 510L440 560M600 460L700 440L760 490M220 640L320 610L380 660',st=G,w=5,extra='opacity=".35"')
    for x,s in [(180,1),(700,1.15)]:
        g+=f'<g transform="translate({x} 400) scale({s})">'+P('M-140 40H140L100 110H-100Z',TERRA,G,6)+R(-6,-170,12,210,G)+P('M6 -160L110 -40H6Z',IV,G,5)+P('M-6 -130L-90 -40H-6Z',SAND,G,5)+'</g>'
    g+=P('M460 120Q520 40 580 120',st=GOLD,w=6)
    for k in range(7): g+=star(330+k*43,90+(abs(3-k))*10,13,GOLD)
    g+=P('M400 330H520V500H400Z',SAND,G,6)+P('M420 380Q460 330 500 380V470H420Z',IV,G,4)+C(460,350,24,GOLD,G,4)
    return g
def c4():
    g=P('M460 40L760 140V380C760 540 620 640 460 700C300 640 160 540 160 380V140Z',G,GOLD,10)
    g+=P('M460 120L690 195V380C690 500 590 575 460 625C330 575 230 500 230 380V195Z','none',SAND,4)
    for k in range(7): g+=star(250+k*70,170+abs(3-k)*14,17,GOLD)
    g+=T(460,420,'1892',150,IV,'Lora',700)+T(460,490,'INFANTARIA',38,GOLD,'Inter',800,6)
    return g
CC=[
 reel(G,GOLD,IV,title(f'Terça, 8 de dezembro, é <span style="color:{GOLD};font-style:italic">feriado</span> em toda a Espanha',IV,240,92)+body('No calendário laboral de 2026, o dia 8 de dezembro é o da Imaculada Conceição.',SAND,700,50)+sv(c1(),80,1000,920,730,'0 0 920 720')),
 reel(IV,TERRA,G,title(f'Padroeira <span style="color:{TERRA};font-style:italic">desde 1760</span>',G,240,100)+body('Segundo o jornal El Debate, Carlos III obteve do papa Clemente XIII o reconhecimento da Imaculada como padroeira principal da Espanha e das Índias.',INK,520,48)+sv(c2(),80,1040,920,740,'0 100 920 640')),
 reel(TERRA,SAND,IV,title(f'A tradição de <span style="color:{SAND};font-style:italic">Empel</span>, 1585',IV,240,100)+body('Segundo a tradição, na noite de 7 para 8 de dezembro, soldados espanhóis sitiados encontraram uma imagem da Virgem e o rio congelou.',IV,520,48)+sv(c3(),80,1020,920,760,'0 40 920 700')),
 reel(G2,GOLD,IV,title(f'Padroeira da <span style="color:{GOLD};font-style:italic">infantaria</span>',IV,240,100)+body('Em 1892, a Imaculada foi nomeada padroeira da infantaria espanhola, segundo o mesmo jornal.',SAND,520,48)+sv(c4(),80,1000,920,730,'0 20 920 720')),
 closing(1920,G,IV,GOLD,'Fontes: Garrigues (Resolução do BOE de 28/10/2025, calendário laboral 2026);<br>El Debate, “Milagro de Empel” (08/12/2021). Consulta em 06/12/2026.',logo=460,serif_sz=88,top=.17)]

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
