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


def sl2(i,n,bg,fg,acc,k,tt,txt,art,band,tsz=66,h=580):
    dots=''.join(R(80+j*58,1196,46 if j==i else 30,10,acc if j==i else fg,5) for j in range(n))
    return page(1350,bg,f"""{bracket(acc)}{kick(k,acc)}
    <div class=abs style="left:0;top:160px;width:1080px;height:610px;background:{band};clip-path:polygon(0 0,100% 9%,100% 100%,0 91%)"></div>{full(art,580,148)}
    {title(tt,fg,812,tsz,920)}{rule(tsz>60 and 990 or 960,acc)}{body(txt,fg,1020,35,920)}{foot(fg)}""")

def slB(bg,fg,acc,k,tt,txt,art,band,tsz=70,ah=470):
    top=1210-ah
    return page(1350,bg,f"""{bracket(acc)}{kick(k,acc)}
    {title(tt,fg,165,tsz,920)}{body(txt,fg,150+tsz*2+72,38,920)}
    <div class=abs style="left:0;top:{top-20}px;width:1080px;height:{ah+40}px;background:{band};clip-path:polygon(0 8%,100% 0,100% 92%,0 100%)"></div>{full(art,ah,top)}{foot(fg)}""")

def jr(bg,acc,fg,tt,txt,art,by=470,ay=880):
    return reel(bg,acc,fg,title(tt,fg,240,76,900)+body(txt,fg,by,42)+full(art,800,ay))



def tx(x,y,t,fs,c,w=800,ls=3): return T(x,y,t,fs,c,'Inter',w,ls)
def serif(x,y,t,fs,c,ls=0): return T(x,y,t,fs,c,'Lora',700,ls)
def full(art,h,y=0,w=1080): return svg(f'0 0 {w} {h}',art,w,h,f'left:0;top:{y}px')
def rr(x,y,s,inner,rot=0): return g_(x,y,s,inner,rot)
def swipe(c,y=1262): return at(790,y,f'<span class=kick style="color:{c};font-size:25px">Deslize →</span>',240)
def hl(t,c): return f'<span style="color:{c};font-style:italic">{t}</span>'
def E_(x,y,rx,ry,fill,st=None,w=0,rot=0):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" transform="rotate({rot} {x} {y})" fill="{fill}"'+(f' stroke="{st}" stroke-width="{w}"' if st else '')+'/>'
def sun_(x,y,r):
    g=C(x,y,r,GOLD)
    for i in range(10):
        a=i*math.pi/5
        g+=P(f'M{x+math.cos(a)*r*1.3:.0f} {y+math.sin(a)*r*1.3:.0f}L{x+math.cos(a)*r*1.65:.0f} {y+math.sin(a)*r*1.65:.0f}',st=GOLD,w=7)
    return g
def sl2(i,n,bg,fg,acc,k,tt,txt,art,band,tsz=66):
    dots=''.join(R(80+j*58,1196,46 if j==i else 30,10,acc if j==i else fg,5) for j in range(n))
    return page(1350,bg,f"""{bracket(acc)}{kick(k,acc)}
    <div class=abs style="left:0;top:160px;width:1080px;height:610px;background:{band};clip-path:polygon(0 0,100% 9%,100% 100%,0 91%)"></div>{full(art,580,148)}
    {title(tt,fg,812,tsz,920)}{rule(990,acc)}{body(txt,fg,1020,35,920)}{foot(fg)}""")
def slB(bg,fg,acc,k,tt,txt,art,band,tsz=70,ah=470):
    top=1210-ah
    return page(1350,bg,f"""{bracket(acc)}{kick(k,acc)}
    {title(tt,fg,165,tsz,920)}{body(txt,fg,150+tsz*2+72,36,920)}
    <div class=abs style="left:0;top:{top-20}px;width:1080px;height:{ah+40}px;background:{band};clip-path:polygon(0 8%,100% 0,100% 92%,0 100%)"></div>{full(art,ah,top)}{foot(fg)}""")
