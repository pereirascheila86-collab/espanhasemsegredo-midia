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

# ===== NOTICIA 01/12: censo de estrangeiros para as municipais =====
def townhall():
    g=R(110,230,700,300,IV)+P('M90 238L460 110L830 238Z',SAND,GOLD,8)+R(390,45,140,120,IV,0,GOLD,6)+P('M372 52L460 -8L548 52Z',TERRA)+C(460,106,42,G,GOLD,6)+P('M460 106V78M460 106L482 118',st=IV,w=7)
    for x in (150,265,590,705):
        g+=P(f'M{x} 400V320C{x} 270 {x+65} 270 {x+65} 320V400Z',G2)+R(x-12,402,89,14,GOLD)
    g+=P('M390 530V380C390 290 530 290 530 380V530Z',G)
    g+=R(300,255,320,30,TERRA,6)+P('M60 540H860M40 570H880',st=GOLD,w=14)
    # urna e envelope
    g+=R(655,425,210,150,TERRA,16,GOLD,7)+R(710,442,100,16,G,8)+'<g transform="rotate(-10 760 390)">'+R(710,345,105,100,IV,6,G,6)+P('M732 395L754 418L796 370',st=G,w=11)+'</g>'
    return g
def n_cover():
    inner=f"""{bracket(GOLD)}{kick('Notícia · Municipais 2027',GOLD)}
    {title(f'Voto nas municipais: <span style="color:{GOLD};font-style:italic">inscrição abre hoje</span>',IV,180,86)}
    {body('Para estrangeiros de 13 países. O Brasil não está na lista.',SAND,420,44,860)}
    {sv(townhall(),80,580,920,610,'0 -20 920 610')}
    {foot(IV)}{at(780,1190,f'<span class=kick style="color:{GOLD};font-size:26px">Deslize →</span>',240)}"""
    return page(1350,G,inner)
def pills():
    names=['Bolívia','Cabo Verde','Chile','Colômbia','Coreia','Equador','Islândia','Noruega','Nova Zelândia','Paraguai','Peru','Reino Unido','Trinidad e Tobago']
    g=''
    for i,n in enumerate(names):
        col=i%2; row=i//2
        x=0 if col==0 else 470; y=row*98; w=450
        if i==12: x=0; w=920
        bg=[G,G2][(row+col)%2]
        g+=R(x,y,w,80,bg,40)+C(x+46,y+40,15,GOLD)+T(x+w/2+20,y+53,n,38,IV,'Inter',700)
    return g
def n_list():
    inner=f"""{bracket(TERRA)}{kick('Quem entra na lista',TERRA)}
    {title('Os 13 países',G,175,86)}{rule(305,TERRA)}
    {body('Todos com acordo de reciprocidade de voto, segundo o INE.',INK,345,40)}
    {sv(pills(),80,500,920,680,'0 0 920 680')}{foot(G)}"""
    return page(1350,IV,inner)
def cal(x,lbl,num,mon,yr,c):
    g=R(x,60,360,380,IV,28,GOLD,8)+R(x,60,360,100,c,28)+R(x,120,360,40,c)
    for dx in (90,270): g+=R(x+dx-12,25,24,80,GOLD,12)
    g+=T(x+180,134,lbl,40,IV,'Inter',800,5)+T(x+180,320,num,170,G,'Lora')+T(x+180,375,mon,44,INK,'Inter',700)+T(x+180,420,yr,34,INK,'Inter',600)
    return g
def n_dates():
    g=cal(0,'ABRE','1º','dezembro','2026',G)+cal(560,'FECHA','15','janeiro','2027',TERRA)
    g+=P('M392 250H524M492 214L528 250L492 286',st=GOLD,w=16)
    return g
