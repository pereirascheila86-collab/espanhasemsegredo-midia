import math
import base64, asyncio, os, html, sys, subprocess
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


def docico(x,y,s,c,acc=None,fold=IV):
    return rr(x,y,s,P('M-30 -40H12L30 -22V40H-30Z',c)+P('M12 -40V-22H30Z',acc or c,extra='opacity=".55"')+P('M-18 -4H18M-18 12H18M-18 28H4',st=fold,w=5))

def tl(x,y,t,fs,c,w=900,ls=3): return T(x,y,t,fs,c,'Inter',w,ls)
def tL(x,y,t,fs,c,w=900,ls=3): return T(x,y,t,fs,c,'Inter',w,ls,'start')
def bill(x,y,s,rot,main,txtc,label,sub=None):
    inner=R(-190,-105,380,210,main,18,G,7)+R(-166,-82,332,164,'none',10,txtc,3)+C(-120,0,34,txtc)+tl(-120,12,'€',40,main,900,0)+serif(40,22,label,64,txtc)
    if sub: inner+=tl(40,60,sub,20,txtc,800,3)
    return rr(x,y,s,inner,rot)
def arrow_up(x,y,s,c): return rr(x,y,s,P('M0 60V-50M-34 -16L0 -56L34 -16',st=c,w=14))
# ================= 31/12/2026 =================
def tL(x,y,t,fs,c,w=900,ls=3): return T(x,y,t,fs,c,'Inter',w,ls,'start')
def pill(x,y,w,h,bg,fg,t,fs=22,st=GOLD,ls=3):
    return R(x-w/2,y-h/2,w,h,bg,h/2,st,5)+tl(x,y+fs*.35,t,fs,fg,900,ls)
def card(x,y,w,h,bg=IV,st=G,rx=18): return R(x,y,w,h,bg,rx,st,6)
def case(x,y,s,c,acc):
    return rr(x,y,s,R(-44,-30,88,64,c,10,G,5)+P('M-16 -30V-44H16V-30',st=G,w=6)+R(-44,-6,88,8,acc,0)+R(-8,-12,16,20,acc,3,G,3))
def tower(x,base,w,h,c=SAND,st=G,sw=6,slit=G,flag=None):
    g=R(x-w/2,base-h,w,h,c,0,st,sw)
    n=5; mw=w/(2*n-1)
    for i in range(n): g+=R(x-w/2+i*2*mw,base-h-mw*.9,mw,mw*.9,c,0,st,sw)
    g+=R(x-6,base-h*.7,12,h*.2,slit,4)+R(x-6,base-h*.4,12,h*.2,slit,4)
    if flag: g+=P(f'M{x} {base-h-mw*.9}V{base-h-mw*.9-70}',st=st,w=5)+P(f'M{x} {base-h-mw*.9-70}L{x+54} {base-h-mw*.9-52}L{x} {base-h-mw*.9-34}Z',flag)
    return g

# ---------- NOTÍCIA: RD 1074/2026 ----------
def n_cover():
    g=P('M130 340C130 300 220 300 220 340',st=G,w=0)
    # globe
    g+=C(215,95,64,G2,G,6)+P('M151 95H279M215 31V159',st=GOLD,w=4)+P('M165 55C200 80 200 110 165 135M265 55C230 80 230 110 265 135',st=GOLD,w=4)
    # foreign diploma scroll
    g+=R(75,190,300,210,SAND,14,G,7)+R(75,190,300,34,G,14)+R(75,208,300,16,G)
    g+=''.join(R(110,250+i*34,230,12,IV,6,G,3) for i in range(3))+C(300,372,34,TERRA,GOLD,5)+P('M288 392L282 430L300 416L318 430L312 392',TERRA,G,4)
    g+=tl(225,470,'TÍTULO ESTRANGEIRO',24,G,900,3)
    # arrow
    g+=P('M400 300Q540 170 680 250',st=TERRA,w=8,extra='stroke-dasharray="3 18"')+P('M650 210L690 256L632 270',st=TERRA,w=9)
    # spanish university
    g+=P('M690 215L830 120L970 215Z',TERRA,G,6)+R(710,215,240,200,IV,0,G,6)+R(698,410,264,26,G,6)
    g+=''.join(R(728+i*54,232,28,170,SAND,0,G,4) for i in range(4))+C(830,170,20,GOLD,G,4)
    g+=P('M830 120V70M830 70L880 84L830 98Z',GOLD,G,4)
    g+=tl(830,480,'RECONHECIMENTO NA ESPANHA',24,G,900,3)
    return g
