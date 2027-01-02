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
    return reel(bg,acc,fg,title(tt,fg,240,76,900)+body(txt,fg,by,50)+full(art,800,ay))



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
    return reel(bg,acc,fg,title(tt,fg,240,76,900)+body(txt,fg,by,50)+full(art,800,ay))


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

# ================= 01/01/2027 =================
def lattice(x0,x1,ya,yb,n,c,w=4):
    """zigzag between two horizontal lines (ya top, yb bottom) from x0 to x1"""
    d=f'M{x0} {yb}'; step=(x1-x0)/n
    for i in range(n):
        xa=x0+i*step; d+=f'L{xa+step/2:.1f} {ya}L{xa+step:.1f} {yb}'
    return P(d,st=c,w=w)
def vlattice(xl,xr,ytop,ybot,n,c,w=4):
    d=f'M{xl} {ybot}'; step=(ybot-ytop)/n
    for i in range(n):
        ya=ybot-i*step
        d+=f'L{xr} {ya-step/2:.1f}L{xl} {ya-step:.1f}'
    return P(d,st=c,w=w)


# ================= 02/01/2027 =================
LG='#F3D79A'
def crown(x,y,s,c,acc):
    return rr(x,y,s,P('M-60 30L-70 -30L-32 0L0 -44L32 0L70 -30L60 30Z',c,G,6)+R(-60,30,120,18,acc,4,G,5)+C(-70,-32,9,acc)+C(0,-46,9,acc)+C(70,-32,9,acc))
def mic(x,y,s,c):
    return rr(x,y,s,R(-22,-60,44,84,c,22,G,6)+P('M-44 -6C-44 40 44 40 44 -6M0 34V70M-30 70H30',st=G,w=7))

# ---------- NOTÍCIA: investidura de Feijóo convocada ----------
def n_cover():
    g=R(0,470,1080,70,SAND)
    # frontão
    g+=P('M330 176H750L540 70Z',SAND,G,6)+C(540,138,26,GOLD,G,5)+star(540,138,14,G)
    g+=R(320,176,440,22,G,4)
    for i in range(6):
        x=350+i*76
        g+=R(x,202,40,206,IV,6,G,5)+P(f'M{x+10} 208V402M{x+20} 208V402M{x+30} 208V402',st=SAND,w=3)+R(x-6,196,52,14,SAND,3,G,4)+R(x-6,402,52,14,SAND,3,G,4)
    for i in range(4):
        g+=R(300-i*0+ i*10,416+i*14,480-i*20,14,SAND if i%2==0 else IV,2,G,4)
    # leões
    for sx in (190,890):
        d=1 if sx<540 else -1
        g+=R(sx-70,400,140,40,G,6)+E_(sx,372,62,34,GOLD,G,6)+C(sx+d*58,340,30,GOLD,G,6)+C(sx+d*58,340,40,'none',TERRA,8)+P(f'M{sx-d*62} 374C{sx-d*100} 380 {sx-d*100} 420 {sx-d*74} 432',st=G,w=6)
        g+=C(sx+d*68,334,5,G)
    g+=pill(540,498,560,50,G,GOLD,'DEBATE: 12 E 13 DE JANEIRO',22,IV,3)
    return g
def n_conv():
    g=R(0,470,1080,110,G2)
    # tribuna
    g+=P('M150 470L180 250H430L460 470Z',G,GOLD,6)+R(170,230,280,30,SAND,6,G,5)+mic(310,180,1.0,IV)
    g+=tl(315,360,'CONGRESSO',26,GOLD,900,6)+tl(315,400,'DOS DEPUTADOS',22,IV,800,5)
    # pergaminho
    g+=R(580,110,380,300,IV,18,GOLD,6)+crown(770,200,1.0,GOLD,TERRA)
    g+=tl(770,300,'PROPOSTA DO REI',24,G,900,4)+P('M630 330H910M630 360H910M630 390H830',st=SAND,w=6)
    g+=pill(770,456,300,50,TERRA,IV,'CONVOCAÇÃO: 29/12',21,GOLD,3)
    return g