def n_house():
    g=P('M100 250L330 70L560 250',st=GOLD,w=22)+R(150,235,360,250,IV)+R(285,340,90,145,TERRA,45)+R(185,290,70,70,G2,10)+R(405,290,70,70,G2,10)
    g+=C(710,255,175,GOLD)+C(710,255,145,G)+T(710,300,'5',200,IV,'Lora')+T(710,365,'ANOS',36,SAND,'Inter',800,8)+P('M60 490H560',st=GOLD,w=14)
    return g
def n_routes():
    g=''
    # notebook com chave
    g+=R(20,70,250,190,IV,18,GOLD,7)+P('M0 285H290L265 262H25Z',GOLD)+C(110,165,36,TERRA)+C(110,165,12,IV)+P('M146 165H225M200 165V195M225 165V188',st=TERRA,w=15)
    # envelope
    g+=R(335,90,250,180,SAND,14,GOLD,7)+P('M340 100L460 195L580 100',st=G,w=9)
    # prefeitura
    g+=P('M645 135L775 60L905 135Z',GOLD)+R(660,135,230,140,IV)
    for x in (685,750,815): g+=R(x,160,30,100,G2,4)
    g+=R(645,272,260,18,GOLD)
    for x,l1,l2 in [(145,'1',''),(460,'2',''),(775,'3','')]:
        g+=C(x,370,36,GOLD)+T(x,385,l1,42,G,'Lora')
    return g
def n_passport():
    g=R(170,20,330,430,G,28,GOLD,10)+C(335,200,90,'none',GOLD,8)+P('M245 200H425M335 110C285 160 285 240 335 290C385 240 385 160 335 110',st=GOLD,w=6)+P('M240 360H430M265 400H405',st=GOLD,w=12)
    g+=C(640,245,155,IV,TERRA,22)+P('M748 355L850 448',st=TERRA,w=44)+T(640,310,'?',190,G,'Lora')
    return g
def nslide(bg,fg,acc,panel,k,art,tt,tx,tsz=70):
    inner=f"""<div class=abs style="left:0;top:0;width:1080px;height:660px;background:{panel};border-radius:0 0 0 220px"></div>
    {bracket(acc if panel!=GOLD else G)}{at(80,96,f'<span class=kick style="color:{IV if panel in (G,G2,TERRA) else G}">{k}</span>')}
    {sv(art,80,175,920,460,'0 0 920 500')}
    {title(tt,fg,735,tsz,920)}{rule(850,acc)}{body(tx,fg,895,45)}{foot(fg)}"""
    return page(1350,bg,inner)
NOT=[n_cover(),
 n_list(),
 nslide(IV,G,TERRA,G2,'Prazo',n_dates(),'Anote as datas','Inscrição no censo de <b>1º/12/2026 a 15/01/2027</b>. As eleições municipais serão em <b>23/05/2027</b>.'),
 nslide(G,IV,GOLD,TERRA,'Regra geral',n_house(),'Residência e padrón','Autorização de residência, 5 anos legais e ininterruptos e padrón. Reino Unido: 3 anos. Noruega: mais de 3.'),
 nslide(SAND,G,TERRA,G,'Como pedir',n_routes(),'Três caminhos','Com carta: internet. Se só falta a validade da autorização: correio, com documento vigente ou pedido de renovação. Sem carta: prefeitura.'),
 nslide(IV,G,TERRA,SAND,'Brasileiros',n_passport(),'E o Brasil?','Não aparece na nota do INE. Quem também tem nacionalidade de país da UE deve verificar as regras próprias.'),
 closing(1350,G,IV,GOLD,'Fonte: Instituto Nacional de Estadística (INE), nota de imprensa de<br>30/11/2026, “Elecciones municipales de 23 de mayo de 2027”.<br>Consulta em 01/12/2026.')]

# ===== IMIGRACAO 01/12: especializações =====
def cert(x,y,rot,c=IV,s=1):
    g=R(0,0,330,420,c,18,G,8)+P('M55 80H275',st=G,w=18)+P('M55 140H275M55 185H275M55 230H200',st=G,w=12,extra='opacity=".3"')+C(245,330,46,GOLD)+P('M220 365L208 420L245 398L282 420L270 365Z',TERRA)+C(245,330,28,TERRA)
    return f'<g transform="translate({x} {y}) rotate({rot} 165 210) scale({s})">{g}</g>'