def n_doc():
    g=card(340,30,400,520,IV,GOLD,16)+R(340,30,400,84,G,16)+R(340,70,400,44,G)
    g+=tl(540,66,'REAL DECRETO',28,GOLD,900,6)+serif(540,106,'1074/2026',44,IV)
    g+=''.join(R(386,160+i*52,308,14,SAND,7,G,3) for i in range(6))
    g+=C(540,500,0,G)+R(396,452,288,60,TERRA,30,GOLD,5)+tl(540,488,'SUBSTITUI O RD 889/2022',17,IV,900,1)
    g+=rr(170,200,1,C(0,0,110,GOLD,IV,6)+tl(0,-40,'26',72,G,900,0)+tl(0,-12,'NOV',28,G,900,6)+tl(0,34,'APROVADO',22,G,900,3))
    g+=rr(910,200,1,C(0,0,110,IV,GOLD,6)+tl(0,-42,'28',72,G,900,0)+tl(0,-14,'NOV',28,TERRA,900,6)+tl(0,26,'BOE Nº 296',22,G,900,2)+tl(0,50,'PUBLICADO',20,TERRA,900,3))
    g+=P('M280 200H340M740 200H800',st=GOLD,w=6,extra='stroke-dasharray="4 12"')
    return g
def n_vig():
    g=P('M190 220H890',st=G,w=0)
    g+=''.join(R(228+i*62,190,56,60,[IV,SAND][i%2],8,G,4) for i in range(10))
    g+=tl(540,300,'50 DIAS APÓS A PUBLICAÇÃO',26,G,900,5)
    g+=rr(120,220,1,C(0,0,92,G,GOLD,6)+tl(0,-18,'28',58,GOLD,900,0)+tl(0,12,'NOV',24,IV,900,5)+tl(0,38,'BOE',20,IV,900,4))
    g+=rr(960,220,1,C(0,0,100,TERRA,GOLD,6)+tl(0,-26,'17',64,IV,900,0)+tl(0,2,'JAN 2027',24,IV,900,3)+tl(0,34,'EM VIGOR',20,GOLD,900,3))
    g+=pill(540,396,560,54,G,GOLD,'DATA CALCULADA PELO CÔMPUTO DOS DIAS',19,GOLD,2)
    return g
def n_prazo():
    g=''
    for i in range(6):
        x=70+i*158
        g+=R(x,100,140,170,IV,14,GOLD,6)+R(x,100,140,44,GOLD,14)+R(x,128,140,16,GOLD)+tl(x+70,134,'MÊS',18,G,900,4)+serif(x+70,232,str(i+1),84,G if i<5 else TERRA)
    g+=check(70+5*158+70,296,0,G,IV)
    g+=P('M140 330H940',st=GOLD,w=6)+rr(940,330,1,P('M-26 -22L8 0L-26 22',st=GOLD,w=8))
    g+=pill(540,420,720,60,G,IV,'PRAZO MÁXIMO PARA RESOLVER · ART. 13.2',24,GOLD,3)
    g+=tl(540,500,'CONTADO DA ENTRADA DA SOLICITAÇÃO',22,IV,900,4)
    return g
def n_opt():
    g=card(60,30,620,390,IV,GOLD,18)+R(60,30,620,56,G,18)+R(60,64,620,22,G)
    g+=C(98,58,8,TERRA)+C(124,58,8,GOLD)+C(150,58,8,SAND)+R(190,44,440,28,G2,14)+tl(410,64,'CIENCIA.GOB.ES',17,SAND,900,3)
    g+=R(100,120,540,70,SAND,10,G,4)+tL(124,162,'ANTES DA VIGÊNCIA: PEDIDO EM ANDAMENTO',19,G,900,1)
    g+=R(100,214,540,70,G,10,GOLD,4)+tL(124,256,'ACOLHER-SE AO NOVO PROCEDIMENTO',19,GOLD,900,1)
    g+=R(540,226,86,46,GOLD,23,G,4)+C(603,249,17,IV,G,4)
    g+=pill(370,350,380,52,TERRA,IV,'CANAL NO SITE DO MINISTÉRIO',18,GOLD,2)
    g+=rr(860,200,1,C(0,0,140,TERRA,GOLD,7)+tl(0,-20,'30',120,IV,900,0)+tl(0,34,'DIAS NATURAIS',24,IV,900,3)+tl(0,66,'APÓS A VIGÊNCIA',18,IV,900,2))
    return g