def n_dias():
    g=''
    for i,(d,m,lab_,ic) in enumerate([(12,'JAN','DEBATE','mic'),(13,'JAN','VOTAÇÃO','urna')]):
        x=70+i*520
        g+=R(x,40,430,380,IV,22,GOLD,7)+R(x,40,430,92,TERRA,22)+R(x,110,430,22,TERRA)
        g+=tl(x+215,104,f'{m}',30,IV,900,8)+serif(x+215,236,str(d),140,G)
        g+=tl(x+215,292,lab_,34,TERRA,900,6)
        if ic=='mic': g+=mic(x+215,385,0.0001,G)
    # seta
    g+=P('M505 230H565',st=GOLD,w=10)+P('M545 206L569 230L545 254',st=GOLD,w=10)
    # ícones
    g+=mic(285,372,0.5,G)
    g+=rr(805,372,.78,R(-42,-22,84,56,G,8,GOLD,5)+R(-22,-28,44,8,GOLD,3)+R(-12,-62,24,40,IV,3,G,4)+P('M-6 -50H6M-6 -40H6',st=TERRA,w=4))
    g+=pill(540,446,700,48,G,GOLD,'1ª VOTAÇÃO: 13 DE JANEIRO, SEGUNDO A IMPRENSA',19,IV,2)
    return g
def n_hemi():
    import math as m
    radii=[170+i*32 for i in range(8)]; tot=sum(radii)
    counts=[round(350*r/tot) for r in radii]; counts[-1]+=350-sum(counts)
    pts=[]
    for r,c in zip(radii,counts):
        for j in range(c):
            a=m.pi-(j+.5)/c*m.pi
            pts.append((a,r))
    pts.sort(key=lambda p:-p[0])
    g=''
    for k,(a,r) in enumerate(pts):
        x=540+r*m.cos(a); y=520-r*m.sin(a)
        g+=C(f'{x:.1f}',f'{y:.1f}',8.6,GOLD if k<176 else IV)
    g+=serif(540,486,'176',92,GOLD)+tl(540,528,'DE 350 VOTOS',24,IV,900,5)
    return g
def n_apoio():
    g=''
    for i,(t,c,tc) in enumerate([('PP',G,IV),('VOX',TERRA,IV),('UPN',G2,IV)]):
        x=150+i*120; 
        g+=C(x,130+i*0,58,c,GOLD,6)+tl(x,142,t,34,tc,900,2)
        g+=P(f'M{x+50} {140}C{x+110} 200 {x+190} 230 540 250',st=GOLD,w=5,extra='stroke-dasharray="3 12"') if False else ''
    g=''
    for i,(t,c) in enumerate([('PP',G),('VOX',TERRA),('UPN',G2)]):
        y=90+i*120
        g+=C(170,y,52,c,GOLD,6)+tl(170,y+11,t,30,IV,900,2)
        g+=P(f'M222 {y}C330 {y} 340 240 460 240',st=G,w=5,extra='stroke-dasharray="3 12"')
    g+=R(460,170,250,140,IV,18,G,6)+check(520,240,26,G,IV)+tl(620,232,'VOTO A',24,G,900,3)+tl(620,262,'FAVOR',24,G,900,3)
    g+=P('M710 240H770',st=G,w=5,extra='stroke-dasharray="3 12"')
    g+=R(770,160,280,160,SAND,18,TERRA,6)+C(825,215,22,'none',TERRA,6)+P('M825 201V215L836 223',st=TERRA,w=5)+tl(940,206,'ACORDO',20,G,900,3)+tl(940,232,'DE GOVERNO',20,G,900,3)+tl(910,290,'EM NEGOCIAÇÃO',17,TERRA,900,2)
    g+=pill(615,420,760,50,G,GOLD,'ANÚNCIOS DOS PARTIDOS, SEGUNDO A IMPRENSA',19,IV,2)
    return g