def jr(bg,acc,fg,tt,txt,art,by=470,ay=880):
    return reel(bg,acc,fg,title(tt,fg,240,76,900)+body(txt,fg,by,42)+full(art,800,ay))


# ================= 27/12/2026 =================
# ---------- NOTÍCIA: regularização extraordinária, balanço ----------
def docico(x,y,s,c,acc=None,fold=IV):
    return rr(x,y,s,P('M-30 -40H12L30 -22V40H-30Z',c)+P('M12 -40V-22H30Z',acc or c,extra='opacity=".55"')+P('M-18 -4H18M-18 12H18M-18 28H4',st=fold,w=5))
def n_cover():
    g=''
    for r in range(3):
        for c in range(9):
            hot=(r==1 and c==4)
            g+=docico(95+c*110,110+r*105,1.15,GOLD if hot else IV,fold=G if not hot else G)
    g+=R(180,330,720,150,G,24,GOLD,6)+tx(540,438,'1.174.978',104,GOLD,900,0).replace('font-family="Inter"','font-family="Lora"')+tx(540,470,'SOLICITAÇÕES REGISTRADAS ATÉ 30/06/2026',20,IV,900,4)
    return g
def n_prazo():
    g=P('M150 400H930',st=IV,w=6,extra='stroke-dasharray="2 14"')
    g+=C(150,400,34,GOLD,IV,6)+C(930,400,34,TERRA,IV,6)
    g+=tx(150,330,'16 ABR',34,IV,900,3)+tx(150,478,'ABRE O PRAZO',22,IV,800,3)
    g+=tx(930,330,'30 JUN',34,IV,900,3)+tx(930,478,'ENCERRA',22,IV,800,3)
    g+=serif(540,200,'1.174.978',118,GOLD)+tx(540,258,'SOLICITAÇÕES REGISTRADAS',26,IV,900,5)
    g+=tx(540,540,'609.737 JÁ TRAMITADAS EM 2/07',24,SAND,900,3)
    return g
def n_canal():
    g=''
    # bar 1: tipo
    g+=tx(80,60,'TIPO DE AUTORIZAÇÃO',24,IV,900,4).replace('text-anchor="middle"','text-anchor="start"')
    g+=R(80,80,920,64,IV,12)+R(80,80,920*.796,64,GOLD,12)
    g+=tx(80+920*.398,124,'79,6% ARRAIGO EXTRAORDINÁRIO',24,G,900,2)+tx(80+920*(.796+.102),124,'20,4%',24,G,900,1)
    g+=tx(80,214,'CANAL DE APRESENTAÇÃO',24,IV,900,4).replace('text-anchor="middle"','text-anchor="start"')
    g+=R(80,234,920,64,IV,12)+R(80,234,920*.832,64,SAND,12)+R(80+920*.832,234,920*.168,64,GOLD,0)
    g+=tx(80+920*.416,278,'83,2% TELEMÁTICO',24,G,900,2)+tx(80+920*(.832+.084),278,'16,8%',24,G,900,1)
    g+=tx(540,380,'FONTE: NOTA DO MINISTÉRIO DE INCLUSÃO, 2/07/2026',20,SAND,800,3)
    return g
def iberia(x,y,s,fill,st):
    pts='40,40 120,18 200,30 300,22 372,52 340,96 352,150 322,204 284,262 232,304 152,314 110,284 58,262 48,200 26,150 58,108'
    return rr(x,y,s,f'<polygon points="{pts}" fill="{fill}" stroke="{st}" stroke-width="6" stroke-linejoin="round"/>')
