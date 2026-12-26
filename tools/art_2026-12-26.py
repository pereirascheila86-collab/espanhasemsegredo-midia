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

# ================= IMIGRAÇÃO: mobilidade de investigador UE (Hoja 69) =================
def anel_ue(x,y,r,s=14,c=GOLD):
    return ''.join(star(x+r*math.cos(i*math.pi/6),y+r*math.sin(i*math.pi/6),s,c) for i in range(12))
def balao(x,y,s,c=IV):
    return rr(x,y,s,P('M-26 -120H26V-50L96 70Q108 100 80 100H-80Q-108 100 -96 70L-26 -50Z',c,G,7)+P('M-70 40H70L92 76Q100 92 76 92H-76Q-100 92 -92 76Z',TERRA)+C(-10,10,10,G2)+C(24,-14,7,G2)+R(-34,-134,68,18,GOLD,6,G,5))
def pino(x,y,s,c,lab_):
    return rr(x,y,s,P('M0 70C-60 0 -60 -70 0 -70C60 -70 60 0 0 70Z',c,G,6)+C(0,-22,18,IV)+tx(0,-100,lab_,24,G,900,3))
def mapa_ue():
    g=R(0,0,1080,560,G2)+anel_ue(540,270,210,13)
    g+=balao(540,300,1.5)
    g+=P('M150 330Q540 60 930 330',st=GOLD,w=8,extra='stroke-dasharray="4 18"')+P('M905 300L934 334L890 340',st=GOLD,w=8)
    g+=pino(150,340,1.0,TERRA,'')+pino(930,340,1.0,GOLD,'')+tx(150,430,'ORIGEM (UE)',24,IV,900,3)+tx(930,430,'ESPANHA',24,IV,900,3)
    return g
def quem_():
    g=R(0,0,1080,580,TERRA)+C(220,300,150,G,IV,6)+C(220,260,0,G)
    g+=person(220,300,IV,2.2)+rr(300,380,.9,P('M-30 -50H30L70 40Q76 70 40 70H-40Q-76 70 -70 40Z',GOLD,G,6))
    g+=''.join(star(520+k*60,150,18,GOLD) for k in range(8))
    g+=tx(740,300,'PESQUISADOR',44,IV,900,6)+tx(740,356,'COM AUTORIZAÇÃO',32,SAND,800,4)+tx(740,400,'VÁLIDA EM OUTRO',32,SAND,800,4)+tx(740,444,'PAÍS DA UE',32,SAND,800,4)
    return g
def aviso_():
    g=R(0,0,1080,580,G)
    g+=rr(300,230,1.5,R(-100,-70,200,140,IV,10,G,7)+P('M-100 -70L0 10L100 -70',st=G,w=7)+C(70,50,34,TERRA,G,5)+tx(70,62,'UGE',22,IV,900,0))
    g+=rr(780,220,1.1,P('M0 -110L100 -70V10C100 70 50 105 0 130C-50 105 -100 70 -100 10V-70Z',GOLD,IV,7)+P('M-36 0L-8 30L42 -30',st=G,w=14))
    g+=tx(300,390,'AVISO PRÉVIO',26,GOLD,900,5)+tx(780,390,'SEGURO + RECURSOS',26,GOLD,900,3)
    return g
def docs_():
    g=R(0,0,1080,580,SAND)
    for k,(x,rot,c) in enumerate(((250,-9,IV),(380,-3,IV),(510,4,IV),(640,10,IV))):
        g+=rr(x,300,1.35,R(-80,-110,160,220,c,8,G,6)+''.join(P(f'M-52 {-70+j*34}H52',st=G,w=5,extra='opacity=".4"') for j in range(5)),rot)
    g+=rr(560,380,1.6,C(0,0,64,TERRA,G,7)+C(0,0,46,'none',IV,4)+star(0,0,28,IV))
    g+=tx(540,540,'TRADUÇÃO JURAMENTADA · APOSTILA OU LEGALIZAÇÃO',24,G,900,3)
    return g
def prazo_():
    g=R(0,0,1080,580,G2)
    g+=rr(340,300,2.0,R(-110,-110,220,220,IV,14,G,8)+R(-110,-110,220,56,TERRA,14,G,8)+tx(0,32,'30',92,G,900,0)+tx(0,78,'DIAS',30,G,900,6)+R(-60,-132,16,40,GOLD,6)+R(44,-132,16,40,GOLD,6))
    g+=rr(760,280,2.0,C(0,0,70,'none',GOLD,16)+P('M50 50L110 112',st=GOLD,w=22)+P('M-30 0L-8 22L32 -22',st=GOLD,w=10))
    g+=tx(540,540,'MANIFESTAÇÃO MOTIVADA DA ADMINISTRAÇÃO',24,IV,900,3)
    return g