NT=[
 page(1350,G,f"""{bracket(GOLD)}{kick('Notícia · Política',GOLD)}
 {title(f'Investidura de Feijóo: o debate foi {hl("convocado","#F3D79A")} para 12 e 13 de janeiro',IV,165,62,920)}
 {body('O que se sabe, segundo a imprensa e a Constituição. Consulta em 02/01/2027.',IV,490,34,900)}
 <div class=abs style="left:0;top:650px;width:1080px;height:700px;background:{IV};clip-path:polygon(0 6%,100% 0,100% 100%,0 100%)"></div>{svg('0 0 1080 540',n_cover(),1080,540,'left:0;top:715px')}{foot(G)}{swipe(G,1262)}"""),
 sl2(1,6,IV,G,TERRA,'Convocação','Quem convocou e quando','A presidenta do Congresso, Cayetana Álvarez de Toledo, fixou o debate para 12 e 13 de janeiro, segundo Infobae e Democrata (29/12). O Rei já havia proposto Feijóo como candidato.',n_conv(),SAND,62),
 slB(SAND,G,TERRA,'Calendário','Debate na terça, votação na quarta','Em 12 de janeiro, leitura da proposta do Rei e discurso do candidato, com a resposta dos grupos. A primeira votação seria em 13 de janeiro, segundo a imprensa.',n_dias(),G,62,470),
 sl2(3,6,G,IV,GOLD,'A regra','Maioria absoluta: 176 votos','Pela Constituição (art. 99), o candidato precisa de 176 dos 350 votos na primeira votação. Sem isso, há nova votação 48 horas depois, e basta a maioria simples.',n_hemi(),G2,64),
 slB(IV,G,TERRA,'Apoios','O que a imprensa diz sobre os apoios','PP, Vox e UPN anunciaram voto a favor, e a soma passaria de 176 votos. O acordo sobre a composição do Governo seguia em negociação, segundo o Infobae.',n_apoio(),SAND,60,470),
 closing(1350,TERRA,IV,'#F3D79A','Fontes: Infobae e Democrata (29/12/2026); Constituição Espanhola, art. 99. Consulta em 02/01/2027.',top=.09)]

# ---------- CULTURA: Serra de Tramuntana ----------
def c_cover():
    g=R(0,0,1080,800,'none')+sun_(800,170,70)
    g+=P('M0 430C120 330 240 280 380 330C500 220 640 260 760 340C860 290 980 330 1080 400V640H0Z',G,None,0)
    g+=P('M0 520C140 430 260 400 420 450C560 360 700 400 840 470C940 430 1020 450 1080 480V700H0Z',G2)
    for i in range(6):
        y=470+i*22
        g+=P(f'M{40+i*10} {y}C300 {y-40} 560 {y-20} 820 {y-10}',st=LG,w=3,extra='opacity=".55"')
    g+=R(0,640,1080,160,IV)+waves(668,G2,3,30,5,0,1080)
    g+=pill(540,590,620,52,GOLD,G,'SERRA DE TRAMUNTANA · MAIORCA',22,G,4)
    return g
def c_ilha():
    g=R(0,0,1080,800,'none')
    g+=waves(110,G2,2,38,4,0,1080)+waves(700,G2,3,34,4,0,1080)
    g+=P('M130 320C190 210 360 180 520 200C700 210 860 150 950 260C1020 340 950 470 860 550C780 620 620 650 520 610C420 580 350 630 240 570C150 520 80 410 130 320Z',SAND,G,7)
    g+=P('M150 330L210 250L250 320L320 230L370 300L450 220L500 280L560 215',st=G,w=7)
    for x,y,s in [(210,250,1),(320,230,1.1),(450,220,1.1),(560,215,.9),(150,330,.8),(250,320,.8),(370,300,.8),(500,280,.8)]:
        g+=rr(x,y+18,s,P('M-34 30L0 -30L34 30Z',G,GOLD,4))
    g+=pill(330,420,460,50,G,GOLD,'SERRA DE TRAMUNTANA',21,IV,3)+P('M330 395V330',st=G,w=5)
    g+=tl(640,520,'MAIORCA',30,G,900,10)
    g+=rr(900,640,1,C(0,0,56,IV,G,6)+P('M0 -44L14 0L0 44L-14 0Z',TERRA,G,4)+tl(0,-62,'N',22,G,900,0))
    return g