NT=[
 page(1350,TERRA,f"""{bracket('#F3D79A')}{kick('Notícia · Títulos estrangeiros','#F3D79A')}
 {title(f'Novo decreto muda o reconhecimento de {hl("títulos universitários estrangeiros","#F3D79A")}',IV,165,64,920)}
 {body('O que o Real Decreto 1074/2026 prevê para quem busca homologação ou equivalência na Espanha. Consulta em 31/12/2026.',IV,520,33,900)}
 <div class=abs style="left:0;top:690px;width:1080px;height:660px;background:{IV};clip-path:polygon(0 7%,100% 0,100% 100%,0 100%)"></div>{svg('0 0 1080 540',f'<g transform="translate(0 -4)">{n_cover()}</g>',1080,540,'left:0;top:730px')}{foot(G)}{swipe(G,1262)}"""),
 sl2(1,6,SAND,G,TERRA,'O que foi publicado','Real Decreto 1074/2026','Aprovado em 26/11 e publicado no BOE em 28/11/2026, regula o reconhecimento acadêmico e profissional de titulações universitárias oficiais obtidas em sistemas universitários estrangeiros. Deroga o RD 889/2022.',n_doc(),G,62),
 slB(IV,G,TERRA,'Vigência','Entra em vigor 50 dias após a publicação','O decreto entra em vigor 50 dias depois da publicação no BOE. Pelo cômputo dos dias, a data é 17/01/2027.',n_vig(),SAND,64,470),
 sl2(3,6,G2,IV,GOLD,'Prazo','Seis meses para resolver','O artigo 13.2 fixa prazo máximo de seis meses para resolver, contados da data em que a solicitação teve entrada no órgão competente.',n_prazo(),TERRA,62),
 slB(G,IV,GOLD,'Pedidos em andamento','Quem já pediu pode optar pelo novo regime','Quem já tinha solicitação antes da vigência pode pedir para se acolher ao novo procedimento, em até 30 dias naturais, por canal habilitado no site do Ministério de Ciência, Inovação e Universidades.',n_opt(),SAND,60,470),
 closing(1350,TERRA,IV,'#F3D79A','Fonte: BOE nº 296, de 28/11/2026 (BOE-A-2026-25029), Real Decreto 1074/2026. Consulta em 31/12/2026.',top=.09)]

# ---------- CULTURA: Cuenca ----------
def c_cover():
    g=R(0,0,1080,800,SAND)+C(210,150,76,GOLD)+''.join(P(f'M{210+math.cos(i*math.pi/6)*100:.0f} {150+math.sin(i*math.pi/6)*100:.0f}L{210+math.cos(i*math.pi/6)*128:.0f} {150+math.sin(i*math.pi/6)*128:.0f}',st=GOLD,w=7) for i in range(12))
    g+=P('M0 430L170 330L330 400L520 300L700 400L880 320L1080 400V800H0Z',G2,extra='opacity=".55"')
    # left cliff
    g+=P('M0 420H380L350 560L400 800H0Z',G2,G,6)+''.join(P(f'M{20+i*10} {470+i*52}H{330-i*8}',st=SAND,w=4,extra='opacity=".5"') for i in range(5))
    # right cliff + houses
    g+=P('M720 330H1080V800H640L700 560Z',G2,G,6)+''.join(P(f'M{700+i*8} {420+i*52}H1060',st=SAND,w=4,extra='opacity=".5"') for i in range(5))
    for x,w,h,c in [(900,150,150,IV),(770,130,190,SAND),(1030,100,120,IV)]:
        g+=R(x-w/2,330-h,w,h,c,0,G,6)+P(f'M{x-w/2-10} {330-h}L{x} {330-h-48}L{x+w/2+10} {330-h}Z',TERRA,G,6)
        g+=R(x-18,330-h+34,36,44,G,4)+P(f'M{x-18} {330-h+56}H{x+18}',st=GOLD,w=3)
    # hanging balconies over gap
    for i,(bx,by) in enumerate([(715,300),(690,214)]):
        g+=R(bx-50,by,70,16,TERRA,3,G,4)+P(f'M{bx-48} {by}V{by-34}M{bx-14} {by}V{by-34}M{bx+16} {by}V{by-34}M{bx-50} {by-34}H{bx+18}',st=G,w=4)+P(f'M{bx-20} {by+16}L{bx+10} {by+60}',st=G,w=4)
    # footbridge
    g+=P('M380 430Q540 470 700 430',st=G,w=7)+''.join(P(f'M{400+i*50} {440+ (1-((i*50-150)/150)**2)*0}V{470}',st=G,w=0) for i in range(0))
    g+=''.join(P(f'M{390+i*52} {432+abs(i-3)*0}V{462}',st=G,w=4) for i in range(7))
    # river
    g+=R(0,716,1080,84,G)+waves(724,GOLD,2,18,4,0,1080)
    g+=pill(540,764,560,44,G2,IV,'CUENCA · CASTELA-LA MANCHA',20,GOLD,3)
    return g