def stetho(x,y,c=G):
    return f'<g transform="translate({x} {y})">'+P('M0 0V100C0 220 180 220 180 100V0M90 190V260C90 360 290 360 290 240V190',st=c,w=22)+C(0,0,20,GOLD)+C(180,0,20,GOLD)+C(290,150,52,TERRA,c,14)+C(290,150,18,IV)+'</g>'
def e_cover():
    return cert(40,40,-9,SAND)+cert(210,20,3)+stetho(520,100,G)
def e_proprio():
    g=cert(250,20,-5)
    g+='<g transform="rotate(-14 500 270)">'+R(250,215,500,120,TERRA,18,IV,8)+T(500,297,'TÍTULO PRÓPRIO',46,IV,'Inter',800,2)+'</g>'+cross(700,90,70,G,IV)
    return g
def e_health():
    g=R(80,90,330,350,G,30,GOLD,9)+R(205,150,80,230,IV,12)+R(130,225,230,80,IV,12)
    g+=stetho(500,70,G)
    return g
def e_door():
    g=R(190,40,300,420,G,150,GOLD,12)+R(190,250,300,210,G)+P('M190 460H490',st=GOLD,w=12)+C(430,280,20,GOLD)
    g+=C(340,150,64,IV)+T(340,178,'1º',72,G,'Lora')
    g+=C(650,250,78,'none',TERRA,30)+P('M718 290L860 420M810 375L772 415M848 410L815 445',st=TERRA,w=30)
    return g
def e_checks():
    g=R(120,20,680,440,IV,30,GOLD,9)
    for i in range(4):
        y=90+i*100; ok=i<3
        g+=(check(210,y,38) if ok else cross(210,y,38))+R(285,y-22,[420,360,400,300][i],18,G if ok else TERRA,9)+R(285,y+12,[300,250,200,220][i],14,SAND,7)
    return g
def e_paths():
    g=C(120,250,95,IV,GOLD,10)+T(120,268,'Comitê',42,G,'Lora')
    for i,(t,c) in enumerate([('Parecer negativo',TERRA),('Práticas',G2),('Formação complementar',G),('Prova + práticas',G2)]):
        y=15+i*125
        g+=P(f'M215 250C290 250 280 {y+47} 360 {y+47}',st=GOLD,w=10)+R(360,y,550,94,c,47,IV,5)+T(635,y+61,t,38,IV,'Inter',700)
    return g
def eslide(bg,fg,acc,card,k,art,tt,tx,tsz=68):
    inner=f"""<div class=abs style="left:0;top:0;width:26px;height:1350px;background:{acc}"></div>
    {bracket(acc)}{kick(k,acc)}
    {title(tt,fg,180,tsz,860)}{rule(300,acc)}{body(tx,fg,345,44)}
    <div class=abs style="left:80px;top:640px;width:920px;height:520px;border-radius:44px;background:{card}"></div>
    {sv(art,100,660,880,480,'0 0 920 500')}{foot(fg)}"""
    return page(1350,bg,inner)
def i_cover():
    inner=f"""<div class=abs style="left:0;top:0;width:26px;height:1350px;background:{TERRA}"></div>
    {bracket(GOLD)}{kick('Imigração · Estudos',GOLD)}
    {title(f'Fez especialização fora da Espanha? <span style="color:{GOLD};font-style:italic">Veja o que muda conforme o título</span>',IV,185,76)}
    <div class=abs style="left:80px;top:610px;width:920px;height:560px;border-radius:460px 460px 36px 36px / 230px 230px 36px 36px;background:{SAND}"></div>
    {sv(e_cover(),115,650,850,490,'0 -10 920 510')}
    {foot(IV)}{at(780,1190,f'<span class=kick style="color:{GOLD};font-size:26px">Deslize →</span>',240)}"""
    return page(1350,G2,inner)
