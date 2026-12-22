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



# ===== 21/12 =====
def slB(bg,fg,acc,k,tt,txt,art,band,tsz=70,ah=470):
    top=1210-ah
    return page(1350,bg,f"""{bracket(acc)}{kick(k,acc)}
    {title(tt,fg,165,tsz,920)}{body(txt,fg,150+tsz*2+72,38,920)}
    <div class=abs style="left:0;top:{top-20}px;width:1080px;height:{ah+40}px;background:{band};clip-path:polygon(0 8%,100% 0,100% 92%,0 100%)"></div>{full(art,ah,top)}{foot(fg)}""")


def estrelas(cx,cy,Rr,r,c):
    return ''.join(star(cx+Rr*math.cos(i*math.pi/6-math.pi/2),cy+Rr*math.sin(i*math.pi/6-math.pi/2),r,c) for i in range(12))
def chip(x,y,t,fs,bg,fg,st=GOLD,pad=26,cw=0.62):
    w=int(len(t)*fs*cw+pad*2)
    return R(x-w/2,y-fs,w,fs*2,bg,fs,st,4)+T(x,y+fs*.36,t,fs,fg,'Inter',800,1),w

# ===================== NOTÍCIA: arraigo 512.745 =====================
def n_cover():
    g=R(0,0,1080,520,G2)+star(110,60,14,GOLD)+star(960,70,16,GOLD)+star(520,40,10,GOLD)
    g+=R(0,250,1080,270,G)+P('M0 250H1080',st=GOLD,w=6)
    for x,y in [(140,430),(260,472),(395,495),(540,505),(685,495),(820,472),(940,430)]:
        g+=P(f'M540 252C540 340 {x} {y-100} {x} {y}',st=TERRA,w=13)+C(x,y,19,GOLD,IV,5)
    g+=R(518,170,44,84,TERRA,8,IV,5)
    for cx,cy,r,c in [(540,100,92,SAND),(445,140,66,IV),(635,140,66,IV),(540,165,58,SAND),(470,60,46,GOLD),(615,62,40,GOLD)]:
        g+=C(cx,cy,r,c,G,5)
    g+=''.join(C(x,y,9,TERRA) for x,y in [(500,100),(580,118),(540,60),(470,150),(610,160)])
    return g
def n_2():
    g=R(190,60,700,360,IV,26,GOLD,8)+R(190,60,700,74,TERRA,26)+R(190,100,700,34,TERRA)
    g+=tx(540,112,'EM VIGOR · 30/09/2026',28,IV,900,4)
    g+=serif(540,280,'512.745',160,G)
    g+=tx(540,350,'PESSOAS ESTRANGEIRAS',26,G,900,3)+tx(540,386,'COM AUTORIZAÇÃO POR ARRAIGO',26,TERRA,900,3)
    g+=rr(120,470,1,R(-90,-60,180,120,GOLD,14,IV,6)+tx(0,-14,'PUBLICADO',22,G,900,2)+serif(0,38,'21/12',48,G),-8)
    g+=star(960,110,18,GOLD)+star(110,120,12,GOLD)+star(985,500,12,GOLD)
    return g
def n_3():
    g=R(0,0,1080,560,G2)
    g+=R(500,20,80,26,TERRA,8)+P('M540 40V120',st=TERRA,w=34)
    row1=['SEGUNDA OPORTUNIDADE','LABORAL','SOCIOLABORAL','SOCIAL']; row2=['FORMATIVO','SOCIOFORMATIVO','FAMILIAR']
    pos=[]
    for items,y in ((row1,300),(row2,470)):
        ws=[int(len(t)*22*.66+52) for t in items]; gap=22; tot=sum(ws)+gap*(len(items)-1); x=540-tot/2
        for t,w in zip(items,ws):
            pos.append((t,x,w,y)); x+=w+gap
    for t,x,w,y in pos:
        cx=x+w/2; g+=P(f'M540 120C540 {y-110} {cx} {y-110} {cx} {y-26}',st=GOLD,w=6)
    for t,x,w,y in pos:
        cx=x+w/2; g+=R(x,y-26,w,54,IV,27,GOLD,4)+T(cx,y+9,t,22,G,'Inter',800,1)
    return g