def c_unesco():
    g=C(540,230,170,GOLD,IV,8)+C(540,230,140,'none',G,4)+tl(540,160,'PATRIMÔNIO MUNDIAL',15,G,900,2)+serif(540,270,'1996',108,G)+tl(540,320,'UNESCO',26,TERRA,900,8)
    # walled town skyline
    g+=P('M0 700V520Q250 470 540 510T1080 500V700Z',G2,GOLD,5)
    g+=P('M120 520V470H960V520',IV,GOLD,5)
    g+=''.join(R(120+i*42,452,22,22,IV,0,GOLD,3) for i in range(21))
    g+=tower(160,520,70,150,IV,GOLD,5)+tower(930,520,70,170,IV,GOLD,5)
    g+=R(470,420,150,100,IV,0,GOLD,5)+P('M540 420V360M540 360L590 374L540 388Z',TERRA,GOLD,3)+P('M500 520V470C500 450 580 450 580 470V520Z',G)
    g+=tl(540,620,'CIUDAD HISTÓRICA FORTIFICADA',28,IV,900,4)+tl(540,664,'CRITÉRIOS (II) E (V)',22,GOLD,900,6)
    return g
def c_med():
    g=P('M0 700H1080',st=G,w=6)
    g+=R(60,420,250,280,SAND,0,G,6)+''.join(R(60+i*50,396,26,26,SAND,0,G,4) for i in range(5))+R(770,420,250,280,SAND,0,G,6)+''.join(R(770+i*50,396,26,26,SAND,0,G,4) for i in range(5))
    g+=tower(540,700,300,500,SAND,G,7,G,GOLD)
    g+=P('M440 700V600C440 540 640 540 640 600V700Z',G)+P('M440 600H640',st=GOLD,w=5)+''.join(P(f'M{455+i*22} 700V620',st=GOLD,w=3) for i in range(9))
    g+=rr(180,300,1,P('M0 -70L60 -46V10C60 46 30 66 0 82C-30 66 -60 46 -60 10V-46Z',G,GOLD,6)+P('M-24 6L-6 26L28 -16',st=GOLD,w=10))
    g+=rr(900,300,1,C(0,0,70,GOLD,G,6)+P('M-34 8L-8 34L38 -22',st=G,w=12))
    g+=pill(540,40,700,52,G,GOLD,'CONSTRUÍDA COM FINS DEFENSIVOS',24,GOLD,3)
    g+=pill(540,752,700,52,G2,IV,'EM EXCELENTE ESTADO DE CONSERVAÇÃO',22,GOLD,2)
    return g
