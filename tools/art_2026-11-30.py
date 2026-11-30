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

# ============ NOTICIA 30/11: resultado provisório (colunas, régua, telefone, escada, livro) ============
def svgbox(art,y,w=920,h=440,x=80): return svg(f'0 0 920 440',art,w,h,f'left:{x}px;top:{y}px')
def n_towers():
    g=''
    for x,v,l,c in [(60,132,'PP',IV),(350,116,'PSOE',SAND),(640,52,'VOX',TERRA)]:
        h=v*2.9; top=500-h
        g+=R(x,top,220,h,c,14)+P(f'M{x+30} {top+24}V488M{x+110} {top+24}V488M{x+190} {top+24}V488',st=GOLD,w=3,extra='opacity=".45"')
        g+=T(x+110,top-24,v,92,IV,'Lora')+T(x+110,560,l,40,GOLD,'Inter',800,4)
    return g+P('M20 505H900',st=GOLD,w=8)
def n_cover():
    inner=f"""{bracket(GOLD)}{kick('Notícia · Espanha · 30/11',GOLD)}
    {title(f'PP é o mais votado na <span style="color:{GOLD};font-style:italic">eleição espanhola</span>',IV,180,80)}
    {body('Congresso: resultado ainda provisório',SAND,415,40)}
    {svg('0 -20 920 600',n_towers(),920,600,'left:80px;top:560px')}
    {foot(IV)}{at(780,1190,f'<span class=kick style="color:{GOLD};font-size:26px">Deslize →</span>',240)}"""
    return page(1350,G,inner)
def a_rows():
    g=''
    for i,(l,v,c) in enumerate([('PP',132,G),('PSOE',116,TERRA),('Vox',52,G2)]):
        y=40+i*135
        g+=T(0,y+66,l,46,INK,'Inter',800,anchor='start')+R(170,y,v*4.6,100,c,16)+T(170+v*4.6+24,y+74,v,68,c,'Lora',anchor='start')
    return g
def a_ruler():
    g=R(20,170,880,110,SAND,20)
    g+=R(20,170,880*132/350,110,IV,20)+R(20+880*132/350-10,170,880*52/350+10,110,GOLD)
    for i in range(0,36): g+=P(f'M{30+i*24.6:.0f} 280v{-34 if i%5==0 else -18}',st=G,w=3)
    x=20+880*176/350
    g+=P(f'M{x} 110V335',st=TERRA,w=12)+P(f'M{x-28} 74H{x+28}L{x} 112Z',TERRA)+T(x,50,'176',54,IV,'Lora')
    g+=T(20+880*92/350,390,'132 + 52 = 184',46,IV,'Inter',800,anchor='middle')
    return g
def a_phone():
    g=R(90,40,250,390,G,44,GOLD,9)+R(115,92,200,270,IV,14)+C(215,397,18,GOLD)
    g+=P('M175 190C170 245 220 300 270 295L282 265L245 248L232 262C215 255 203 240 198 222L213 210L202 172Z',TERRA)
    for i,r in enumerate((60,105,150)):
        g+=P(f'M{390+i*10} {235-r}Q{430+r*.9} 235 {390+i*10} {235+r}',st=GOLD,w=14)
    g+=R(580,100,300,270,IV,30,G,9)+P('M640 370L600 430L710 370Z',G)+P('M635 170H825M635 225H825M635 280H760',st=SAND,w=22)
    return g
def a_stairs():
    g=''
    for i,(l,s) in enumerate([('23/12','Cortes'),('Rei','propõe'),('Congresso','vota')]):
        x=30+i*295; h=140+i*100
        g+=R(x,430-h,270,h,[G2,G,TERRA][i],18)+T(x+135,430-h+62,l,44,IV,'Lora')+T(x+135,430-h+112,s,34,SAND,'Inter',600)
    g+=P('M90 190L380 100L700 10M700 10l-60 0M700 10l-32 50',st=GOLD,w=11)
    return g
def a_law():
    g=P('M460 90C360 40 220 40 110 80V390C220 350 360 350 460 400C560 350 700 350 810 390V80C700 40 560 40 460 90Z',IV,GOLD,10)+P('M460 90V400',st=GOLD,w=6)
    for y in (140,190,240,290):
        g+=P(f'M165 {y}Q280 {y-30} 405 {y}M515 {y}Q640 {y-30} 755 {y}',st=G,w=10,extra='opacity=".35"')
    g+=P('M650 270V440L690 405L730 440V270Z',TERRA)+C(690,290,66,G,GOLD,8)+P('M660 290L683 313L724 268',st=IV,w=14)
    return g