def n_4():
    g=rr(300,300,1.0,R(-190,-150,380,300,IV,16,G,8)+R(-166,-126,332,210,SAND,6)+''.join(person(-110+k*55,-52,[G,TERRA,G2][k%3],.45) for k in range(5))+''.join(person(-110+k*55,24,[TERRA,G2,G][k%3],.45) for k in range(5))+serif(0,124,'30/09/2026',40,G))
    g+=rr(740,300,1.0,P('M-80 0A80 80 0 0 1 60 -58',st=GOLD,w=18)+P('M80 0A80 80 0 0 1 -60 58',st=IV,w=18)+P('M60 -58L96 -66L72 -32Z',GOLD)+P('M-60 58L-96 66L-72 32Z',IV))
    g+=tx(740,440,'PODE SER REVISADO',26,IV,900,3)+tx(740,474,'EM PUBLICAÇÕES POSTERIORES',22,SAND,800,2)
    g+=tx(300,520,'FOTO DE UMA DATA',26,GOLD,900,3)
    return g
def n_5():
    g=R(0,0,1080,470,TERRA)
    g+=rr(260,230,1.0,R(-110,-170,220,300,IV,12,G,7)+''.join(P(f'M-76 {-120+k*38}H76',st=G,w=7,extra='opacity=".45"') for k in range(6))+R(-76,70,40,40,GOLD,4,G,4)+R(-22,50,40,60,G2,4,G,4)+R(32,30,44,80,TERRA,4,G,4))
    g+=tx(260,400,'NOTA DE ANÁLISE',26,IV,900,3)
    g+=rr(560,240,1.0,R(-110,-130,220,230,IV,12,G,7)+''.join(P(f'M-110 {-80+k*46}H110M{-37+k*0}-130V100',st=G,w=4,extra='opacity=".35"') for k in range(4))+''.join(R(-90+k*52,60-k*26-20,32,k*26+20,[G2,GOLD,TERRA,G][k%4],3,G,3) for k in range(4)))
    g+=tx(560,400,'TABELAS E SÉRIE',26,IV,900,3)+tx(560,432,'TRIMESTRAL',26,IV,900,3)
    g+=rr(870,230,1.0,C(-10,-10,82,'none',IV,16)+P('M48 48L112 112',st=IV,w=24)+C(-10,-10,60,SAND)+P('M-40 -10H20M-40 12H4',st=G,w=8))
    g+=tx(870,400,'PORTAL DO OPI',26,IV,900,3)
    return g
NT=[
 page(1350,IV,f"""{bracket(TERRA)}{kick('Notícia · Imigração',TERRA)}
 {title(f'Espanha tem {hl("512.745",TERRA)} estrangeiros com residência por arraigo',G,165,76,920)}
 {body('O que mostra a atualização do Observatório Permanente da Imigração.',G,515,34,900)}
 <div class=abs style="left:0;top:690px;width:1080px;height:560px;background:{G2};clip-path:polygon(0 6%,100% 0,100% 94%,0 100%)"></div>{full(n_cover(),520,688)}{foot(G)}{swipe(G,1262)}"""),
 sl2(1,6,G,IV,GOLD,'O dado oficial','Dado do Ministério de Inclusão','Em 30/09/2026, constavam 512.745 pessoas estrangeiras com autorização por arraigo em vigor. O OPI publicou a atualização em 21/12/2026.',n_2(),G2,66),
 slB(SAND,G,TERRA,'Os tipos','Sete tipos de arraigo','A página do OPI relaciona sete tipos de arraigo, mostrados abaixo.',n_3(),G2,70,560),
 sl2(3,6,TERRA,IV,SAND,'Como ler o dado','Uma foto de uma data','O número conta autorizações em vigor numa data de referência. Segundo o OPI, os dados dos últimos trimestres podem ser revisados depois.',n_4(),G,66),
 slB(IV,G,TERRA,'Onde conferir','Detalhes no portal do OPI','O OPI divulga uma nota de análise e tabelas com a série trimestral. Os detalhes por tipo de arraigo estão nesses arquivos, no portal do Ministério de Inclusão.',n_5(),TERRA,66),
 closing(1350,G,IV,GOLD,'Fonte: Observatorio Permanente de la Inmigración (OPI),<br>Ministerio de Inclusión. Consulta em 22/12/2026.',top=.09)]