def c_hoz():
    g=R(0,0,1080,800,SAND)+'<g transform="translate(0 120)">'+P('M0 150H400L370 360L430 560H0Z',SAND,G,6)+''.join(P(f'M0 {200+i*64}H{380-i*10}',st=G,w=4,extra='opacity=".35"') for i in range(6))
    g+=P('M1080 120H700L740 340L680 560H1080Z',G2,G,6)
    # houses on left cliff, balconies hanging into the gap
    for x,h,c in [(120,170,IV),(250,200,TERRA),(350,150,IV)]:
        g+=R(x-60,150-h,120,h,c,0,G,6)+R(x-18,150-h+36,36,44,G,4)
        g+=R(x-18,150-h+110,36,44,G,4)
    g+=''.join(R(x-58,130,0,0,G) for x in (0,))
    for bx,by in [(400,170),(405,262)]:
        g+=R(bx-10,by,120,18,TERRA,3,G,4)+P(f'M{bx-4} {by}V{by-40}M{bx+50} {by}V{by-40}M{bx+104} {by}V{by-40}M{bx-6} {by-40}H{bx+110}',st=G,w=4)
    g+=P('M200 150V560M300 150V560',st=G,w=0)
    g+=P('M430 560Q540 620 680 560V720H430Z',G,GOLD,5)+waves(640,GOLD,3,22,5,440,690)
    g+='</g>'
    g+=pill(200,430,300,52,G,GOLD,'CASAS COLGADAS',24,GOLD,3)
    g+=pill(870,150,300,52,TERRA,IV,'HOZ DO RIO HUÉCAR',22,GOLD,3)
    g+=tl(540,46,'SUSPENSAS NO ALTO DA HOZ',24,G,900,5)
    return g
def big(a): return a
CC=[
 reel(G,GOLD,IV,title(f'Em Cuenca, casas {hl("suspensas","#F3D79A")} sobre um desfiladeiro',IV,230,88,900)+body('Você conhece Cuenca? A cidade espanhola é Patrimônio Mundial da UNESCO.',IV,640,44,900)+full(c_cover(),800,900)),
 jr(TERRA,'#F3D79A',IV,'Inscrita em 1996','A Ciudad histórica fortificada de Cuenca foi inscrita pela UNESCO em 1996, pelos critérios (ii) e (v).',c_unesco(),by=480,ay=900),
 jr(IV,TERRA,G,'Cidade medieval fortificada','Segundo a UNESCO, é uma cidade medieval fortificada em excelente estado de conservação, construída pelos muçulmanos com fins defensivos.',c_med(),by=480,ay=900),
 jr(SAND,TERRA,G,'As casas colgadas','Suspensas no alto da hoz do rio Huécar, as casas colgadas são um dos traços mais conhecidos de Cuenca.',c_hoz(),by=480,ay=900),
 closing(1920,G2,IV,GOLD,'Fonte: UNESCO, Centro do Patrimônio Mundial, Ciudad histórica fortificada de Cuenca (ref. 781). Consulta em 31/12/2026.',logo=460,serif_sz=88,top=.2)]

# ---------- IMIGRAÇÃO: Hoja 49 ----------
def i_cover():
    g=''
    for i in range(5):
        h=110+i*48; x=50+i*142
        g+=R(x,420-h,126,h,IV if i<4 else GOLD,8,G,6)+serif(x+63,420-h+62,str(i+1),58,G)+tl(x+63,420-h+92,'ANO',17,TERRA if i<4 else G,900,5)
    g+=rr(880,150,1,R(-120,-76,240,152,GOLD,16,IV,6)+C(-60,-14,26,G)+P('M-96 52C-96 18 -24 18 -24 52Z',G)+P('M-8 -40H92M-8 -12H92M-8 16H60',st=G,w=7)+serif(66,52,'∞',44,G))
    g+=tl(880,262,'INDEFINIDA',22,IV,900,5)+tl(400,470,'CINCO ANOS DE RESIDÊNCIA LEGAL E CONTÍNUA',21,GOLD,900,3)
    return g
def i_oque():
    g=card(210,30,660,380,IV,GOLD,22)+R(210,30,660,74,G,22)+R(210,80,660,24,G)
    g+=tl(540,76,'RESIDÊNCIA DE LONGA DURAÇÃO',27,GOLD,900,4)
    g+=R(250,140,170,200,SAND,10,G,4)+C(335,208,36,G)+P('M270 330C270 262 400 262 400 330Z',G)
    g+=''.join(R(450,150+i*46,380,16,SAND,8,G,3) for i in range(4))
    g+=rr(740,350,1,C(0,0,70,TERRA,GOLD,6)+tl(0,-6,'INDEFINIDA',17,IV,900,2)+serif(0,38,'∞',44,IV),-8)
    g+=rr(190,450,1,C(0,0,74,TERRA,GOLD,6)+P('M-34 6L0 -28L34 6V34H-34Z',IV)+R(-9,10,18,24,G))
    g+=tl(190,566,'RESIDIR',22,IV,900,4)
    g+=rr(890,450,1,C(0,0,74,TERRA,GOLD,6)+case(0,4,1.1,IV,G))
    g+=tl(890,566,'TRABALHAR',22,IV,900,4)
    g+=pill(540,500,420,60,G,GOLD,'COMO OS ESPANHÓIS',24,IV,3)
    return g