def n_onde():
    g=iberia(20,50,.85,G,IV)
    def pin(x,y,c): return rr(x,y,.9,P('M0 40C-34 -4 -34 -40 0 -40C34 -40 34 -4 0 40Z',c,IV,5)+C(0,-14,10,IV))
    g+=pin(300,125,GOLD)+pin(200,195,TERRA)
    g+=tx(370,128,'CATALUNHA',22,IV,900,3).replace('text-anchor="middle"','text-anchor="start"')+tx(370,166,'257.602',40,GOLD,900,0).replace('text-anchor="middle"','text-anchor="start"')
    g+=tx(300,262,'MADRI',22,IV,900,3).replace('text-anchor="middle"','text-anchor="start"')+tx(300,300,'202.424',40,GOLD,900,0).replace('text-anchor="middle"','text-anchor="start"')
    # nationalities
    g+=tx(640,90,'NACIONALIDADES',22,IV,900,3).replace('text-anchor="middle"','text-anchor="start"')
    for i,(n,v) in enumerate([('COLÔMBIA',25.9),('MARROCOS',13.3),('VENEZUELA',11.8)]):
        y=125+i*80
        g+=R(640,y,380,22,G,11)+R(640,y,380*v/26,22,GOLD if i==0 else SAND,11)
        g+=tx(640,y+54,f'{n}  {str(v).replace(".",",")}%',24,IV,900,2).replace('text-anchor="middle"','text-anchor="start"')
    return g
def n_falta():
    g=R(0,0,1080,580,'none')
    # hourglass
    g+=rr(300,230,1.8,P('M-50 -90H50M-50 90H50',st=IV,w=9)+P('M-40 -90C-40 -20 -6 -10 -6 0C-6 10 -40 20 -40 90H40C40 20 6 10 6 0C6 -10 40 -20 40 -90Z',G,IV,8)+P('M-26 -86H26C20 -50 6 -36 0 -34C-6 -36 -20 -50 -26 -86Z',GOLD)+P('M-30 86C-24 50 -10 40 0 38C10 40 24 50 30 86Z',GOLD))
    g+=rr(700,230,1.5,docico(0,0,3.4,IV,fold=TERRA)+C(40,50,44,GOLD,G,7)+serif(40,76,'?',80,G))
    g+=tx(540,500,'SEM BALANÇO OFICIAL DE RESOLUÇÕES',22,IV,900,3)
    return g
NT=[
 page(1350,G,f"""{bracket(GOLD)}{kick('Notícia · Imigração',GOLD)}
 {title(f'Regularização extraordinária: {hl("o balanço do ano",GOLD)}',IV,165,70,920)}
 {body('O que é dado oficial e o que ainda não foi divulgado. Consulta em 27/12/2026.',IV,445,34,900)}
 <div class=abs style="left:0;top:690px;width:1080px;height:570px;background:{TERRA};clip-path:polygon(0 6%,100% 0,100% 94%,0 100%)"></div>{full(n_cover(),520,730)}{foot(IV)}{swipe(IV,1262)}"""),
 sl2(1,6,IV,G,TERRA,'Prazo encerrado','Mais de 1,17 milhão de pedidos','O prazo abriu em 16 de abril e terminou em 30 de junho, com 1.174.978 solicitações. Em 2 de julho, o Ministério de Inclusão informou 609.737 já tramitadas.',n_prazo(),G,62),
 slB(SAND,G,TERRA,'Como chegaram','Tipo de pedido e canal','Segundo o Ministério de Inclusão, 79,6% dos pedidos foram por arraigo extraordinário e 20,4% por proteção internacional. A maioria, 83,2%, foi por via telemática.',n_canal(),TERRA,62,420),
 slB(G,IV,GOLD,'Quem e onde','Catalunha e Madri à frente','Catalunha tem 257.602 solicitações e Madri, 202.424. Entre as nacionalidades, lideram Colômbia (25,9%), Marrocos (13,3%) e Venezuela (11,8%).',n_onde(),G2,62,470),
 sl2(4,6,SAND,G,TERRA,'O que falta','Ainda sem balanço de resoluções','Segundo a Europa Press, publicada em 25/12 por El Debate e Valencia Plaza, não há balanço oficial de resoluções. Cada caso depende de análise individual.',n_falta(),TERRA,60),
 closing(1350,G,IV,GOLD,'Fontes: Ministerio de Inclusión (nota de 2/07/2026); Europa Press via El Debate e Valencia Plaza (25/12/2026). Consulta em 27/12/2026.',top=.09)]