def nslide(bg,fg,acc,k,art,tt,tx,tsz=70):
    inner=f"""{bracket(acc)}{kick(k,acc)}
    {title(tt,fg,200,tsz,860)}{rule(335,acc)}{body(tx,fg,385,46)}
    {svg('0 0 920 460',art,920,460,'left:80px;top:665px')}{foot(fg)}"""
    return page(1350,bg,inner)
NOT=[n_cover(),
 nslide(IV,G,TERRA,'Os três maiores',a_rows(),'De 350 cadeiras','Com <b>99,99% apurado</b>, segundo El Español: PP 132, PSOE 116 e Vox 52.'),
 nslide(G2,IV,GOLD,'A conta',a_ruler(),'Maioria absoluta: 176','PP e Vox somam <b>184</b>, sem contar 2 cadeiras da UPN. Soma de cadeiras, porém, ainda não é governo formado.',62),
 nslide(SAND,G,TERRA,'Reação',a_phone(),'Derrota reconhecida','Segundo a imprensa, Pedro Sánchez reconheceu a vitória do PP e telefonou a Alberto Núñez Feijóo.',66),
 nslide(IV,G,TERRA,'Próximos passos',a_stairs(),'Ainda há etapas','Cortes constituídas em <b>23/12</b>. Depois, o Rei propõe um candidato e o Congresso vota. Até lá, governo em funções.'),
 nslide(TERRA,IV,SAND,'Para quem é estrangeiro',a_law(),'As regras mudaram?','O voto, por si só, <b>não altera normas de extranjería</b>. Mudanças exigem aprovação e publicação oficial.'),
 closing(1350,G,IV,GOLD,'Fontes: El Español (30/11, 05h23); minuto60 e La Estrella de Panamá (29/11);<br>Constitución Española, arts. 99 e 101 (Senado); Estrella Digital e Demócrata<br>(data de 23/12). Consulta em 30/11/2026.')]

# ============ IMIGRACAO 30/11: diploma universitário ============
def diploma(x,y,s=1,rot=0):
    g=R(0,0,420,290,IV,16,GOLD,10)+R(22,22,376,246,'none',8,G,3)
    g+=P('M110 78H310',st=G,w=18)+P('M80 130H340M80 170H340M80 210H220',st=SAND,w=14)
    g+=P('M300 230L282 320L312 298L338 322L340 230Z',TERRA)+C(320,222,44,GOLD)+C(320,222,26,TERRA)
    return f'<g transform="translate({x} {y}) rotate({rot} 210 145) scale({s})">{g}</g>'
def i_diploma():
    g=diploma(250,10,1,-5)
    g+=P('M460 350V405M460 405C300 405 250 420 230 470M460 405C620 405 670 420 690 470',st=GOLD,w=10)
    for x,c,l in [(40,G,'HOMOLOGAÇÃO'),(500,TERRA,'EQUIVALÊNCIA')]:
        g+=R(x,478,380,100,c,50,GOLD,5)+T(x+190,541,l,34,IV,'Inter',800,2)
    return g
def i_pause():
    g=R(190,40,540,340,IV,24,GOLD,10)+P('M190 112H730',st=GOLD,w=6)
    for i,c in enumerate([TERRA,GOLD,G2]): g+=C(232+i*40,77,12,c)
    g+=C(460,248,100,TERRA)+R(417,198,28,100,IV,8)+R(475,198,28,100,IV,8)+P('M130 400H790',st=GOLD,w=14)
    return g
def i_pro():
    g=diploma(40,60,.9,-4)
    g+=R(520,190,350,220,G,28,GOLD,8)+P('M630 190V150Q630 128 652 128H738Q760 128 760 150V190',st=GOLD,w=14)+P('M520 280H870',st=GOLD,w=6)+R(665,255,60,50,GOLD,10)
    g+=C(840,120,66,TERRA)+P('M808 120L832 144L876 98',st=IV,w=16)
    return g
def i_level():
    g=''
    for i in range(4):
        g+=R(130,330-i*85,330,66,[SAND,SAND,GOLD,SAND][i],14,G,6)
    g+=T(295,205,'NÍVEL',32,G,'Inter',800,6)
    g+=C(660,200,160,IV,G,16)+P('M772 318L860 410',st=TERRA,w=40)+T(660,190,'Grado',62,G,'Lora')+T(660,262,'Máster',62,TERRA,'Lora')
    return g