# ===================== IMIGRAÇÃO: abrir negócio =====================
def loja(x,y,s):
    g=R(-170,-180,340,180,IV,8,G,7)+R(-110,-250,220,52,G,8,GOLD,5)+tx(0,-214,'NEGÓCIO',30,GOLD,900,5)
    st=''
    for k in range(6):
        c=TERRA if k%2==0 else IV
        st+=P(f'M{-190+k*63.3:.1f} -180H{-190+(k+1)*63.3:.1f}L{-176+(k+1)*58:.1f} -118H{-176+k*58:.1f}Z',c,G,5)
    g+=st+R(-34,-100,68,100,G,6,GOLD,4)+R(-140,-96,76,62,SAND,6,G,5)+R(64,-96,76,62,SAND,6,G,5)+C(22,-48,5,GOLD)
    return rr(x,y,s,g)
def cadeado(x,y,s,c=GOLD):
    return rr(x,y,s,P('M-30 -10V-48Q-30 -84 0 -84Q30 -84 30 -48V-10',st=IV,w=16)+R(-52,-14,104,86,c,14,G,7)+C(0,24,11,G)+R(-4,24,8,26,G,3))
def saco(x,y,s):
    return rr(x,y,s,P('M-70 70C-110 -10 -60 -40 -26 -62L-38 -86H38L26 -62C60 -40 110 -10 70 70Z',GOLD,G,7)+P('M-38 -86Q0 -60 38 -86',st=G,w=7)+serif(0,26,'€',70,G))
def i_cover():
    g=R(0,0,1080,560,G2)+star(100,70,14,GOLD)+star(990,90,12,GOLD)
    g+=R(0,470,1080,90,G)+loja(430,470,1.5)+saco(850,470,1.25)+saco(940,490,.8)
    g+=cadeado(430,410,1.0,TERRA)
    g+=rr(180,240,1.0,R(-80,-110,160,200,IV,10,G,6)+''.join(P(f'M-52 {-72+k*30}H52',st=G,w=6,extra='opacity=".4"') for k in range(5))+C(30,60,36,'none',TERRA,6)+tx(30,66,'?',44,TERRA,900,0),-8)
    return g
def i_2():
    g=''
    pg=lambda sg:P(f'M0 -76Q{sg*100} -112 {sg*210} -86V108Q{sg*100} 76 0 108Z',IV,G,7)
    g+=rr(300,330,1.4,pg(-1)+pg(1)+P('M0 -76V108',st=G,w=7)+serif(110,56,'36',112,TERRA)+tx(110,-44,'ARTIGO',22,G,900,4)+''.join(P(f'M-180 {-40+k*30}H-30',st=G,w=6,extra='opacity=".4"') for k in range(5)))
    g+=C(100,130,74,TERRA,IV,7)+serif(100,158,'16+',60,IV)+tx(100,232,'ANOS',22,IV,900,3)
    g+=C(740,310,92,'none',GOLD,18)+C(840,310,92,'none',IV,18)+C(740,310,92,'none',GOLD,18)
    g+=tx(700,170,'RESIDIR',26,GOLD,900,4)+tx(880,470,'TRABALHAR',26,IV,900,4)
    g+=star(1000,110,14,GOLD)
    return g
def i_3():
    g=R(0,0,1080,470,G2)
    g+=R(330,14,420,50,GOLD,8,G,6)+tx(540,50,'CONSULADO',28,G,900,6)
    g+=R(330,76,420,274,G,12,GOLD,7)+R(352,98,376,230,SAND,6)
    g+=person(540,250,TERRA,1.5)+R(470,150,50,14,GOLD,4)
    g+=R(280,320,520,56,GOLD,10,G,6)+P('M300 332H780',st=G,w=4,extra='opacity=".3"')
    g+=person(170,330,IV,1.5)+rr(250,336,1,R(-22,-8,44,32,TERRA,5,IV,4)+C(0,8,8,GOLD))
    g+=tx(170,448,'PEDIDO PESSOAL',24,SAND,900,3)
    g+=tx(910,170,'NÃO RESIDENTE',26,GOLD,900,3)+tx(910,204,'NA ESPANHA',26,GOLD,900,3)
    g+=P('M850 250H960M936 226L962 250L936 274',st=IV,w=9)
    return g