# ---------- CULTURA: Santos Inocentes (reel 1080x1920) ----------
def calfolha(x,y,s):
    return rr(x,y,s,R(-150,-170,300,340,IV,22,G,8)+R(-150,-170,300,90,TERRA,22,G,8)+R(-150,-110,300,30,TERRA,0)+tx(0,-102,'DEZEMBRO',34,IV,900,6)+serif(0,50,'28',190,G)+tx(0,120,'SEGUNDA-FEIRA',22,G,800,3)+C(-70,-170,12,GOLD,G,4)+C(70,-170,12,GOLD,G,4))
def carinha(x,y,s,c=GOLD):
    return rr(x,y,s,C(0,0,90,c,G,7)+C(-30,-18,10,G)+P('M14 -18Q30 -30 46 -18',st=G,w=8)+P('M-44 22Q0 74 44 22',st=G,w=9)+P('M52 40L72 70',st=G,w=6))
def c_cover():
    g=C(540,360,330,G2)+calfolha(380,360,1.55)+carinha(790,260,1.5)
    g+=rr(820,520,1,R(-110,-44,220,88,TERRA,44,IV,6)+serif(0,18,'inocentada',38,IV).replace('Lora','Lora'))
    g+=''.join(star(x,y,r,GOLD) for x,y,r in [(110,80,22),(980,90,18),(960,640,24),(90,600,16)])
    g+=waves(700,GOLD,2,30,5,80,1000)
    return g
def c_origem():
    g=R(0,0,1080,800,'none')
    g+=sun_(850,130,0).replace('<circle','<circle r="0"') if False else ''
    g+=C(840,130,70,IV)+C(870,112,62,G)  # crescent
    g+=''.join(star(x,y,r,GOLD) for x,y,r in [(180,90,18),(330,160,14),(560,70,16),(690,200,12),(120,300,13)])
    # big star of Bethlehem
    g+=star(540,230,130,GOLD)
    g+=''.join(P(f'M540 230L{540+400*math.cos(a):.0f} {230+400*math.sin(a):.0f}',st=GOLD,w=3,extra='opacity=".25"') for a in (math.pi*.38,math.pi*.5,math.pi*.62))
    # cradle
    g+=P('M300 560Q540 700 780 560L750 520H330Z',TERRA,IV,7)+P('M340 520Q540 450 740 520',st=IV,w=7)+P('M360 700L330 760M720 700L750 760',st=IV,w=9)
    g+=R(380,470,320,60,IV,30)+C(420,470,36,SAND,G,5)
    g+=P('M130 770H950',st=GOLD,w=6)
    return g
def c_peca():
    g=''
    # newspaper
    g+=rr(300,380,1,R(-210,-260,420,520,IV,16,G,8)+R(-170,-220,340,64,G,8)+serif(0,-172,'NOTÍCIA',44,IV)+''.join(R(-170,-120+k*40,340,14,G2,6) for k in range(5))+R(-170,100,150,110,SAND,8)+R(0,100,170,14,G2,6)+R(0,130,170,14,G2,6)+R(0,160,120,14,G2,6),-6)
    g+=rr(300,420,1,R(-170,-34,340,76,'none',10,TERRA,9)+serif(0,26,'FALSA',66,TERRA),-16)
    # phone
    g+=rr(790,420,1,R(-100,-190,200,380,G2,34,IV,8)+R(-80,-150,160,270,IV,12)+serif(0,-40,'¡PREMIO!',34,TERRA)+star(0,50,34,GOLD)+C(0,160,16,IV),8)
    g+=P('M900 200Q960 250 900 300M930 160Q1020 250 930 340',st=GOLD,w=8)
    g+=tx(300,740,'IMPRENSA',24,GOLD,900,5)+tx(790,740,'FAMÍLIA E AMIGOS',24,GOLD,900,5)
    return g