def i_docs():
    g=''
    for x,rot,c in [(90,-9,SAND),(250,-1,IV),(430,8,SAND)]:
        g+=f'<g transform="rotate({rot} {x+150} 220)">'+R(x,50,300,350,c,16,G,7)+P(f'M{x+45} 125H{x+255}M{x+45} 175H{x+255}M{x+45} 225H{x+255}M{x+45} 275H{x+180}',st=G,w=12,extra='opacity=".35"')+'</g>'
    g+=C(700,300,112,TERRA,GOLD,10)+C(700,300,82,'none',IV,4)+T(700,294,'APOSTILA',27,IV,'Inter',800,1)+T(700,336,'+ tradução',27,IV,'Inter',600)
    return g
def i_b2():
    g=P('M120 70Q120 30 160 30H520Q560 30 560 70V270Q560 310 520 310H290L180 410L205 310H160Q120 310 120 270Z',G,GOLD,10)+T(340,235,'B2',185,IV,'Lora')
    g+=P('M540 190Q540 150 580 150H790Q830 150 830 190V330Q830 370 790 370H770L790 430L690 370H580Q540 370 540 330Z',TERRA,GOLD,8)+T(685,285,'ES',90,IV,'Lora')
    return g
def islide(bg,fg,acc,panel,k,art,tt,tx,tsz=68):
    inner=f"""{bracket(acc)}{kick(k,acc)}
    <div class=abs style="left:80px;top:170px;width:920px;height:560px;border-radius:280px 280px 36px 36px / 170px 170px 36px 36px;background:{panel}"></div>
    {svg('0 0 920 440',art,820,392,'left:130px;top:260px')}
    {title(tt,fg,785,tsz,920)}{rule(895,acc)}{body(tx,fg,932,42)}{foot(fg)}"""
    return page(1350,bg,inner)
def i_cover():
    inner=f"""{bracket(TERRA)}{kick('Imigração · Estudos',TERRA)}
    {title(f'Diploma universitário do exterior: <span style="color:{TERRA};font-style:italic">homologação ou equivalência?</span>',G,180,74)}
    {body('E o aviso sobre novos pedidos',INK,490,40)}
    {svg('0 -30 920 620',i_diploma(),920,620,'left:80px;top:575px')}
    {foot(G)}{at(780,1255,'',1)}"""
    return page(1350,IV,inner)
IMG=[i_cover(),
 islide(TERRA,IV,SAND,G,'Atenção',i_pause(),'Novos pedidos suspensos','Aviso oficial de 13/11: a sede voltou para processos em andamento. <b>Novas solicitações seguem suspensas</b>, sem data anunciada.',62),
 islide(IV,G,TERRA,SAND,'Homologação',i_pro(),'Efeito profissional','Reconhecimento acadêmico e profissional que habilita para profissão regulamentada. Vale para títulos de Grado ou Máster previstos na norma.'),
 islide(G,IV,GOLD,SAND,'Equivalência',i_level(),'Só nível acadêmico','Reconhece nível de Grado ou Máster, sem indicar área. Segundo o Ministério, <b>não tem efeitos profissionais</b>.'),
 islide(SAND,G,TERRA,G2,'Documentos básicos',i_docs(),'O que reunir','Identidade, diploma e histórico. Em regra, documentos estrangeiros exigem legalização ou apostila e tradução oficial, se não estiverem em espanhol.'),
 islide(G2,IV,GOLD,SAND,'Idioma na homologação',i_b2(),'Espanhol B2','Exigido de quem não é nacional de país com espanhol oficial, com exceções, como ter cursado 75% da carga em espanhol.'),
 closing(1350,G,IV,GOLD,'Fontes: Ministerio de Ciencia, Innovación y Universidades, perguntas<br>frequentes (revisão de junho de 2025) e aviso da sede de Universidades<br>(13/11/2026). Consulta em 30/11/2026.')]

# ============ REEL 30/11: toque manual de sinos ============
def bell(x,y,s=1,rot=0,c=GOLD,line=G):
    g=R(-120,-30,240,52,TERRA,14,SAND,5)
    g+=P('M-62 22C-68 150 -100 220 -150 270Q0 305 150 270C100 220 68 150 62 22Z',c)
    g+=P('M-128 240Q0 270 128 240M-70 100Q0 116 70 100',st=line,w=9)+P('M0 283V325',st=SAND,w=14)+C(0,342,27,SAND)
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{g}</g>'
def waves(x,y,d,c=SAND,n=3):
    return ''.join(P(f'M{x} {y-40-i*34}Q{x+d*(55+i*36)} {y} {x} {y+40+i*34}',st=c,w=9) for i in range(n))