def familia_():
    g=R(0,0,1080,470,TERRA)+C(540,225,170,G,IV,6)
    g+=person(400,260,IV,2.0)+person(540,270,GOLD,2.4)+person(680,270,SAND,1.6)+person(780,300,IV,1.0)
    g+=tx(540,452,'CÔNJUGE · FILHOS DEPENDENTES · ASCENDENTES DEPENDENTES',22,SAND,900,2)
    return g
IM=[
 page(1350,G,f"""{bracket(GOLD)}{kick('Imigração · Pesquisadores',GOLD)}
 {title(f'Pesquisador da UE: {hl("mudar para a Espanha",GOLD)}',IV,165,66,920)}
 {body('O que prevê a ficha oficial do Ministério de Inclusão sobre a mobilidade de pesquisadores com autorização em outro país da UE.',IV,430,34,900)}
 <div class=abs style="left:0;top:700px;width:1080px;height:560px;background:{G2};clip-path:polygon(0 6%,100% 0,100% 94%,0 100%)"></div>{full(mapa_ue(),520,720)}{foot(IV)}{swipe(IV,1262)}"""),
 sl2(1,7,IV,G,TERRA,'Para quem','Quem pode usar esta via','A ficha trata de pesquisadores de fora da UE que já têm autorização de residência válida em outro Estado-membro e querem se mudar para a Espanha.',quem_(),TERRA,62),
 slB(SAND,G,TERRA,'Requisitos','Aviso prévio e requisitos','É preciso comunicar previamente a Unidade de Grandes Empresas e Coletivos Estratégicos, ter seguro de saúde válido na Espanha e meios econômicos suficientes.',aviso_(),G,60,470),
 sl2(3,7,TERRA,IV,SAND,'Documentos','Documentos da comunicação','Formulário, passaporte, autorização do primeiro país, convênio de acolhimento, seguro e recursos. Documentos estrangeiros pedem tradução juramentada e apostila ou legalização.',docs_(),SAND,58),
 slB(IV,G,TERRA,'Procedimento','Prazo de oposição: 30 dias','A comunicação é feita pela entidade de acolhimento, por via eletrônica. A ficha prevê que a administração pode se opor, com motivos, em até 30 dias após a comunicação completa.',prazo_(),G2,60,500),
 slB(G,IV,GOLD,'Família','A família pode acompanhar','Segundo a ficha, podem acompanhar o pesquisador o cônjuge ou parceiro equivalente, os filhos dependentes e os ascendentes dependentes.',familia_(),TERRA,64,470),
 closing(1350,SAND,G,TERRA,'Fonte: Ministerio de Inclusión, Seguridad Social y Migraciones,<br>Hoja informativa 69 (atualizada em maio de 2025). Consulta em 26/12/2026.',top=.09)]

# ================= CULTURA: Sant Esteve e canelons =================
def arc_carol():
    return R(0,0,1080,800,G2)+sun_(880,170,64)+R(0,650,1080,150,G)+P('M0 650H1080',st=GOLD,w=6)+\
      P('M240 650V330C240 150 840 150 840 330V650Z',IV,G,8)+P('M310 650V350C310 230 770 230 770 350V650Z',G,G,6)+\
      R(215,640,150,40,SAND,6,G,6)+R(715,640,150,40,SAND,6,G,6)+star(540,300,40,GOLD)+tx(540,560,'26 DE DEZEMBRO',34,GOLD,900,8)+tx(540,60,'SANT ESTEVE',32,GOLD,900,8)
def origem_c():
    g=R(0,0,1080,800,IV)
    g+=P('M0 560H1080V800H0Z',SAND)+P('M0 560H1080',st=TERRA,w=6)
    g+=rr(300,520,1.4,P('M-150 40V-60L0 -150L150 -60V40Z',TERRA,G,7)+R(-34,-10,68,50,G,34)+R(-120,-30,40,34,G2,6)+R(80,-30,40,34,G2,6))
    g+=rr(760,500,1.2,P('M-40 70V-30H40V70ZM-40 -30L0 -90L40 -30',SAND,G,7)+R(-18,10,36,60,G,18))
    g+=P('M80 700Q300 620 560 690T1000 640',st=GOLD,w=8,extra='stroke-dasharray="4 18"')+rr(540,330,1,P('M-180 -90H180M-180 -50H110M-180 -10H150',st=G,w=0)+'')
    g+=tx(540,150,'SÉCULO VIII',64,G,900,10)+tx(540,215,'IMPÉRIO CAROLÍNGIO',34,TERRA,900,6)+tx(540,265,'DIA DE VOLTAR PARA CASA',28,G,800,4)
    return g