def card4(x,y,ic,l1,l2):
    return R(x,y,470,200,IV,20,GOLD,5)+ic+tx(x+318,y+92,l1,22,G,900,1)+tx(x+318,y+126,l2,22,TERRA,900,1)
def i_4():
    g=R(0,0,1080,470,SAND)
    d=lambda x,y:P(f'M{x-50} {y-34}H{x+50}V{y+34}H{x-50}Z',IV,G,5)+P(f'M{x-34} {y-12}H{x+34}M{x-34} {y+8}H{x+10}',st=G,w=5)+C(x+34,y+28,16,TERRA,G,4)+P(f'M{x+22} {y+42}L{x+16} {y+66}L{x+34} {y+56}L{x+52} {y+66}L{x+46} {y+42}',TERRA,G,3)
    s=lambda x,y:P(f'M{x} {y-60}L{x+56} {y-36}V{y+10}Q{x+56} {y+46} {x} {y+66}Q{x-56} {y+46} {x-56} {y+10}V{y-36}Z',G2,G,6)+P(f'M{x-24} {y+4}L{x-6} {y+22}L{x+28} {y-18}',st=IV,w=11)
    lic=lambda x,y:R(x-48,y-56,96,112,IV,8,G,5)+P(f'M{x-30} {y-30}H{x+30}M{x-30} {y-8}H{x+30}',st=G,w=5)+C(x,y+30,18,GOLD,G,4)
    cofre=lambda x,y:R(x-58,y-52,116,104,G,12,GOLD,6)+C(x,y,28,IV,GOLD,5)+P(f'M{x} {y-16}V{y}L{x+12} {y+8}',st=G,w=5)+R(x-44,y+52,20,12,GOLD)+R(x+24,y+52,20,12,GOLD)
    g+=card4(50,16,d(150,116),'QUALIFICAÇÃO','OU EXPERIÊNCIA')+card4(560,16,lic(660,116),'LICENÇAS','DA ATIVIDADE')
    g+=card4(50,246,s(150,316),'SEM ANTECEDENTES','PENAIS')+card4(560,246,cofre(660,330),'INVESTIMENTO','SUFICIENTE')
    return g
def i_5():
    g=''
    g+=person(250,320,IV,2.3)+R(180,350,140,24,TERRA,6,G,5)+R(215,330,70,26,GOLD,6,G,5)
    g+=tx(250,505,'SÓCIO / INVESTIDOR',26,IV,900,3)
    g+=person(830,320,SAND,2.3)+P('M740 216Q830 130 920 216Z',GOLD,G,7)+R(730,212,200,22,GOLD,8,G,6)
    g+=tx(830,505,'QUEM TRABALHA NA ATIVIDADE',24,SAND,900,2)
    g+=C(540,300,80,GOLD,G,8)+serif(540,336,'?',110,G)
    g+=P('M400 300H455M625 300H680',st=IV,w=8,extra='stroke-dasharray="4 14"')
    g+=star(540,120,16,GOLD)
    return g
def i_6():
    g=R(0,0,1080,470,G2)
    g+=P('M262 200H448M632 200H818',st=GOLD,w=9,extra='stroke-dasharray="4 16"')+P('M430 176L456 200L430 224M800 176L826 200L800 224',st=GOLD,w=9)
    for x,c,n,l,t1,t2 in [(170,TERRA,'3','MESES','RESOLUÇÃO','PREVISTA NA FICHA'),(540,SAND,'1','MÊS','PRAZO PARA','PEDIR O VISTO'),(910,GOLD,'1','ANO','VALIDADE DA','AUTORIZAÇÃO')]:
        g+=C(x,200,96,c,IV,8)+serif(x,222,n,100,G if c!=TERRA else IV)+tx(x,262,l,24,G if c!=TERRA else IV,900,4)
        g+=tx(x,364,t1,26,IV,900,2)+tx(x,398,t2,26,GOLD,900,2)
    g+=tx(540,60,'O QUE A FICHA OFICIAL PREVÊ',24,SAND,900,6)
    return g