IMG=[i_cover(),
 eslide(IV,G,TERRA,SAND,'Pós-graduação',e_proprio(),'Título próprio','Para o Ministério de Ciência, títulos próprios e de formação permanente ou contínua não são homologados nem declarados equivalentes.'),
 eslide(G,IV,GOLD,SAND,'Área da saúde',e_health(),'Via específica','Especialista em Ciências da Saúde obtido fora da UE: o reconhecimento profissional cabe ao Ministério da Sanidade (RD 459/2010).'),
 eslide(SAND,G,TERRA,G2,'Antes da especialidade',e_door(),'Primeiro, a graduação','Segundo a Sanidade, é preciso antes homologar o diploma de graduação no Ministério de Ciência, Inovação e Universidades.'),
 eslide(TERRA,IV,SAND,SAND,'Formação',e_checks(),'O que conta','Programa oficial, habilitante e de duração equivalente à exigida. Máster de título próprio, fellowship, experiência e formação na Espanha ou Europa não contam.',66),
 eslide(IV,G,TERRA,G,'Avaliação',e_paths(),'Não é automático','Verificados os requisitos, um comitê avalia e pode propor:'),
 closing(1350,G,IV,GOLD,'Fontes: Ministerio de Sanidad (página e perguntas frequentes, out. 2025);<br>RD 459/2010 (BOE, texto consolidado); Ministerio de Ciencia, Innovación y<br>Universidades, perguntas frequentes (jun. 2025). Consulta em 01/12/2026.')]

# ===== REEL 01/12: turrón de Alicante e de Jijona =====
def almond(x,y,s=1,rot=0,c=TERRA,l=SAND):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'+P('M0 -58C42 -30 44 28 0 52C-44 28 -42 -30 0 -58Z',c,G,4)+P('M0 -36Q10 0 0 32',st=l,w=5)+'</g>'
def bar_hard(x,y,w=640,h=300):
    g=R(x,y,w,h,SAND,10,G,8)+R(x,y,w,34,IV,6,G,5)+R(x,y+h-34,w,34,IV,6,G,5)
    for i,(dx,dy,r) in enumerate([(80,105,30),(190,170,-50),(290,95,75),(380,185,15),(470,100,-35),(560,175,55),(95,215,-75),(250,222,40),(550,90,-10),(470,222,85),(165,90,10),(335,140,-65)]):
        g+=almond(x+dx*w/640,y+dy*h/300,.72,r)
    return g
def bar_soft(x,y,w=640,h=300):
    g=R(x,y,w,h,GOLD,60,G,8)+P(f'M{x+50} {y+70}Q{x+w/2} {y+30} {x+w-50} {y+70}',st=IV,w=16,extra='opacity=".6"')
    import random
    rnd=random.Random(7)
    for row in range(5):
        for col in range(14):
            px=x+50+col*(w-100)/13+rnd.randint(-14,14); py=y+105+row*(h-145)/4+rnd.randint(-12,12)
            g+=C(round(px),round(py),rnd.randint(4,11),rnd.choice([SAND,TERRA,IV]))
    return g
def tag(x,y,t,c=G):
    return R(x-190,y-52,380,78,c,39,GOLD,5)+T(x,y,t,40,IV,'Inter',800,3)
def r_cover(): 
    g=bar_hard(40,60,640,300)+tag(660,430,'ALICANTE')+bar_soft(200,560,640,300)+tag(230,925,'JIJONA',TERRA)
    for x,y,r in [(790,160,35),(830,320,-25),(90,640,-40),(70,780,30)]: g+=almond(x,y,1,r)
    return g
