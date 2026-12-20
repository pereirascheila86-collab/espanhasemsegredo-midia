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


# ===== 18/12 =====

def predio(x,y,s,c,flag=True):
    g=R(-110,-260,220,260,c,8,G,8)+''.join(R(-80+(k%3)*58,-230+(k//3)*66,36,40,IV,6,G,5) for k in range(9))+R(-30,-70,60,70,G,30)+R(-130,0,260,20,GOLD,6,G,6)
    if flag: g+=P('M0 -260V-330',st=G,w=7)+P('M0 -330L62 -312L0 -292Z',TERRA,G,5)
    return rr(x,y,s,g)
# ===== 19/12 =====
def sl2(i,n,bg,fg,acc,k,tt,txt,art,band,tsz=66,h=580):
    dots=''.join(R(80+j*58,1196,46 if j==i else 30,10,acc if j==i else fg,5) for j in range(n))
    return page(1350,bg,f"""{bracket(acc)}{kick(k,acc)}
    <div class=abs style="left:0;top:160px;width:1080px;height:610px;background:{band};clip-path:polygon(0 0,100% 9%,100% 100%,0 91%)"></div>{full(art,580,148)}
    {title(tt,fg,812,tsz,920)}{rule(tsz>60 and 990 or 960,acc)}{body(txt,fg,1020,35,920)}{foot(fg)}""")

def folder(x,y,s,c,rot=0,lab=''):
    return rr(x,y,s,P('M-90 -60H-30L-10 -80H90V70H-90Z',c,G,7)+R(-90,-44,180,114,IV,8,G,7)+P('M-60 -10H60M-60 16H60M-60 42H20',st=G,w=7,extra='opacity=".4"')+(tx(0,-18,lab,22,G,900,2) if lab else ''),rot)
def stampc(x,y,s,t,c,rot=-12):
    return rr(x,y,s,C(0,0,120,'none',c,9)+C(0,0,102,'none',c,3)+tx(0,10,t,26,c,900,1),rot)
def hourglass(x,y,s,c,rot=0):
    return rr(x,y,s,P('M-70 -110H70M-70 110H70',st=G,w=14)+P('M-56 -110C-56 -20 -8 -10 -8 0C-8 10 -56 20 -56 110H56C56 20 8 10 8 0C8 -10 56 -20 56 -110Z',IV,G,8)+P('M-40 90C-30 60 30 60 40 90Z',c)+P('M0 -6V60',st=c,w=6),rot)
def balance(x,y,s,c,rot=0):
    return rr(x,y,s,P('M0 -130V110M-60 120H60',st=IV,w=14)+P('M-150 -70H150',st=IV,w=14)+P('M-150 -70L-190 20M-150 -70L-110 20M150 -70L110 20M150 -70L190 20',st=IV,w=6)+P('M-190 20Q-150 76 -110 20Z',c,IV,6)+P('M110 20Q150 76 190 20Z',c,IV,6)+C(0,-134,16,GOLD,IV,5),rot)
def calendar(x,y,s,c,label,rot=0):
    return rr(x,y,s,R(-110,-100,220,200,IV,18,G,8)+R(-110,-100,220,56,c,18)+P('M-60 -120V-84M60 -120V-84',st=G,w=12)+tx(0,40,label,84,G,900,0))
def arrowr(x,y,c,w=140):
    return P(f'M{x} {y}H{x+w}M{x+w-26} {y-24}L{x+w} {y}L{x+w-26} {y+24}',st=c,w=11)


def TL(x,y,t,fs,c,w=800,ls=1): return T(x,y,t,fs,c,'Inter',w,ls,'start')

# ===== 20/12 =====
# ---------- NOTÍCIA: chegadas irregulares até 15/12 ----------
def iberia2(c,st):
    return P('M150 60L330 40L520 64L700 40L840 70L930 130L880 200L900 270L840 330L760 380L680 470L560 520L420 480L320 440L230 400L170 330L130 250L110 180Z',c,st,7)
def isl(x,y,rx,ry,c=SAND,rot=0): return E_(x,y,rx,ry,c,GOLD,5,rot)
def boat(x,y,s,c=IV,sail=GOLD):
    return rr(x,y,s,P('M-80 0H80L56 34H-56Z',c,G,6)+P('M0 -90V-4',st=G,w=7)+P('M6 -86L58 -14H6Z',sail,G,5)+P('M-6 -60L-46 -14H-6Z',IV,G,5))
def n_cover():
    g=R(0,0,1080,520,G2)+star(990,70,20,GOLD)+star(90,60,13,GOLD)
    g+=rr(150,20,.84,iberia2(IV,G))
    g+=''.join(C(x,y,9,GOLD) for x,y in [(520,420),(470,400),(380,380)])
    g+=''.join(isl(x,y,rx,ry,SAND,r) for x,y,rx,ry,r in [(985,230,26,12,-30),(1020,200,16,10,0),(965,262,12,9,0)])
    g+=R(36,340,360,150,G,16,GOLD,4)+''.join(isl(x,y,rx,ry) for x,y,rx,ry,r in [(70,440,12,9,0),(110,410,14,10,0),(150,440,10,8,0),(205,420,20,13,0),(270,445,18,12,0),(330,425,22,11,0),(372,398,13,9,0)])
    g+=TL(54,372,'CANÁRIAS',22,GOLD,900,4)
    g+=waves(470,SAND,2,28,5,420,1080)
    g+=boat(700,455,1.0)
    g+=serif(540,500,'',10,IV)
    return g
def n_total():
    g=R(0,0,1080,580,SAND)
    base=500; h1=35939/53115*330; h2=330
    g+=P('M150 500H930',st=G,w=6)
    g+=R(230,base-h1,200,h1,G2,12,G,6)+R(600,base-h2,200,h2,TERRA,12,G,6)
    g+=tx(330,base-h1-22,'35.939',46,G,900,1)+tx(700,base-h2-22,'53.115',58,TERRA,900,1)
    g+=tx(330,base+48,'2025',34,G,900,3)+tx(700,base+48,'2026',34,G,900,3)
    g+=rr(940,110,1,C(0,0,92,GOLD,G,7)+tx(0,4,'+47,8%',36,G,900,0)+tx(0,40,'ao ano',22,G,800,1))
    return g
def n_can():
    g=R(0,0,1080,580,G)+waves(40,G2,2,40,8,0,1080)+waves(480,G2,3,32,8,0,1080)
    for x,y,rx,ry,r in [(130,380,40,26,0),(190,250,36,28,0),(300,350,34,26,0),(430,300,70,48,-10),(590,360,62,46,0),(760,290,70,26,-20),(900,200,60,24,-15)]:
        g+=isl(x,y,rx,ry,SAND,r)
    g+=boat(540,500,1.0,IV,TERRA)
    g+=serif(300,150,'31.668',108,GOLD)
    g+=rr(760,110,1,C(0,0,82,TERRA,IV,6)+tx(0,2,'+80,4%',34,IV,900,0)+tx(0,36,'ao ano',21,IV,800,1))
    g+=TL(130,208,'pessoas nas Canárias',28,SAND,800,1)
    return g
def n_mes():
    g=R(0,0,1080,580,IV)+P('M120 500H960',st=G,w=6)
    vals=[('OUT',6246,G2),('NOV',15754,TERRA),('1–15 DEZ',2587,GOLD)]
    for k,(l,v,c) in enumerate(vals):
        x=190+k*270; h=v/15754*340
        g+=R(x,500-h,190,h,c,12,G,6)+tx(x+95,500-h-20,f'{v:,}'.replace(',','.'),46,G,900,1)+tx(x+95,546,l,30,G,900,2)
    g+=star(1000,90,16,GOLD)
    return g
def n_rotas():
    g=R(0,0,1080,580,G2)
    rows=[('Península (mar)',8646,GOLD),('Baleares',7975,SAND),('Ceuta (terra)',4078,TERRA),('Melilla (terra)',722,IV)]
    for k,(l,v,c) in enumerate(rows):
        y=50+k*128; w=v/8646*520
        g+=TL(70,y+34,l,32,IV,900,1)+R(70,y+52,max(w,30),50,c,10,G,5)+TL(70+max(w,30)+22,y+92,f'{v:,}'.replace(',','.'),42,IV,900,0)
    return g
def n_mt():
    g=R(0,0,1080,580,SAND)+waves(70,G2,1,0,6,0,1080)
    tot=53115; mar=48315; w=900
    g+=R(90,230,w*mar/tot,150,G,16,GOLD,6)+R(90+w*mar/tot,230,w*(tot-mar)/tot,150,TERRA,16,G,6)
    g+=serif(90+w*mar/tot/2,330,'48.315',70,IV)+tx(90+w*mar/tot/2,420,'POR MAR · +50%',30,G,900,2)
    g+=tx(90+w*mar/tot+w*(tot-mar)/tot/2-20,430,'TERRA',26,TERRA,900,2)+tx(90+w*mar/tot+w*(tot-mar)/tot/2-20,468,'4.800',34,TERRA,900,0)
    g+=boat(260,160,.8,IV,GOLD)+waves(180,G2,1,0,5,120,420)
    return g
NT=[
 page(1350,G,f"""{bracket(GOLD)}{kick('Notícia · Imigração',GOLD)}
 {title(f'Chegadas irregulares à Espanha: {hl("o que mostram os dados",GOLD)} até 15/12',IV,165,80,920)}
 {body('Números do Ministério do Interior divulgados pela imprensa.',IV,560,34,900)}
 <div class=abs style="left:0;top:660px;width:1080px;height:520px;background:{G2};clip-path:polygon(0 8%,100% 0,100% 92%,0 100%)"></div>{full(n_cover(),520,660)}{foot(GOLD)}{swipe(GOLD,1262)}"""),
 sl2(1,7,SAND,G,TERRA,'O total','53.115 chegadas','Até 15/12/2026, o Ministério do Interior contabiliza 53.115 chegadas irregulares, 47,8% a mais que as 35.939 do mesmo período de 2025.',n_total(),IV,64),
 sl2(2,7,G,IV,GOLD,'Canárias','Canárias: 31.668','A rota atlântica soma 31.668 pessoas em 345 embarcações, 80,4% a mais que em 2025, segundo a Europa Press.',n_can(),G2,64),
 sl2(3,7,IV,G,TERRA,'Mês a mês','Ritmo nas Canárias','Foram 6.246 chegadas em outubro, 15.754 em novembro e 2.587 de 1º a 15 de dezembro, conforme os dados divulgados.',n_mes(),SAND,64),
 sl2(4,7,G2,IV,GOLD,'Outras rotas','Outras rotas','Península, por mar: 8.646. Baleares: 7.975 (+9,3%). Por terra, Ceuta registra 4.078 pessoas e Melilla, 722.',n_rotas(),G,60),
 sl2(5,7,SAND,G,TERRA,'Mar e terra','Por mar e por terra','Por mar chegaram 48.315 pessoas (+50%). Segundo a Europa Press, a entrada em massa em Ceuta, em 30 e 31 de julho, fica fora desses totais.',n_mt(),IV,64),
 closing(1350,TERRA,IV,'#F3D79A','Fontes: Ministerio del Interior (dados citados pela Europa Press, 16/12/2026,<br>e pela EFE, 18/12/2026). Consulta em 20/12/2026.',top=.09)]

# ---------- IMIGRAÇÃO: Hoja 6, residência não lucrativa ----------
def casa(x,y,s):
    return rr(x,y,s,R(-130,-100,260,160,IV,8,G,8)+P('M-160 -96L0 -200L160 -96Z',TERRA,G,8)+R(-28,-30,56,90,G,28)+R(-104,-70,50,50,GOLD,6,G,6)+R(54,-70,50,50,GOLD,6,G,6)+P('M-130 -10H-170M-150 -10V60',st=G,w=7)+R(-200,60,420,16,G,6))
def palma(x,y,s,rot=0):
    f=''.join(P(f'M0 -150Q{60*d} {-200+abs(d)*20} {110*d} {-130+abs(d)*50}',st=GOLD,w=14) for d in (-1,-.5,.5,1))+P('M0 -150Q0 -210 0 -190',st=GOLD,w=14)
    return rr(x,y,s,P('M0 0C-10 -60 10 -100 0 -150',st=SAND,w=18)+f+C(-12,-146,9,TERRA)+C(10,-140,9,TERRA),rot)
def i6_cover():
    g=R(0,0,1080,560,G2)+sun_(880,140,52)+star(120,90,16,GOLD)+star(520,60,12,GOLD)
    g+=P('M0 420Q300 350 600 410T1080 390V560H0Z',G)+waves(500,SAND,2,28,6,0,1080)
    g+=casa(420,360,1.0)+palma(780,430,1.0,-4)+palma(160,440,.75,6)
    g+=rr(190,200,.85,C(0,0,120,'none',IV,9)+C(0,0,102,'none',IV,3)+tx(0,-4,'SEM',40,IV,900,4)+tx(0,40,'TRABALHAR',22,IV,900,1),-12)
    return g
def briefcase(x,y,s,c):
    return rr(x,y,s,R(-90,-50,180,130,c,16,G,8)+P('M-36 -50V-72Q-36 -86 -22 -86H22Q36 -86 36 -72V-50',st=G,w=9)+P('M-90 10H90',st=G,w=7)+R(-14,0,28,22,GOLD,4,G,5))
def eu_ring(x,y,s,c):
    return rr(x,y,s,C(0,0,100,'none',c,0)+''.join(star(100*math.cos(i*math.pi/6),100*math.sin(i*math.pi/6),16,c) for i in range(12)))
def ban(x,y,r,c=TERRA,w=18): return C(x,y,r,'none',c,w)+P(f'M{x-r*.7} {y-r*.7}L{x+r*.7} {y+r*.7}',st=c,w=w)
def i6_para():
    g=R(0,0,1080,580,IV)+briefcase(300,290,1.9,G2)+ban(300,290,170)+tx(300,540,'SEM ATIVIDADE LABORAL',26,G,900,2)
    g+=C(790,290,150,G,GOLD,6)+eu_ring(790,290,1.0,GOLD)+ban(790,290,170,TERRA,18)+tx(790,540,'NÃO VALE PARA UE, EEE E SUÍÇA',24,G,900,1)
    return g
def person2(x,y,c,s=1): return person(x,y,c,s)
def i6_meios():
    g=R(0,0,1080,580,SAND)
    g+=stack(220,430,5,70)+tx(220,500,'400% IPREM',34,G,900,2)+tx(220,538,'por mês · titular',24,G,800,1)
    g+=stack(560,430,2,50)+person(560,300,TERRA,1.3)+tx(560,500,'100% IPREM',34,G,900,2)+tx(560,538,'por familiar',24,G,800,1)
    g+=rr(870,270,1.35,P('M0 -120L90 -86V10C90 60 50 96 0 120C-50 96 -90 60 -90 10V-86Z',G2,G,8)+P('M-8 -46V60M-42 8H28',st=IV,w=18))+tx(870,500,'SEGURO DE SAÚDE',30,G,900,2)+tx(870,538,'entidade autorizada',24,G,800,1)
    return g
def i6_docs():
    g=R(0,0,1080,580,G)
    rows=['Formulário EX-01','Passaporte (1 ano de validade)','Antecedentes criminais','Comprovante de meios','Seguro e certificado médico','Tradução e apostila']
    for k,l in enumerate(rows):
        y=70+k*80
        g+=R(60,y-34,640,66,G2,14,GOLD,3)+check(100,y-1,22,TERRA,IV)+TL(146,y+10,l,32,IV,800,0)
    g+=rr(910,250,1.5,R(-90,-125,180,250,TERRA,14,GOLD,8)+C(0,-20,44,'none',GOLD,6)+P('M-44 -20H44M0 -64C-24 -40 -24 0 0 24C24 0 24 -40 0 -64',st=GOLD,w=5)+tx(0,82,'PASSAPORTE',19,GOLD,900,1),6)
    return g
def consulado(x,y,s,c):
    return rr(x,y,s,P('M0 -130L120 -66H-120Z',c,G,7)+''.join(R(-100+k*68,-56,36,120,c,4,G,5) for k in range(4))+R(-132,70,264,20,c,6,G,6)+R(-150,94,300,16,c,6,G,6))
def i6_onde():
    g=R(0,0,1080,580,TERRA)
    g+=consulado(300,330,1.5,IV)
    g+=rr(760,290,1.6,R(-100,-100,200,170,IV,18,G,8)+R(-100,-100,200,50,GOLD,18)+tx(0,-64,'TAXA',32,G,900,5)+tx(0,16,'10',74,TERRA,900,0)+tx(0,52,'dias úteis',26,G,900,1))
    g+=tx(300,540,'PEDIDO PESSOAL, NO CONSULADO',23,IV,900,1)+tx(760,490,'para pagar após o pedido',24,IV,800,1)
    return g
def i6_prazo():
    g=R(0,0,1080,580,IV)+P('M110 290H970',st=G,w=10)
    nodes=[('DECISÃO','1 mês',TERRA),('VISTO','1 mês p/ retirar',G2),('ENTRADA','até 3 meses',GOLD),('VALIDADE','1 ano',G)]
    for k,(a,b,c) in enumerate(nodes):
        x=190+k*233
        g+=C(x,290,64,c,G,7)+tx(x,304,str(k+1),56,IV if c!=GOLD else G,900,0)+tx(x,200,a,30,G,900,3)+tx(x,400,b,30,G,900,0)
    g+=R(250,470,580,70,G,35,GOLD,5)+tx(540,516,'TIE: pedida em até 1 mês após a entrada',27,IV,900,0)
    return g
IM=[
 page(1350,TERRA,f"""{bracket(SAND)}{kick('Imigração · Hoja 6',SAND)}
 {title(f'Quer morar na Espanha sem trabalhar? {hl("Veja a residência não lucrativa",SAND)}',IV,165,76,920)}
 {body('O que diz a ficha oficial do Ministério de Inclusão.',IV,590,34,900)}
 <div class=abs style="left:0;top:700px;width:1080px;height:560px;background:{G2};clip-path:polygon(0 8%,100% 0,100% 92%,0 100%)"></div>{full(i6_cover(),560,700)}{foot(IV)}{swipe(IV,1262)}"""),
 sl2(1,7,IV,G,TERRA,'Residência não lucrativa','Para quem é','Autorização para viver na Espanha sem exercer atividade laboral. Não vale para cidadãos da UE, do EEE ou da Suíça. A autorização não permite trabalhar.',i6_para(),SAND,64),
 sl2(2,7,SAND,G,TERRA,'Residência não lucrativa','Meios e seguro','A ficha exige meios de 400% do IPREM mensal para o titular e 100% por familiar, seguro de saúde de entidade autorizada na Espanha e ausência de antecedentes penais.',i6_meios(),IV,64),
 sl2(3,7,G,IV,GOLD,'Residência não lucrativa','Documentos','Formulário EX-01, passaporte com validade mínima de um ano, antecedentes criminais, comprovante de meios, seguro, certificado médico, tradução juramentada e apostila ou legalização.',i6_docs(),G2,64),
 sl2(4,7,TERRA,IV,SAND,'Residência não lucrativa','Onde pedir','Pessoalmente, no consulado da Espanha da área de residência ou em prestador externo designado. A taxa deve ser paga em até dez dias úteis.',i6_onde(),G,64),
 sl2(5,7,IV,G,TERRA,'Residência não lucrativa','Prazos e validade','A ficha prevê decisão em até um mês. Concedida: um mês para retirar o visto, entrada em até três meses, validade de um ano e TIE pedida em até um mês.',i6_prazo(),SAND,64),
 closing(1350,G,IV,GOLD,'Fonte: Ministerio de Inclusión, Hoja 6 (atualizada em maio de 2025).<br>Consulta em 20/12/2026.',top=.09)]

# ---------- REEL: Menorca Talayótica ----------
def pedras(x0,y0,x1,y1,rows,c=G,w=4,op=.35):
    g=''
    for r in range(rows):
        y=y0+(y1-y0)*r/rows
        g+=P(f'M{x0+(x1-x0)*0:.0f} {y:.0f}H{x1:.0f}',st=c,w=w,extra=f'opacity="{op}"')
    return g
def talayot(x,y,s,c=SAND):
    g=P('M-170 0L-120 -170Q0 -200 120 -170L170 0Z',c,G,8)
    for k in range(1,5):
        yy=-k*40; hw=170-(k*12)-(k*k*1.5)
        g+=P(f'M{-hw+10:.0f} {yy}H{hw-10:.0f}',st=G,w=5,extra='opacity=".4"')
    for k in range(6):
        g+=P(f'M{-120+k*48} 0V-40M{-100+k*48} -40V-80M{-70+k*40} -80V-120',st=G,w=4,extra='opacity=".35"')
    g+=P('M-30 0V-46Q0 -66 30 -46V0Z',G)
    return rr(x,y,s,g)
def m1():
    g=R(0,0,1080,800,G2)+sun_(840,200,70)+star(150,110,18,GOLD)+star(420,70,12,GOLD)+star(980,420,12,GOLD)
    g+=P('M0 560Q270 500 540 540T1080 520V800H0Z',G)+R(0,640,1080,160,SAND)
    g+=talayot(360,600,2.0)+talayot(800,620,1.2,IV)
    g+=P('M0 690Q135 650 270 690T540 690T810 690T1080 690',st=G,w=7)
    return g
def taula(x,y,s):
    return rr(x,y,s,R(-34,-160,68,320,SAND,6,G,8)+R(-150,-240,300,100,SAND,10,G,8)+P('M-120 -190H120',st=G,w=5,extra='opacity=".35"')+R(-34,-60,68,0,G))
def naveta(x,y,s):
    return rr(x,y,s,P('M-190 60C-190 -90 190 -90 190 60Z',SAND,G,8)+P('M-150 20H150M-120 -20H120',st=G,w=5,extra='opacity=".35"')+P('M-24 60V10Q0 -6 24 10V60Z',G))
def m2():
    g=R(0,0,1080,800,TERRA)+star(980,80,22,SAND)+star(100,150,14,SAND)
    g+=R(0,600,1080,200,G)+P('M0 600H1080',st=G2,w=8)
    g+=''.join(C(540+260*math.cos(a),500+150*math.sin(a),24,SAND,G,5) for a in [math.pi*(0.15+k*0.1) for k in range(8)])
    g+=taula(540,500,1.15)+naveta(180,560,.9)+tx(540,775,'TAULA',34,SAND,900,6)+tx(180,775,'NAVETA',34,SAND,900,6)
    g+=rr(900,520,1.2,P('M-60 40H60V0L40 -60H-40L-60 0Z',IV,G,6)+tx(0,16,'CASA',22,G,900,1)+tx(0,40,'CIRCULAR',16,G,900,1)) if False else ''
    return g
def m3():
    g=R(0,0,1080,800,G)+star(960,100,18,GOLD)
    g+=R(130,380,820,40,G2,20,GOLD,5)+R(130,380,560,40,TERRA,20,GOLD,5)+R(690,380,260,40,SAND,20,GOLD,5)
    g+=C(150,400,40,GOLD,IV,6)+C(940,400,40,IV,GOLD,6)
    g+=serif(150,230,'c. 1600',58,GOLD)+tx(150,282,'a.C.',34,IV,900,3)
    g+=serif(930,230,'123',74,IV)+tx(930,282,'a.C.',34,IV,900,3)
    g+=tx(410,490,'IDADE DO BRONZE E DO FERRO',28,IV,900,3)+tx(820,490,'ROMA',28,G2,900,4) if False else ''
    g+=TL(140,520,'ESTRUTURAS DE PEDRA SECA',28,IV,900,3)+TL(140,568,'Da Idade do Bronze à ocupação romana',30,SAND,700,0)
    g+=talayot(240,350,.45)+talayot(520,350,.45,IV)
    g+=rr(820,350,.5,P('M-110 0V-80Q0 -150 110 -80V0Z',SAND,G,8)+P('M-70 0V-60Q0 -110 70 -60V0Z',G)+R(-130,0,260,16,SAND,4,G,6))
    return g
def m4():
    g=R(0,0,1080,800,SAND)+waves(90,G2,3,30,6,0,1080)+waves(660,G2,3,30,6,0,1080)
    g+=P('M110 400C150 330 280 340 380 320C500 295 620 250 740 270C850 285 940 310 960 360C950 420 860 450 760 440C640 450 520 490 390 480C270 490 150 480 110 400Z',IV,G,9)
    for k,(x,y) in enumerate([(190,400),(290,385),(380,380),(470,370),(560,350),(650,330),(740,330),(830,350),(900,370)]):
        g+=C(x,y,20,TERRA,G,5)+TL(x-6,y+8,'',1,G)
    g+=rr(540,560,1,C(0,0,0,G))+R(260,530,560,90,G,45,GOLD,6)+tx(540,590,'9 COMPONENTES',40,GOLD,900,5)
    g+=rr(900,180,1,C(0,0,100,TERRA,G,8)+serif(0,10,'50ª',66,IV)+tx(0,48,'da Espanha',20,IV,800,1))
    return g
def jr2(bg,acc,fg,tt,txt,art,by=470,ay=860):
    return reel(bg,acc,fg,title(tt,fg,240,82,900)+body(txt,fg,by,46)+full(art,800,ay))
CC=[
 jr2(G,GOLD,IV,f'{hl("Menorca",GOLD)} Talayótica, Patrimônio Mundial','Sítios pré-históricos da ilha de Menorca, nas Baleares, inscritos na lista da UNESCO.',m1(),640,880),
 jr2(IV,TERRA,G,f'Nove {hl("componentes",TERRA)}','Talayots, recintos de taula, navetas de enterramento e casas circulares monumentais, segundo o Ministério da Cultura.',m2(),560),
 jr2(TERRA,SAND,IV,f'Da Idade do Bronze à {hl("ocupação romana",SAND)}','A UNESCO situa as estruturas entre cerca de 1600 a.C. e 123 a.C.',m3(),560),
 jr2(SAND,TERRA,G,f'A {hl("50ª inscrição",TERRA)} da Espanha','Decidida em 2023 pelo Comitê do Patrimônio Mundial, reunido em Riad, na Arábia Saudita.',m4(),520),
 closing(1920,G,IV,GOLD,'Fontes: Ministerio de Cultura (Moncloa, 18/9/2023) e UNESCO;<br>Centro do Patrimônio Mundial. Consulta em 20/12/2026.',logo=460,serif_sz=88,top=.17)]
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