IM=[
 page(1350,G,f"""{bracket(GOLD)}{kick('Imigração · Negócios',GOLD)}
 {title(f'Dá para abrir ou comprar um negócio na Espanha {hl("só porque você tem dinheiro?",GOLD)}',IV,165,66,920)}
 {body('O que dizem a lei e a ficha oficial.',IV,545,34,900)}
 <div class=abs style="left:0;top:660px;width:1080px;height:600px;background:{G2};clip-path:polygon(0 6%,100% 0,100% 94%,0 100%)"></div>{full(i_cover(),560,690)}{foot(IV)}{swipe(IV,1262)}"""),
 sl2(1,7,IV,G,TERRA,'A regra geral','Primeiro, a autorização','Estrangeiros maiores de 16 anos precisam de autorização prévia para residir e trabalhar para exercer qualquer atividade lucrativa, laboral ou profissional (Lei Orgânica 4/2000, art. 36).',i_2(),G2,64),
 slB(IV,G,TERRA,'Por conta própria','Ficha para quem está fora','A ficha oficial (Hoja 14) trata de quem não reside na Espanha e quer trabalhar por conta própria. O pedido é pessoal, no consulado espanhol correspondente.',i_3(),G2,66),
 slB(SAND,G,TERRA,'Dinheiro não basta','O que mais a ficha pede','Além de comprovar que o investimento previsto é suficiente, a ficha pede qualificação ou experiência, requisitos legais da atividade e ausência de antecedentes penais.',i_4(),TERRA,66),
 sl2(4,7,TERRA,IV,SAND,'Antes de investir','Sócio e trabalhador','Participar de uma sociedade e trabalhar nela podem ser situações diferentes. Antes de abrir ou comprar, confirme qual será o seu papel e qual autorização ele exige, com um advogado de extranjería.',i_5(),G,64),
 slB(G,IV,GOLD,'Prazos da ficha','O que a ficha oficial prevê','Resolução em três meses. Concedida, há um mês para pedir o visto. A autorização vale um ano e é limitada a uma região e a um setor. A ficha é orientativa.',i_6(),G2,66),
 closing(1350,SAND,G,TERRA,'Fontes: Lei Orgânica 4/2000 (BOE) e Ministerio de Inclusión,<br>Hoja 14 (maio de 2025). Consulta em 22/12/2026.',top=.09)]

# ===================== REEL: Atapuerca =====================
def jr(bg,acc,fg,tt,txt,art,by=470,ay=880):
    return reel(bg,acc,fg,title(tt,fg,240,76,900)+body(txt,fg,by,42)+full(art,800,ay))
def c1():
    g=R(0,0,1080,800,G2)+sun_(850,150,60)+star(120,90,14,GOLD)+star(560,60,10,GOLD)
    g+=P('M0 520C160 380 330 330 520 400C700 470 880 380 1080 430V800H0Z',SAND,G,7)
    g+=P('M0 640C200 560 420 560 640 620C820 670 960 610 1080 640V800H0Z',IV,G,7)
    g+=P('M330 560C330 440 420 380 520 380C620 380 700 440 700 560Z',INK,G,8)
    g+=''.join(P(f'M{x} 385V{385+h}L{x+14} 385Z',IV,G,3) for x,h in [(430,50),(480,80),(540,60),(600,90),(650,44)])
    g+=P('M470 560Q520 500 570 560',st=GOLD,w=6)+C(520,500,10,GOLD)
    g+=''.join(rr(x,y,s,P('M0 -90L38 -20H-38Z',G2,G,5)+P('M0 -60L48 10H-48Z',G2,G,5)+R(-7,10,14,34,TERRA,2,G,4)) for x,y,s in [(130,640,.9),(210,690,.7),(860,640,1.0),(960,700,.75),(780,700,.6)])
    return g
def c2():
    g=R(0,0,1080,800,IV)+C(540,400,330,SAND,G,8)
    g+=P('M200 460C300 360 420 340 540 380C680 430 790 380 880 440L760 640Q540 700 320 620Z',G2,G,7)
    g+=rr(540,330,1.6,P('M0 0C-60 -60 -60 -140 0 -140C60 -140 60 -60 0 0Z',TERRA,G,7)+C(0,-98,24,IV,G,5))
    g+=tx(540,560,'BURGOS',34,IV,900,8)
    g+=C(250,200,100,G,GOLD,7)+serif(250,222,'2000',60,GOLD)+tx(250,262,'INSCRITO',20,IV,900,3)
    g+=estrelas(250,200,128,8,GOLD)
    g+=rr(850,200,1,C(0,0,80,'none',G,8)+P('M-80 0H80M0 -80V80',st=G,w=5)+P('M0 -70L14 0L0 70L-14 0Z',TERRA,G,3),20)
    return g