def r_hard():
    g=bar_hard(90,150,700,360)
    g+=P('M640 40L575 200L625 255L560 520',st=TERRA,w=0)
    for x,y,r in [(140,620,-30),(260,650,20),(380,615,70),(500,655,-60),(620,620,25),(740,650,-15)]: g+=almond(x,y,1.1,r)
    g+=T(440,90,'OBLEIA POR CIMA (OPCIONAL)',34,SAND,'Inter',800,3)+P('M440 105V148',st=GOLD,w=8)
    return g
def r_pot():
    g=R(395,0,70,360,SAND,35,G,6)+C(430,370,70,SAND,G,6)
    g+=P('M130 300H730C730 560 590 700 430 700C270 700 130 560 130 300Z',TERRA,SAND,10)+R(100,270,660,52,GOLD,26)
    g+=P('M200 440Q430 520 660 440',st=SAND,w=10)+T(430,600,'BOIXET',60,IV,'Inter',800,10)
    for x,y,r in [(90,150,-30),(210,80,25),(670,110,60),(790,190,-45)]: g+=almond(x,y,1,r,GOLD,IV)
    g+=P('M130 740H730',st=GOLD,w=14)
    return g
def r_bars():
    g=''
    for gi,(lab,a,j) in enumerate([('SUPREMA',60,64),('EXTRA',46,50)]):
        x=40+gi*450
        for k,(v,c,n) in enumerate([(a,G,'Alicante'),(j,TERRA,'Jijona')]):
            h=v*7; bx=x+k*200; top=560-h
            g+=R(bx,top,170,h,c,18)+T(bx+85,top-22,f'{v}%',60,G,'Lora')+T(bx+85,608,n,34,INK,'Inter',600)+almond(bx+85,top+90,.9,20,GOLD,IV)
        g+=T(x+185,682,lab,44,G,'Inter',800,6)
    g+=P('M20 566H900',st=GOLD,w=10)
    g+=R(110,730,700,100,G,50,GOLD,6)+T(460,796,'MEL: MÍNIMO DE 10%',40,IV,'Inter',800,3)
    return g
def reel(bg,acc,fg,inner):
    return page(1920,bg,f"""{bracket(acc)}{at(80,110,f'<span class=kick style="color:{acc}">VOCÊ SABIA? | ESPANHA</span>')}{inner}
    <div class=foot style="bottom:90px"><div class=l><img src="{LOGO}"><span class=n style="color:{fg}">Espanha Sem Segredo</span></div></div>""")
RR=[
 reel(SAND,TERRA,G,title(f'Dois turrones, <span style="color:{TERRA};font-style:italic">a mesma cidade</span>',G,240,100)+body('O Turrón de Alicante e o de Jijona com indicação geográfica protegida são elaborados no município de Jijona.',INK,520,48)+sv(r_cover(),100,800,880,950,'0 0 880 990')),
 reel(G,GOLD,IV,title(f'Alicante: <span style="color:{GOLD};font-style:italic">textura dura</span>',IV,240,98)+body('Leva amêndoas tostadas, envolvidas em uma massa caramelizada de mel, açúcares e clara de ovo.',IV,520,50)+sv(r_hard(),100,900,880,740,'0 0 880 740')),
 reel(G2,GOLD,IV,title(f'Jijona: <span style="color:{GOLD};font-style:italic">textura mole</span>',IV,240,100)+body('A amêndoa é moída com o caramelo, refinada e cozida novamente em recipientes chamados <b>boixets</b>.',IV,520,50)+sv(r_pot(),110,900,860,780,'0 0 860 780')),
 reel(IV,TERRA,G,title(f'Quanta <span style="color:{TERRA};font-style:italic">amêndoa?</span>',G,240,104)+body('Mínimo de amêndoa tostada no produto acabado, por categoria.',INK,520,50)+sv(r_bars(),80,760,920,860,'0 0 920 860')),
 closing(1920,TERRA,IV,SAND,'Fontes: Ministerio de Agricultura, Pesca y Alimentación,<br>pliegos de condiciones das IGPs “Turrón de Alicante” e “Jijona”.<br>Consulta em 01/12/2026.',logo=460,serif_sz=88,top=.17)]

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