def c_tower():
    g=P('M190 940V230L440 40L690 230V940Z',G2,GOLD,12)+P('M440 40V-20M410 8H470',st=GOLD,w=10)+R(150,230,580,34,SAND,10)
    g+=P('M270 640V430C270 300 610 300 610 430V640Z',G)+bell(440,385,.76,-14)
    g+=waves(720,500,1,GOLD)+waves(160,500,-1,GOLD)+R(150,650,580,34,SAND,10)
    for x in (270,400,530): g+=P(f'M{x} 940V790C{x} 720 {x+80} 720 {x+80} 790V940Z',G)
    return svg('0 -40 880 990',c_tower_inner(g),880,940,'left:100px;top:760px')
def c_tower_inner(g): return g
def c_village(y):
    g=C(690,150,95,GOLD)
    g+=R(330,180,220,500,SAND)+P('M310 190L440 60L570 190Z',G,GOLD,8)+P('M385 380V300C385 225 495 225 495 300V380Z',G)+bell(440,262,.28,12)
    g+=waves(580,300,1,IV)+waves(300,300,-1,IV)
    for x,w,h,c in [(30,150,190,IV),(180,150,260,G2),(550,160,230,G2),(710,140,170,IV)]:
        g+=R(x,680-h,w,h,c)+P(f'M{x-14} {684-h}L{x+w/2} {600-h}L{x+w+14} {684-h}Z',G)+R(x+w/2-24,610,48,70,GOLD,24)
    g+=P('M20 690H860',st=GOLD,w=10)
    return svg('0 0 880 720',g,880,720,f'left:100px;top:{y}px')
def c_thirty(y):
    g=''
    for k,(x,yy) in enumerate([(130,50),(440,50),(750,50)]):
        g+=bell(x,yy,.46,[-24,0,24][k])
    g+=T(440,500,'+30',250,IV,'Lora')+T(440,580,'MODOS DE TOCAR',48,SAND,'Inter',800,6)+P('M90 650Q165 600 240 650T390 650T540 650T690 650T790 650',st=GOLD,w=12)
    return svg('0 0 880 700',g,880,700,f'left:100px;top:{y}px')
def c_ringer(y):
    g=R(60,20,760,40,SAND,10)+bell(570,85,.95,-18)
    g+=P('M450 110C390 220 330 300 315 400',st=SAND,w=11)
    g+=C(230,360,52,IV)+P('M165 640C160 480 190 425 240 425C290 425 320 480 312 640Z',TERRA)+P('M255 465L312 398M205 470L322 440',st=IV,w=24)
    g+=P('M200 640V720M275 640V720',st=SAND,w=30)+P('M60 730H820',st=GOLD,w=12)+waves(740,300,1,GOLD,2)
    return svg('0 0 880 750',g,880,750,f'left:100px;top:{y}px')
def reel(bg,acc,fg,inner):
    return page(1920,bg,f"""{bracket(acc)}{at(80,110,f'<span class=kick style="color:{acc}">VOCÊ SABIA? | ESPANHA</span>')}{inner}
    <div class=foot style="bottom:90px"><div class=l><img src="{LOGO}"><span class=n style="color:{fg}">Espanha Sem Segredo</span></div></div>""")
RR=[
 reel(TERRA,SAND,IV,title(f'Na Espanha, os sinos também <span style="color:{SAND};font-style:italic">falam</span>',IV,240,96)+body('Há quatro anos, em um 30 de novembro, a UNESCO reconhecia o toque manual espanhol.',IV,610,46)+c_tower()),
 reel(G,GOLD,IV,title(f'Um aviso para <span style="color:{GOLD};font-style:italic">todo o povoado</span>',IV,240,96)+body('Os toques serviram como meio de comunicação da comunidade e marcaram a vida festiva, ritual, de trabalho e cotidiana.',IV,500,50)+c_village(950)),
 reel(G2,GOLD,IV,title(f'Um repertório <span style="color:{GOLD};font-style:italic">diverso</span>',IV,240,100)+body('Em 2022, o Governo informou que havia na Espanha <b>mais de 30 modos</b> de toque manual, em usos religiosos e civis.',IV,500,50)+c_thirty(950)),
 reel(G,GOLD,IV,title(f'Tradição que se <span style="color:{GOLD};font-style:italic">aprende</span>',IV,240,98)+body('Aprende-se na prática, em famílias e organizações, e também no ensino formal. Hoje a UNESCO lista o elemento para Espanha e Itália, com inscrição de 2024.',IV,500,48)+c_ringer(960)),
 closing(1920,IV,G,TERRA,'Fontes: La Moncloa, nota de 30/11/2022;<br>UNESCO, “Manual bell ringing” (ficha 02100).<br>Consulta em 30/11/2026.',logo=460,serif_sz=88,top=.17)]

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