def i_regra():
    g=''
    for i in range(5):
        x=70+i*172
        g+=R(x,30,150,110,IV,12,GOLD,5)+tl(x+75,70,'ANO',20,TERRA,900,6)+serif(x+75,122,str(i+1),56,G)
    g+=P('M70 170H950',st=GOLD,w=4)+rr(990,100,1,P('M0 -50V50M0 -50L56 -30L0 -10',GOLD,IV,5))
    for x,a,b in [(50,'ATÉ 6 MESES','SEGUIDOS'),(375,'ATÉ 10 MESES','SOMA NOS 5 ANOS'),(700,'ATÉ 18 MESES','SE POR TRABALHO')]:
        g+=R(x+10,220,310,200,G2,18,GOLD,5)+case(x+72,320,1.0,IV,TERRA)+tL(x+118,276,'AUSÊNCIA',16,SAND,900,4)+tL(x+118,326,a.split()[1]+' '+a.split()[2],32,GOLD,900,1)+tL(x+118,362,b,14,IV,900,1)
    return g
def i_exc():
    g=''
    def cc(x,y,ic,l1,l2):
        return card(x,y,440,230,IV,G,20)+ic(x+80,y+115)+tL(x+160,y+104,l1,20,G,900,0)+tL(x+160,y+140,l2,19,TERRA,900,1)
    g+=cc(60,10,lambda x,y:C(x,y,56,GOLD,G,5)+serif(x,y+22,'€',64,G),'APOSENTADORIA','CONTRIBUTIVA')
    g+=cc(580,10,lambda x,y:P(f'M{x-48} {y+6}L{x} {y-42}L{x+48} {y+6}V{y+46}H{x-48}Z',TERRA,G,5)+serif(x,y+34,'3',44,IV),'NASCIDO NA ESPANHA','3 ANOS AO FAZER 18')
    g+=cc(60,260,lambda x,y:R(x-36,y-50,72,100,G,8,GOLD,5)+C(x,y-8,18,GOLD)+tl(x,y+34,'ES',17,GOLD,900,2),'EX-ESPANHOL','DE ORIGEM')
    g+=cc(580,260,lambda x,y:P(f'M{x} {y-52}L{x+44} {y-34}V{y+8}C{x+44} {y+34} {x+20} {y+48} {x} {y+58}C{x-20} {y+48} {x-44} {y+34} {x-44} {y+8}V{y-34}Z',G,GOLD,5)+P(f'M{x-18} {y+4}L{x-4} {y+20}L{x+22} {y-14}',st=GOLD,w=8),'REFUGIADO','OU APÁTRIDA')
    return g
def i_req():
    g=P('M240 40L400 100V250C400 340 330 394 240 430C150 394 80 340 80 250V100Z',IV,GOLD,7)
    g+=P('M170 240L225 300L320 175',st=G,w=22)+tl(240,480,'SEM ANTECEDENTES PENAIS',20,IV,900,2)+tl(240,508,'5 ÚLTIMOS ANOS DE RESIDÊNCIA',16,GOLD,900,2)
    g+=card(470,30,560,500,IV,GOLD,20)+R(470,30,560,60,G,20)+R(470,66,560,24,G)+tl(750,72,'DOCUMENTOS',24,GOLD,900,6)
    for i,t in enumerate(['FORMULÁRIO EX-11','PASSAPORTE COMPLETO','TAXA: MODELO 790 · 052','TRADUÇÃO JURAMENTADA','APOSTILA OU LEGALIZAÇÃO']):
        y=140+i*76
        g+=check(520,y,24,G,IV)+tL(560,y+8,t,22,G,900,1)+P(f'M500 {y+38}H1000',st=SAND,w=3)
    return g