def c_paises():
    g=C(540,250,250,G2)
    # continents hint: Spain blob left, americas blob right
    g+=iberia(190,70,.5,GOLD,IV)
    g+=rr(0,-40,.9,P('M720 130C780 150 800 220 770 270C820 320 800 420 740 470C700 520 650 480 660 420C640 360 700 330 690 270C670 220 680 160 720 130Z',TERRA,IV,5))
    g+=P('M340 170Q540 30 720 200',st=IV,w=7,extra='stroke-dasharray="4 18"')+P('M700 172L722 204L684 210',st=IV,w=7)
    names=['ESPANHA','MÉXICO','COLÔMBIA','VENEZUELA','EQUADOR','PERU','ARGENTINA']
    for i,n in enumerate(names):
        x=80+(i%2)*470; y=630+(i//2)*0
    pos=[(80,540),(560,540),(80,612),(560,612),(80,684),(560,684),(320,756)]
    for (x,y),n in zip(pos,names):
        g+=R(x,y-40,440 if n!='ARGENTINA' else 440,58,IV if n=='ESPANHA' else G,29,GOLD,4)+tx(x+220,y,n,28,G if n=='ESPANHA' else IV,900,5).replace(f'y="{y}"',f'y="{y}"')
    return g
CC=[
 reel(G,GOLD,IV,title(f'28 de dezembro: dia das {hl("inocentadas",GOLD)}',IV,230,100,900)+body('Na Espanha, a data mistura memória religiosa e brincadeiras.',IV,640,46,900)+full(c_cover(),800,880)),
 jr(G2,GOLD,IV,'Uma origem religiosa','Segundo o Evangelho de Mateus, o rei Herodes mandou matar os meninos com menos de dois anos em Belém. A Igreja Católica lembra essas crianças, os Santos Inocentes, em 28 de dezembro.',c_origem(),by=480,ay=950),
 jr(TERRA,'#F3D79A',IV,'Dia de pregar peças','Hoje a data lembra o Dia da Mentira dos países anglo-saxões: pessoas fazem pegadinhas e a imprensa publica notícias falsas, que só são desmentidas no fim do dia.',c_peca(),by=480,ay=950),
 jr(G,GOLD,IV,'Do outro lado do Atlântico','As inocentadas não são só espanholas. Segundo a imprensa, a tradição está presente em vários países de língua espanhola, como México, Colômbia, Venezuela, Equador, Peru e Argentina.',c_paises(),by=480,ay=900),
 closing(1920,G2,IV,GOLD,'Fontes: El Español e El Cronista España. Consulta em 27/12/2026.',logo=460,serif_sz=88,top=.2)]

# ---------- IMIGRAÇÃO: reagrupação familiar (Hoja 8) ----------
def casa(x,y,s,c,acc):
    return rr(x,y,s,P('M-130 0L0 -110L130 0Z',acc,c,6)+R(-100,0,200,120,c)+R(-24,36,48,84,acc,24)+R(-80,26,36,36,acc,4)+R(44,26,36,36,acc,4))
def fam(x,y,s,c,acc):
    return rr(x,y,s,person(-95,0,c,1.1)+person(-10,0,acc,1.1)+person(60,30,TERRA,.75)+person(115,38,SAND,.6))
def i_cover():
    g=P('M60 330Q540 40 1020 330',st=IV,w=6,extra='stroke-dasharray="3 16"')
    g+=casa(870,270,1.3,IV,GOLD)
    g+=fam(300,300,1.6,IV,GOLD)+P('M565 290H665',st=IV,w=8)+P('M637 262L669 290L637 318',st=IV,w=8)
    g+=''.join(star(x,y,r,GOLD) for x,y,r in [(540,90,16),(160,120,12),(960,90,12)])
    return g
def i_quem():
    g=rr(300,290,1.0,R(-200,-130,400,260,IV,26,G,8)+R(-160,-90,110,130,G2,10)+C(-105,-40,26,IV)+P('M-150 36C-150 0 -60 0 -60 36Z',IV)+P('M-20 -70H150M-20 -30H150M-20 10H100',st=G,w=9)+R(-160,60,320,30,GOLD,8))
    g+=rr(760,200,1,R(-110,-100,220,220,IV,16,G,7)+R(-110,-100,220,60,TERRA,16,G,7)+tx(0,-58,'RESIDÊNCIA',24,IV,900,3)+serif(0,60,'1 ANO',64,G)+C(-70,-100,10,GOLD)+C(70,-100,10,GOLD))
    g+=rr(760,430,1,R(-110,-70,220,140,IV,16,G,7)+serif(0,26,'+1 ANO',54,TERRA)+tx(0,-26,'AUTORIZAÇÃO',24,G,900,3))
    g+=P('M470 300H590',st=IV,w=8)+P('M565 274L594 300L565 326',st=IV,w=8)
    return g
def i_fam():
    g=''
    cols=[('CÔNJUGE',270),('FILHOS',540),('ASCENDENTES',810)]
    g+=R(80,20,920,0,'none')+P('M540 60V90M270 90H810M270 90V120M540 90V120M810 90V120',st=IV,w=6)
    g+=rr(540,40,1,C(0,0,30,GOLD,IV,5)+tx(0,8,'★',32,G,900,0))
    # spouses: two persons + ring
    g+=person(230,250,IV,1.3)+person(310,250,GOLD,1.3)+C(270,200,8,'none',IV,4)
    g+=person(480,270,IV,.9)+person(540,250,GOLD,1.05)+person(600,270,IV,.8)
    # elder with cane
    g+=person(810,250,IV,1.3)+P('M860 230Q880 205 860 190M860 230V320',st=GOLD,w=8)
    for (n,x),sub in zip(cols,['só um cônjuge ou parceiro','menores de 18 anos','maiores de 65, a cargo']):
        g+=tx(x,350,n,26,GOLD,900,4)+tx(x,386,sub,20,IV,700,0)
    g+=tx(540,432,'E representados legais, nas mesmas condições',20,SAND,700,0)
    return g
def i_meios():
    g=''
    for i,(x,n) in enumerate([(120,1),(210,2),(300,3),(390,4)]):
        g+=stack(x,430-0,n)
    g+=rr(650,170,1,R(-250,-110,500,220,IV,24,G,8)+serif(-120,30,'150%',100,TERRA)+tx(20,-20,'DO IPREM',28,G,900,3).replace('text-anchor="middle"','text-anchor="start"')+tx(20,24,'para 2 pessoas',22,G,700,0).replace('text-anchor="middle"','text-anchor="start"')+tx(20,66,'+50% por membro',22,G,700,0).replace('text-anchor="middle"','text-anchor="start"'))
    g+=casa(700,420,.9,IV,G)+check(790,470,34,GOLD,G)
    g+=tx(700,545,'MORADIA ADEQUADA',22,IV,900,4)
    return g
def i_pedir():
    g=''
    # Extranjería office building
    g+=rr(190,250,1,P('M-150 -20L0 -130L150 -20Z',IV,G,6)+R(-130,-20,260,180,IV,0,G,6)+R(-100,-8,200,34,G,6)+tx(0,16,'EXTRANJERÍA',20,IV,900,2)+''.join(R(-100+k*70,44,40,96,G,6) for k in range(3))+R(-150,150,300,24,GOLD,6))
    # laptop
    g+=rr(830,230,1,R(-170,-110,340,210,IV,14,G,7)+R(-146,-86,292,162,G2,6)+tx(0,-20,'SEDE ELETRÔNICA',22,IV,900,3)+R(-70,10,140,36,GOLD,18)+tx(0,36,'Mercurio',22,G,900,1)+P('M-210 104H210L180 140H-180Z',IV,G,6))
    # form
    g+=rr(480,280,1,docico(0,0,3.2,GOLD,fold=G)+tx(0,120,'EX-02',32,IV,900,3))
    g+=P('M340 220H400M610 220H570',st=IV,w=6,extra='stroke-dasharray="3 12"')
    g+=tx(190,455,'PRESENCIAL',22,IV,900,4)+tx(830,455,'TELEMÁTICO',22,IV,900,4)
    return g
def i_prazos():
    g=P('M130 320H950',st=IV,w=8)
    steps=[('2 MESES','resolução',130),('ATÉ 2 MESES','pedir o visto',350),('ENTRADA','na Espanha',640),('1 MÊS','pedir a TIE',950)]
    for i,(a,b,x) in enumerate(steps):
        g+=C(x,320,34,GOLD if i%2==0 else TERRA,IV,6)+serif(x,334,str(i+1),38,G)
        g+=tx(x,220,a,26,IV,900,3)+tx(x,258,b,24,SAND,700,0)
    g+=rr(540,470,1,R(-340,-46,680,92,G,46,GOLD,5)+tx(0,8,'PRAZOS PREVISTOS NA FICHA OFICIAL',24,GOLD,900,2))
    return g
IM=[
 page(1350,IV,f"""{bracket(TERRA)}{kick('Imigração · Família',TERRA)}
 {title(f'Reagrupação familiar: {hl("como funciona",TERRA)}',G,165,76,920)}
 {body('A residência temporal para familiares de quem já mora na Espanha, segundo a ficha oficial.',G,430,36,900)}
 <div class=abs style="left:0;top:690px;width:1080px;height:660px;background:{G};clip-path:polygon(0 5%,100% 0,100% 100%,0 100%)"></div>{full(i_cover(),520,720)}{foot(IV)}{swipe(IV,1262)}"""),
 sl2(1,6,IV,G,TERRA,'Quem pode reagrupar','Residente com um ano na Espanha','O reagrupante deve ser estrangeiro residente, com um ano de residência e autorização por ao menos outro ano. A autorização do familiar só sai após a renovação do reagrupante.',i_quem(),G,60),
 slB(G,IV,GOLD,'Quem pode vir','Familiares reagrupáveis','Cônjuge ou parceiro (apenas um), filhos menores de 18 anos ou com necessidade de apoio, e ascendentes de primeiro grau maiores de 65 anos, a cargo do reagrupante.',i_fam(),G2,66,460),
 sl2(3,6,SAND,G,TERRA,'Requisitos','Meios econômicos e moradia','Meios regulares: 150% do IPREM mensal para duas pessoas, mais 50% por membro adicional. Moradia adequada, comprovada por relatório da Comunidade Autônoma.',i_meios(),G,60),
 slB(IV,G,TERRA,'Como pedir','Quem apresenta e onde','O reagrupante pede na Oficina de Extranjería da província ou pela sede eletrônica, com o formulário EX-02. Documentos estrangeiros: tradução juramentada e legalização ou apostila.',i_pedir(),TERRA,62,490),
 sl2(5,6,G,IV,GOLD,'Prazos','O que a ficha oficial prevê','A ficha prevê dois meses para a resolução. Concedida a autorização, o familiar pede o visto em até dois meses e, após a entrada, solicita a TIE em um mês.',i_prazos(),TERRA,60),
 closing(1350,TERRA,IV,'#F3D79A','Fonte: Ministerio de Inclusión, Hoja 8 (atualizada em maio de 2025). Consulta em 27/12/2026.',top=.09)]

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