def cana_():
    return R(0,0,1080,800,TERRA)+C(540,400,310,SAND,IV,8)+C(540,400,250,IV,G,6)+\
      ''.join(rr(540,400,1,R(-185,-34+j*0,370,68,GOLD,34,G,6)+P('M-150 0H150',st=G,w=0),a) for j,a in ((0,0),))+\
      ''.join(rr(540+dx,400+dy,1,R(-110,-30,220,60,SAND,30,G,6)+P('M-80 -8H80M-80 12H80',st=G,w=4,extra='opacity=".35"')+P('M-110 -4Q0 20 110 -4',st=TERRA,w=0),a) for dx,dy,a in ((0,-120,0),(0,0,0),(0,120,0)))+\
      P('M-100 0',st=G)+tx(540,60,'CANELONS',32,SAND,900,10)+tx(540,760,'APROVEITAR O QUE SOBROU DO NATAL',26,SAND,900,4)
def moderno_():
    g=R(0,0,1080,800,SAND)
    g+=rr(300,380,1,R(-180,-120,360,240,IV,10,G,7)+R(-180,-120,360,50,TERRA,10,G,7)+tx(0,-84,'1911',34,IV,900,6)+tx(0,10,'EL PAVO',50,G,900,6)+tx(0,60,'BARCELONA',28,TERRA,900,6))
    g+=rr(790,420,1.2,C(0,0,130,IV,G,7)+C(0,0,92,'none',G,4)+R(-80,-50,160,44,GOLD,22,G,6)+R(-80,6,160,44,GOLD,22,G,6)+P('M-60 -28H60M-60 28H60',st=G,w=4,extra='opacity=".35"'))
    g+=tx(540,60,'SÉCULO XIX · COZINHEIROS ITALIANOS',28,TERRA,900,4)+tx(540,740,'RECEITA RELATIVAMENTE RECENTE NA CATALUNHA',26,G,900,3)
    return g
CC=[
 jr(G,GOLD,IV,f'Dia de {hl("Sant Esteve",GOLD)}','26 de dezembro é feriado na Catalunha e nas Ilhas Baleares, mas não em toda a Espanha. O dia seguinte ao Natal tem tradição própria.',arc_carol(),600,900),
 jr(IV,TERRA,G,f'Origem no {hl("século VIII",TERRA)}','Segundo a imprensa catalã, a tradição vem do império carolíngio, quando o Principado fazia parte dele. Era o dia de voltar para casa.',origem_c(),590,880),
 jr(TERRA,SAND,IV,f'À mesa: {hl("canelons",SAND)}','Na Catalunha, os canelons de Sant Esteve costumam aproveitar o que sobrou das refeições de Natal.',cana_(),540,880),
 jr(SAND,TERRA,G,f'Um prato {hl("mais recente",TERRA)}','Os canelons chegaram a Barcelona no século XIX com cozinheiros italianos e se popularizaram a partir de 1911, segundo a imprensa local.',moderno_(),590,900),
 closing(1920,G,IV,GOLD,'Fontes: BeteVe, NacióDigital e VilaWeb.<br>Consulta em 26/12/2026.',logo=460,serif_sz=88,top=.17)]

# ================= NOTÍCIA: calendário da investidura de Feijóo =================
def hemiciclo(cx,cy,r0,n,dot,cols):
    g=''
    for ring in range(n):
        rad=r0+ring*52; k=int(math.pi*rad/46)
        for i in range(k+1):
            a=math.pi+math.pi*i/k
            g+=C(cx+rad*math.cos(a),cy+rad*math.sin(a),15,cols[(i+ring)%len(cols)])
    return g
def n_cover():
    g=R(0,0,1080,560,G2)+hemiciclo(540,500,150,5,15,[GOLD,IV,TERRA,SAND,G])
    g+=R(0,500,1080,60,G)+P('M0 500H1080',st=GOLD,w=6)
    g+=rr(540,430,1,R(-40,-70,80,70,IV,6,G,5)+C(0,-90,22,GOLD,G,5))
    return g
def n_rey():
    g=R(0,0,1080,580,G)
    g+=rr(300,300,1.8,P('M-70 70V-10L-70 -70L-35 -30L0 -90L35 -30L70 -70V-10V70Z',GOLD,IV,7)+R(-70,40,140,30,GOLD,6,IV,6)+C(-70,-70,10,TERRA)+C(0,-90,10,TERRA)+C(70,-70,10,TERRA))
    g+=rr(740,300,1.5,R(-110,-110,220,220,IV,14,G,8)+R(-110,-110,220,56,TERRA,14,G,8)+tx(-52,38,'28',66,G,900,0)+tx(52,38,'29',66,G,900,0)+tx(0,38,'e',26,TERRA,900,0)+tx(0,86,'DEZEMBRO',24,G,900,4))
    g+=tx(540,540,'CONSULTAS DO REI COM OS GRUPOS PARLAMENTARES',24,GOLD,900,4)
    return g