def hueso(x,y,s,rot,c=IV):
    return rr(x,y,s,P('M-60 -8H60',st=G,w=22)+''.join(C(sx*66,sy*14,15,c,G,5) for sx in (-1,1) for sy in (-1,1))+R(-60,-12,120,24,c),rot)
def cranio(x,y,s,rot=0):
    return rr(x,y,s,P('M-60 20C-80 -30 -50 -70 0 -70C50 -70 80 -30 60 20L40 48H-40Z',IV,G,7)+C(-24,-8,14,G)+C(24,-8,14,G)+P('M-8 20L0 8L8 20Z',G)+P('M-24 40H24',st=G,w=5)+P('M-14 40V48M0 40V48M14 40V48',st=G,w=4),rot)
def c3():
    g=R(0,0,1080,800,TERRA)
    cols=[SAND,GOLD,IV,SAND,GOLD]
    for k,c in enumerate(cols):
        g+=R(60,60+k*136,760,136,c,0,G,5)
    g+=cranio(190,190,1.15)+hueso(520,200,.9,-18)+hueso(660,330,.9,22,TERRA)+cranio(300,468,.9,-8)+hueso(560,470,.8,10)+C(700,620,14,G)+C(660,640,9,G)+hueso(260,610,.9,-14,TERRA)+hueso(600,740,.7,6)
    g+=P('M900 80V720',st=IV,w=12)+P('M870 690L900 730L930 690',st=IV,w=12)
    g+=tx(900,50,'HOJE',26,IV,900,3)
    g+=serif(900,430,'≈ 1',80,IV)+tx(900,480,'MILHÃO',26,IV,900,3)+tx(900,516,'DE ANOS',26,IV,900,3)
    return g
def c4():
    g=R(0,0,1080,800,G)+star(100,90,14,GOLD)+star(990,150,12,GOLD)
    g+=R(110,120,860,520,G2,28,GOLD,7)
    for k in range(3):
        g+=R(150,170+k*160,780,16,GOLD,6)
        g+=''.join(R(160+j*92,100+k*160+20,70,58+((j*7+k*3)%4)*10,[IV,SAND,TERRA,GOLD][(j+k)%4],5,G,4) for j in range(8))
    g+=rr(740,500,1.2,C(-8,-8,92,'none',IV,18)+P('M60 60L128 128',st=IV,w=28)+C(-8,-8,70,SAND)+hueso(-8,-8,.55,-20))
    g+=C(250,640,92,TERRA,IV,7)+serif(250,640,'284',74,IV)+tx(250,684,'HECTARES',22,IV,900,3)+TL(368,656,'ZONA CENTRAL',26,SAND,900,3)
    return g
CC=[
 jr(G,GOLD,IV,f'Uma serra guarda os {hl("primeiros europeus",GOLD)}','Na Sierra de Atapuerca, perto de Burgos, cavernas conservam um rico registro fóssil dos primeiros seres humanos da Europa, segundo a UNESCO.',c1(),600,900),
 jr(IV,TERRA,G,f'Patrimônio Mundial {hl("desde 2000",TERRA)}','O Sítio Arqueológico de Atapuerca foi inscrito na lista da UNESCO em 2000. A zona central ocupa cerca de 284 hectares.',c2(),500,800),
 jr(TERRA,SAND,IV,f'Quase {hl("um milhão",SAND)} de anos','Segundo a UNESCO, os fósseis datam de quase um milhão de anos atrás e chegam até a Era Comum.',c3(),500,800),
 jr(SAND,TERRA,G,f'Uma {hl("reserva de dados",TERRA)} excepcional','Para a UNESCO, as cavernas reúnem informações sobre a aparência e o modo de vida dos antepassados humanos mais antigos da Europa.',c4(),500,800),
 closing(1920,G,IV,GOLD,'Fonte: UNESCO, Centro do Patrimônio Mundial,<br>Sítio Arqueológico de Atapuerca. Consulta em 22/12/2026.',logo=460,serif_sz=88,top=.17)]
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