def i_como():
    g=rr(250,170,1,R(-190,-110,380,220,IV,14,G,6)+R(-168,-88,336,176,G2,6)+tl(0,-6,'MERCURIO',32,GOLD,900,5)+tl(0,32,'SEDE ELETRÔNICA',18,IV,800,3)+R(-230,110,460,26,IV,13,G,5))
    g+=rr(760,170,1,P('M-150 40L0 -80L150 40Z',TERRA,G,6)+R(-120,40,240,100,IV,0,G,6)+''.join(R(-100+i*58,52,28,80,SAND,0,G,4) for i in range(4)))
    g+=tl(760,342,'OFICINA DE EXTRANJERÍA',18,G,900,3)
    g+=R(90,356,420,56,G,28,GOLD,5)+R(540,356,440,56,TERRA,28,GOLD,5)
    g+=tl(300,392,'2 MESES ANTES',22,GOLD,900,3)+tl(760,392,'ATÉ 3 MESES DEPOIS',22,IV,900,3)+C(525,384,26,GOLD,G,6)
    g+=tl(525,440,'VENCIMENTO DA AUTORIZAÇÃO',18,G,900,4)
    return g
IM=[
 page(1350,IV,f"""{bracket(TERRA)}{kick('Imigração · Hoja 49',TERRA)}
 {title(f'Cinco anos na Espanha? Veja a residência de {hl("longa duração",TERRA)}',G,165,66,920)}
 {body('O que diz a Hoja 49 do Ministério de Inclusão sobre a residência de longa duração nacional.',G,500,34,900)}
 <div class=abs style="left:0;top:690px;width:1080px;height:660px;background:{G};clip-path:polygon(0 8%,100% 0,100% 100%,0 100%)"></div>{full(i_cover(),540,740)}{foot(IV)}{swipe(IV,1262)}"""),
 sl2(1,7,G,IV,GOLD,'O que é','Residir e trabalhar de forma indefinida','Para quem não é cidadão da UE, do EEE ou da Suíça, a autorização permite residir e trabalhar de forma indefinida, nas mesmas condições que os espanhóis.',i_oque(),TERRA,58),
 slB(SAND,G,TERRA,'Regra geral','Cinco anos de residência legal e contínua','Exige-se residência legal e contínua nos cinco anos anteriores ao pedido. Ausências: até 6 meses seguidos, somando até 10 meses; por motivo laboral, até 18 meses no total.',i_regra(),G,62,450),
 sl2(3,7,IV,G,TERRA,'Exceções ao prazo','Alguns casos não exigem os cinco anos','A ficha lista, entre outros: aposentadoria contributiva, nascidos na Espanha com 3 anos de residência ao fazer 18, ex-espanhóis de origem, refugiados e apátridas.',i_exc(),TERRA,58),
 sl2(4,7,TERRA,IV,'#F3D79A','Requisitos e documentos','Sem antecedentes e com a documentação','Sem antecedentes penais na Espanha e nos países de residência dos últimos 5 anos. Formulário EX-11, passaporte, taxa (modelo 790, código 052) e tradução juramentada com apostila ou legalização.',i_req(),G,58),
 slB(G2,IV,GOLD,'Como e quando','Mercurio ou Oficina de Extranjería','Pedido nos dois meses anteriores ao vencimento da autorização ou até três meses depois. A ficha oficial prevê três meses para resolver. A TIE se pede em até um mês após a concessão.',i_como(),SAND,62,470),
 closing(1350,G,IV,GOLD,'Fonte: Ministerio de Inclusión, Hoja 49 (atualizada em maio de 2025). Consulta em 31/12/2026.',top=.09)]

def reel_mp4(n):
    d=3.5; f=.4
    cmd=['ffmpeg','-y','-loglevel','error']
    for i in range(n): cmd+=['-loop','1','-t',str(d),'-i',OUT+f'cultura-{i+1}.png']
    flt=''.join(f'[{i}:v]format=yuv420p,fade=t=in:st=0:d={f},fade=t=out:st={d-f}:d={f}[v{i}];' for i in range(n))
    flt+=''.join(f'[v{i}]' for i in range(n))+f'concat=n={n}:v=1:a=0[o]'
    cmd+=['-filter_complex',flt,'-map','[o]','-r','30','-pix_fmt','yuv420p',OUT+'cultura-reel.mp4']
    subprocess.run(cmd,check=True)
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
reel_mp4(len(CC))