def n_cal():
    g=R(0,0,1080,580,TERRA)
    g+=rr(540,225,1.55,R(-250,-120,500,240,IV,14,G,8)+R(-250,-120,500,56,G,14,G,8)+tx(0,-80,'JANEIRO 2027',30,IV,900,6)+
       ''.join(R(-230+d*66,-40,56,44,GOLD if 0<=d<=6 else SAND,6,G,3) for d in range(7))+''.join(tx(-202+d*66,-8,str(11+d),26,G,900,0) for d in range(7))+
       ''.join(R(-230+d*66,16,56,44,SAND,6,G,3) for d in range(7))+tx(0,98,'SEMANA DE 11 A 17',22,G,900,3))
    return g
def n_voto():
    g=R(0,0,1080,470,G2)+hemiciclo(540,330,60,2,15,[IV,GOLD,SAND])+tx(540,430,'350 DEPUTADOS',26,IV,900,6)
    g+=tx(190,80,'1ª VOTAÇÃO',24,GOLD,900,4)+tx(190,160,'176',90,IV,900,0)+tx(190,200,'MAIORIA ABSOLUTA',20,SAND,900,3)
    g+=tx(870,80,'2ª VOTAÇÃO · 48 H',24,GOLD,900,4)+tx(870,160,'SIM > NÃO',56,IV,900,0)+tx(870,200,'MAIORIA SIMPLES',20,SAND,900,3)
    return g
def n_vox():
    g=R(0,0,1080,470,TERRA)
    g+=rr(300,250,1.4,R(-110,-110,220,170,IV,16,G,7)+P('M-40 60L-70 120L10 60Z',IV,G,7)+tx(0,-40,'PP',70,G,900,0)+tx(0,20,'133',40,TERRA,900,0))
    g+=rr(780,250,1.4,R(-110,-110,220,170,SAND,16,G,7)+P('M40 60L70 120L-10 60Z',SAND,G,7)+tx(0,-40,'VOX',60,G,900,0)+tx(0,20,'52',40,TERRA,900,0))
    g+=tx(540,440,'ELEIÇÃO DE CAYETANA ÁLVAREZ DE TOLEDO: 186 VOTOS',22,SAND,900,3)
    return g
def n_ext():
    g=R(0,0,1080,470,G)+rr(300,240,1.5,R(-90,-110,180,220,IV,10,G,7)+''.join(P(f'M-56 {-70+j*34}H56',st=G,w=5,extra='opacity=".4"') for j in range(5))+C(50,70,30,TERRA,G,5))
    g+=tx(740,230,'NADA MUDA',52,GOLD,900,4)+tx(740,285,'NA LEI DE',40,IV,800,3)+tx(740,335,'ESTRANGEIROS',40,IV,800,3)+tx(740,395,'POR ESTE ANÚNCIO',22,SAND,900,3)
    return g
NT=[
 page(1350,G,f"""{bracket(GOLD)}{kick('Notícia · Política espanhola',GOLD)}
 {title(f'Investidura de Feijóo: {hl("o calendário previsto",GOLD)}',IV,165,64,920)}
 {body('O que se sabe até 26 de dezembro de 2026, segundo a imprensa. Datas ainda não são oficiais.',IV,430,34,900)}
 <div class=abs style="left:0;top:690px;width:1080px;height:570px;background:{TERRA};clip-path:polygon(0 6%,100% 0,100% 94%,0 100%)"></div>{full(n_cover(),520,710)}{foot(IV)}{swipe(IV,1262)}"""),
 sl2(1,6,IV,G,TERRA,'Calendário','Consultas do Rei: 28 e 29/12','Segundo a imprensa, o Rei receberá os grupos parlamentares em 28 e 29 de dezembro, antes de propor um candidato à Presidência do Governo.',n_rey(),G,62),
 slB(SAND,G,TERRA,'Calendário','Debate: semana de 11 de janeiro','O PP prevê o debate de investidura entre 11 e 17 de janeiro. A data não é oficial e dependerá do calendário do Congresso.',n_cal(),TERRA,62,500),
 slB(G,IV,GOLD,'Como funciona','Duas votações possíveis','Pela Constituição (art. 99), exige-se maioria absoluta, 176 dos 350 deputados, na primeira votação. Na segunda, 48 horas depois, basta mais votos a favor do que contra.',n_voto(),G2,60,470),
 slB(IV,G,TERRA,'Contexto','Negociação com o Vox','O PP afirma que o diálogo com o Vox avança, mas sem definições esperadas antes de janeiro. Ainda não está claro se haverá apoio pontual ou coalizão.',n_vox(),TERRA,62,470),
 closing(1350,SAND,G,TERRA,'Fontes: RTVC e El Debate (23/12/2026);<br>Constituição Espanhola, art. 99. Consulta em 26/12/2026.',top=.09)]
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