def c_terr():
    g=R(0,0,1080,800,'none')
    for i in range(5):
        x=40+i*190; y=160+i*110
        g+=R(x,y,1080-x,800-y,G2 if i%2==0 else G,0,G,4)
        g+=R(x,y,1080-x,18,GOLD)
        for r in range(int((800-y-18)//40)):
            yy=y+18+r*40
            g+=P(f'M{x} {yy+40}H1080',st=IV,w=2,extra='opacity=".35"')
            for q in range(int((1080-x)//70)+1):
                xx=x+(35 if r%2 else 0)+q*70
                g+=P(f'M{xx} {yy}V{yy+40}',st=IV,w=2,extra='opacity=".35"')
        # oliveira
        tx_=x+95
        g+=R(tx_-6,y-64,12,64,INK,3)+E_(tx_,y-86,52,34,G2,GOLD,5)+E_(tx_+18,y-104,30,20,G,GOLD,4)
    g+=tl(760,770,'MUROS DE PEDRA SECA',24,IV,900,6)
    return g
def c_agua():
    g=R(0,0,1080,800,'none')
    g+=P('M0 330L180 60L360 330Z',G,None,0)+P('M150 330L320 110L500 330Z',G2)+C(210,150,0,G)
    g+=P('M180 330C180 380 220 420 280 440H600',st=G2,w=0)
    # canal escalonado
    g+=P('M200 230V330H360V410H560V500H700',st=TERRA,w=16)+P('M200 230V330H360V410H560V500H700',st=IV,w=6)
    # qanat tracejado
    g+=P('M90 560H610',st=G,w=6,extra='stroke-dasharray="4 18"')+tl(350,606,'QANAT · GALERIA SUBTERRÂNEA',19,G,900,3)
    # reservatório
    g+=R(700,440,200,120,G,10,GOLD,6)+R(712,470,176,78,IV,6)+waves(490,G2,2,26,4,712,888)
    g+=tl(800,590,'RESERVATÓRIO',18,G,900,3)
    # moinho
    g+=R(900,510,130,130,SAND,10,G,6)+rr(965,575,1,C(0,0,56,'none',G,7)+''.join(P(f'M0 0L{50*math.cos(a):.0f} {50*math.sin(a):.0f}',st=G,w=6)+R(-8+54*math.cos(a),-8+54*math.sin(a),16,16,TERRA,3) for a in [i*math.pi/3 for i in range(6)])+C(0,0,10,GOLD))
    g+=tl(965,680,'MOINHO DE ÁGUA',17,G,900,2)
    g+=P('M900 560H870',st=TERRA,w=12)
    # gotas
    for x,y in [(230,270),(300,360),(420,446),(610,528)]:
        g+=rr(x,y,1,P('M0 -18C14 0 14 16 0 16C-14 16 -14 0 0 -18Z',GOLD,G,3))
    g=g.replace('<g','<g',1)
    g+=P('M0 650C200 610 420 640 620 620C820 600 960 640 1080 620V800H0Z',G2)+waves(690,GOLD,2,30,4,0,1080)
    g+=pill(540,740,560,52,GOLD,G,'CANAIS, VALAS E REPRESAS',22,G,3)
    return g
CC=[
 reel(G2,GOLD,IV,title(f'Montanhas {hl("terraceadas","#F3D79A")} à mão, à beira do mar',IV,230,90,900)+body('Você conhece a Serra de Tramuntana, em Maiorca? É Patrimônio Mundial da UNESCO.',IV,640,44,900)+full(c_cover(),800,900)),
 jr(IV,TERRA,G,'Inscrita em 2011','A UNESCO inscreveu a Serra de Tramuntana em 2011 como paisagem cultural, pelos critérios (ii), (iv) e (v). A área protegida tem cerca de 30.745 hectares.',c_ilha(),by=480,ay=900),
 jr(SAND,TERRA,G,'Terraços de pedra seca','Segundo a UNESCO, um sistema de terraços sustentados por muros de pedra seca permite cultivar hortaliças, frutas e oliveiras na encosta íngreme.',c_terr(),by=480,ay=900),
 jr(G,GOLD,IV,'Uma rede para guardar água','A paisagem inclui obras hidráulicas para coletar e armazenar água: qanats, canais, valas, reservatórios e moinhos de água.',c_agua(),by=480,ay=900),
 closing(1920,IV,G,TERRA,'Fonte: UNESCO, Centro do Patrimônio Mundial, Cultural Landscape of the Serra de Tramuntana (ref. 1371). Consulta em 02/01/2027.',logo=460,serif_sz=88,top=.2)]

# ---------- IMIGRAÇÃO: Hoja 15, renovação por conta própria ----------
def i_cover():
    g=R(60,250,470,250,IV,0,G,6)+R(60,250,470,34,G)
    # toldo
    for i in range(8):
        g+=P(f'M{60+i*58.75} 170H{60+(i+1)*58.75}L{50+(i+1)*58.75} 250H{50+i*58.75}Z',TERRA if i%2==0 else IV,G,4)
    g+=R(110,320,160,180,SAND,6,G,5)+R(300,320,180,110,SAND,6,G,5)+P('M390 320V430M300 375H480',st=G,w=4)
    g+=R(140,350,100,150,G,6)+C(225,430,7,GOLD)
    g+=pill(295,214,250,34,G,GOLD,'NEGÓCIO PRÓPRIO',17,IV,3) if False else ''
    g+=R(580,200,400,250,G2,20,GOLD,6)+R(580,200,400,62,GOLD,20)+R(580,240,400,22,GOLD)
    g+=tl(780,244,'RENOVAÇÃO',26,G,900,8)+R(610,290,90,110,IV,8)+C(655,325,18,G)+P('M625 390C625 355 685 355 685 390Z',G)
    g+=P('M730 300H950M730 340H950M730 380H890',st=IV,w=8)
    # seta circular
    g+=P('M490 160C560 100 640 100 710 150',st=GOLD,w=9)+P('M690 118L716 152L676 160',st=GOLD,w=9)
    return g
def i_quando():
    g=R(170,20,740,470,IV,22,G,7)+R(170,20,740,76,TERRA,22)+R(170,70,740,26,TERRA)
    g+=tl(540,74,'CALENDÁRIO',28,IV,900,10)
    for r in range(4):
        for c_ in range(7):
            x=208+c_*98; y=126+r*84
            k=r*7+c_
            col=SAND
            if 5<=k<=13: col=GOLD
            if k==14: col=TERRA
            if 15<=k<=27: col='#F3D79A'
            g+=R(x,y,80,64,col,10,G,3)
    g+=R(208+0*98,126+2*84,80,64,TERRA,10,G,3)+tl(248,126+2*84+32,'VENCE',19,IV,900,1)+tl(248,126+2*84+52,'A AUTORIZ.',11,IV,900,1)
    g+=pill(330,466,380,46,GOLD,G,'2 MESES ANTES',20,G,3)+pill(760,466,400,46,G,GOLD,'OU ATÉ 3 MESES DEPOIS',20,IV,3)
    return g
def i_como():
    g=R(110,60,860,420,IV,24,G,7)+R(110,60,860,58,G,24)+R(110,96,860,22,G)
    g+=C(150,89,9,TERRA)+C(180,89,9,GOLD)+C(210,89,9,IV)
    g+=R(250,74,620,30,G2,15)+tl(560,96,'SEDE ELETRÔNICA MERCURIO',20,IV,900,3)
    # formulário
    g+=R(160,150,340,290,SAND,12,G,5)+tl(330,196,'FORMULÁRIO EX-07',24,G,900,3)
    g+=P('M190 236H470M190 270H470M190 304H430',st=G,w=5)
    g+=P('M200 400C230 360 250 420 280 380S330 400 350 382',st=TERRA,w=6)+tl(420,420,'ASSINATURA',13,G,900,2)
    # taxas
    for i,(t,c) in enumerate([('052',TERRA),('062',G2)]):
        y=160+i*140
        g+=R(560,y,300,110,c,16,GOLD,5)+C(596,y+55,14,IV)+tl(705,y+50,'MODELO 790',22,IV,900,3)+tl(705,y+84,f'CÓDIGO {t}',26,GOLD,900,3)
    g+=tl(710,458,'PAGAR EM ATÉ 10 DIAS ÚTEIS',15,G,900,2)
    return g_(38,0,.93,g)
def i_req():
    g=''
    items=[('ATIVIDADE','CONTINUA',TERRA),('TRIBUTOS','EM DIA',G),('SEGURIDAD','SOCIAL EM DIA',G2)]
    for i,(a,b,c) in enumerate(items):
        x=50+i*335
        g+=R(x,70,300,340,IV,22,G,6)+R(x,70,300,90,c,22)+R(x,130,300,30,c)
        g+=check(x+150,115,30,IV,c)
        if i==0: g+=rr(x+150,250,1,R(-46,-30,92,62,G,8,GOLD,5)+P('M-18 -30V-44H18V-30',st=G,w=7)+R(-46,-4,92,8,GOLD))
        if i==1: g+=rr(x+150,250,1,P('M-40 -44H26L42 -28V44H-40Z',G,GOLD,5)+P('M-24 -16H24M-24 2H24M-24 20H8',st=IV,w=6))
        if i==2: g+=rr(x+150,250,1,P('M0 -48L46 -28V10C46 34 20 50 0 58C-20 50 -46 34 -46 10V-28Z',G2,GOLD,6)+P('M-18 6L-4 20L22 -12',st=IV,w=8))
        g+=tl(x+150,340,a,24,G,900,4)+tl(x+150,372,b,19,TERRA,900,3)
    g+=pill(540,448,760,40,G,GOLD,'O CASO PRINCIPAL PREVISTO NA FICHA',17,IV,3)
    return g
def i_docs():
    g=''
    cards=[('PASSAPORTE','COMPLETO E EM VIGOR'),('TRADUÇÃO','TRADUTOR JURADO'),('APOSTILA','OU LEGALIZAÇÃO')]
    for i,(h,s2) in enumerate(cards):
        x=50+i*335
        g+=R(x,60,300,330,SAND if i!=1 else IV,22,G,6)+R(x,60,300,60,G if i!=2 else TERRA,22)+R(x,96,300,24,G if i!=2 else TERRA)
        g+=tl(x+150,102,h,22,GOLD if i!=2 else IV,900,5)
        if i==0: g+=rr(x+150,230,1,R(-56,-72,112,144,G,10,GOLD,5)+C(0,-8,34,'none',GOLD,4)+P('M-34 -8H34M0 -42V26',st=GOLD,w=3)+tl(0,50,'PASSAPORTE',13,GOLD,900,2))
        if i==1: g+=rr(x+150,230,1,P('M-54 -60H26L54 -32V60H-54Z',IV,G,5)+P('M-36 -20H30M-36 6H30M-36 32H6',st=G,w=5)+rr(34,40,1,C(0,0,30,TERRA,G,4)+P('M-12 0L-3 10L14 -10',st=IV,w=6)))
        if i==2: g+=rr(x+150,230,1,C(0,0,62,IV,G,6)+C(0,0,46,'none',TERRA,4)+star(0,0,26,TERRA)+P('M-62 0H62',st=G,w=0))
        g+=tl(x+150,340,s2,17,G,900,3)
    g+=pill(540,436,760,40,G,GOLD,'MENORES A CARGO: INFORME DE ESCOLARIZAÇÃO',16,IV,2)
    return g
def i_fim():
    g=R(60,50,460,350,G2,24,GOLD,7)+serif(290,220,'4',200,GOLD)+tl(290,290,'ANOS DE VALIDADE',26,IV,900,5)+tl(290,334,'SALVO LONGA DURAÇÃO',17,LG,900,3)
    g+=R(570,50,450,160,IV,24,GOLD,7)+rr(650,130,1,P('M-28 -50H28M-28 50H28M-22 -50C-22 0 22 0 22 50M22 -50C22 0 -22 0 -22 50',st=G,w=7)+P('M-12 40H12',st=TERRA,w=8))
    g+=tl(810,120,'3 MESES',48,G,900,2)+tl(810,160,'PARA RESOLVER',20,TERRA,900,3)+tl(810,186,'SEGUNDO A FICHA',13,G,900,3)
    g+=R(570,240,450,160,TERRA,24,GOLD,7)+rr(650,320,1,R(-50,-32,100,64,IV,8,G,4)+C(-22,-6,13,G)+P('M-40 26C-40 8 -4 8 -4 26Z',G)+P('M10 -14H40M10 2H40M10 18H30',st=G,w=5))
    g+=tl(850,296,'TIE EM',22,IV,900,5)+tl(850,342,'ATÉ 1 MÊS',36,IV,900,2)+tl(850,378,'APÓS A NOTIFICAÇÃO',14,LG,900,3)
    return g
IM=[
 page(1350,G2,f"""{bracket(GOLD)}{kick('Imigração · Hoja 15',GOLD)}
 {title(f'Renovar a residência e o trabalho {hl("por conta própria","#F3D79A")}',IV,165,64,920)}
 {body('O que diz a Hoja 15 do Ministério de Inclusão: quando pedir, o que comprovar e quanto dura.',IV,500,34,900)}
 <div class=abs style="left:0;top:650px;width:1080px;height:700px;background:{SAND};clip-path:polygon(0 0,100% 7%,100% 100%,0 100%)"></div>{svg('0 0 1080 540',i_cover(),1080,540,'left:0;top:682px')}{foot(G)}{swipe(G,1262)}"""),
 sl2(1,7,IV,G,TERRA,'Quando pedir','Dois meses antes ou três depois','Nos dois meses antes do vencimento, ou nos três meses seguintes, sem prejuízo de eventual procedimento sancionador. Pedido no prazo prorroga a validade anterior até a resolução.',i_quando(),SAND,62),
 slB(SAND,G,TERRA,'Como pedir','Pedido telemático','O pedido é feito pelo trabalhador ou por representante, na sede eletrônica Mercurio, com o formulário EX-07. As taxas (modelo 790, códigos 052 e 062) são pagas em até dez dias úteis.',i_como(),G,66,470),
 sl2(3,7,G,IV,GOLD,'Requisito principal','Continuar a atividade, com tudo em dia','O caso principal: continuar a atividade que originou a autorização, com tributos e Seguridad Social em dia. A ficha prevê outros casos, como prestação por cessação de atividade ou por desemprego.',i_req(),G2,60),
 slB(TERRA,IV,LG,'Documentos','Documentos e condições','Passaporte completo e em vigor; ausência de antecedentes penais relevantes e de ameaça à ordem pública; escolarização dos menores, se houver. Documentos estrangeiros pedem tradutor jurado e legalização ou apostila.',i_docs(),G,64,470),
 sl2(5,7,IV,G,TERRA,'Duração e prazo','Quatro anos de validade','A renovação vale quatro anos, salvo se couber a autorização de longa duração. A ficha oficial prevê três meses para resolver. Após a notificação, a TIE deve ser pedida em até um mês.',i_fim(),SAND,64),
 closing(1350,G,IV,GOLD,'Fonte: Ministerio de Inclusión, Hoja 15 (atualizada em maio de 2025). Consulta em 02/01/2027.',top=.09)]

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
